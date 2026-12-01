function run_pil_ecu(ctrls, cases, tag, tStop, port, workDir)
%RUN_PIL_ECU  Real-time closed loop of the ECU mode. PC: plant, sensors and motor in Simulink, paced at 1 ms of wall clock, sends
%   T_s every 1 ms and v, a_y every 10 ms without waiting. Chip: controller, reference, assist limit and anti-windup from its own
%   1 kHz timer; returns the LIMITED command. Needs the board, the CP2102 and pil_rt_mex (build_rt_mex).
%
%   run_pil_ecu({'Map','PID','MapPID'}, {'STEADY','SLIP','WEAVE'}, 'main')
%
% tag: name of the series in the file names; tStop [s] optional (default: the whole case, 100 s). Cases of make_cases('SSW'),
% seed 99999. Models PIL/models/Model_<Ctrl>_PIL.mdl, changed in memory only (ode3 1 ms, signal logging off, the T_a_max input of
% the Actuator set to 1e6 so that the PC does not limit the command a second time).
% Output: PIL/results/rt_ecu/PIL_RT_<Ctrl>_<CA>_<tag>_s99999.mat and one row per run in PIL_RT_summary_s99999.csv. A run whose
% .mat exists is skipped. Every run is preceded by 2 s in real time that are discarded; metrics and statistics from t >= 2 s.
% A run in which the PC stops for more than 10 ms, or falls more than 10 ms behind the wall clock, in the scored part (or loses a
% frame) is kept as
% PIL_RT_..._rejected<n>.mat and repeated, at most MAX_TRY times in total; the last attempt is then accepted and says so
% (column Attempt, and PcStall_max_ms).
% Plan: PIL/docs/KeHoach_PIL.md section 11.

if nargin < 3 || isempty(tag), tag = 'main'; end
if nargin < 4, tStop = []; end
if nargin < 5 || isempty(port), port = 'COM3'; end
if nargin < 6 || isempty(workDir), workDir = 'D:\tmp\pil_rt'; end
MAX_TRY = 3;
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
addpath(fullfile(pilDir, 'matlab'), fullfile(pilDir, 'build'), fullfile(pilDir, 'models'));
Simulink.fileGenControl('set', 'CacheFolder', fullfile(workDir, 'cache_rt'), 'CodeGenFolder', fullfile(workDir, 'code_rt'), 'createDir', true);
outDir = fullfile(pilDir, 'results', 'rt_ecu'); if ~isfolder(outDir), mkdir(outDir); end
sumFile = fullfile(outDir, 'PIL_RT_summary_s99999.csv');
TC = make_cases('SSW');
cleaner = onCleanup(@() pil_step('close'));
first = true;                       % one discarded 8 s run at the start of a session absorbs the one-time delays of MATLAB

for ic = 1:numel(ctrls)
    ctrl = ctrls{ic};
    evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
    mdl = ['Model_' ctrl '_PIL'];
    for ik = 1:numel(cases)
        S = TC(strcmp({TC.tag}, cases{ik}));
        f = fullfile(outDir, sprintf('PIL_RT_%s_%s_%s_s99999.mat', ctrl, S.tag, tag));
        if isfile(f), fprintf('RT skip %s %s %s (done)\n', ctrl, S.tag, tag); continue; end
        if ~isempty(tStop)
            n = find(S.t <= tStop, 1, 'last');
            S.t = S.t(1:n); S.theta1 = S.theta1(1:n); S.v = S.v(1:n); S.mu = S.mu(1:n); S.ayTarget = S.ayTarget(1:n);
        end
        if first
            runShort(mdl, ctrl, S, 8, port);
            first = false;
        end
        for attempt = 1:MAX_TRY
        runShort(mdl, ctrl, S, 2, port);                 % warm-up of this run (real time, discarded); leaves the model loaded
        vars = sensor_noise_vars(99999);
        vars.ctrl_delay = 0;
        load0 = cpuLoad();
        pil_step('mode', 'rt', port, 3);
        [M, L] = pil_run_metrics(mdl, S, vars);
        R = pil_step('rtlog');
        load1 = cpuLoad();
        assert(~isempty(R), 'no real-time log');
        evalin('base', 'load_assistlimit');
        limV = evalin('base', 'Tamax_v_bp_ms'); limT = evalin('base', 'Tamax_table');
        row = summarize(ctrl, S.tag, tag, M, R, numel(S.t), limV, limT);
        row.PcCpuBefore_pct = load0; row.PcCpuAfter_pct = load1; row.Attempt = attempt;
        sig = struct('T_s', single(L.T_s), 'T_d_ref', single(L.T_d_ref), 'e_T', single(L.e_T), 'T_a', single(L.T_a), 'a_y', single(L.a_y));
        pc = struct('t', R.t, 't_enter', R.t_enter, 't_send', R.t_send, 'y', single(R.y), 'k_used', uint32(R.k_used), ...
            'k_esc', uint32(R.k_esc), 'tick_used', uint32(R.tick_used), 'n_rx', uint8(R.n_rx), 'u', R.u, 't_io', single(R.t_io));
        chip = struct('tick', uint32(R.rx_tick), 'k_used', uint32(R.rx_k_used), 'k_esc', uint32(R.rx_k_esc), 'y', single(R.rx_y), ...
            'ctrl_cyc', uint16(R.rx_ctrl_cyc), 'lat_cyc', uint16(R.rx_lat_cyc), 'resp_cyc', uint16(R.rx_resp_cyc), ...
            'dper_cyc', int16(R.rx_dper_cyc), 'age_ts_us', uint16(R.rx_age_ts_us), 'age_esc_us', uint32(R.rx_age_esc_us), ...
            'flags', uint8(R.rx_flags), 't', R.rx_t, 'pc_step', uint32(R.rx_pc_step));
        stats = R.stats;
        bdclose('all');                                  % never save the modified model
        pil_step('close'); Simulink.sdi.clear;
        clean = row.PcStall_max_ms <= 10 && row.PcLate_max_ms <= 10 && row.Frames_lost == 0;
        if ~clean && attempt < MAX_TRY
            r = 1; while isfile(strrep(f, '.mat', sprintf('_rejected%d.mat', r))), r = r + 1; end
            save(strrep(f, '.mat', sprintf('_rejected%d.mat', r)), 'sig', 'pc', 'chip', 'stats', 'M', 'row', '-v7');
            fprintf('RT %-6s %-6s %-5s attempt %d REJECTED: gap %.1f ms, late %.1f ms, lost %d -> repeat\n', ctrl, S.tag, tag, ...
                attempt, row.PcStall_max_ms, row.PcLate_max_ms, row.Frames_lost);
            continue
        end
        save(f, 'sig', 'pc', 'chip', 'stats', 'M', 'row', '-v7');
        if isfile(sumFile)
            old = readtable(sumFile, 'Delimiter', ',');
            old = old(~(strcmp(old.Ctrl, ctrl) & strcmp(old.Case, S.tag) & strcmp(old.Tag, tag)), :);
            writetable([old; row], sumFile);
        else
            writetable(row, sumFile);
        end
        fprintf(['RT %-6s %-6s %-5s E_RMS %.5f S %.5f | D_T mean %.2f max %g ms, D_E mean %.2f max %g ms | PC late max %.2f ms (>1ms %d) | ' ...
                 'chip ticks %d lost %d miss %d stale %d/%d | PC limit steps %d | gap %.1f ms | wall %.1f s | CPU %.0f %%\n'], ctrl, S.tag, tag, ...
                 M.E_RMS_Nm, M.S_Nm, row.DelayT_mean_ms, row.DelayT_max_ms, row.DelayE_mean_ms, row.DelayE_max_ms, row.PcLate_max_ms, ...
                 row.PcLate_over1ms, row.Chip_ticks, row.Frames_lost, row.Chip_deadline_miss, row.Stale_ts_scored, row.Stale_esc_scored, ...
                 row.PC_limit_steps, row.PcStall_max_ms, M.Wall_s, load1);
        break
        end
    end
end
disp('[PilEcu] DONE');
end

function runShort(mdl, ctrl, S, tShort, port)
% load the model afresh, set it up and run the first tShort seconds of the case in real time; nothing is kept
bdclose('all'); load_system(mdl);
set_param(mdl, 'SignalLogging', 'off', 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3');
pcDoesNotLimit(mdl, ctrl);
vars = sensor_noise_vars(99999); vars.ctrl_delay = 0;
W = S; nw = find(S.t <= tShort, 1, 'last');
W.t = S.t(1:nw); W.theta1 = S.theta1(1:nw); W.v = S.v(1:nw); W.mu = S.mu(1:nw);
pil_step('mode', 'rt', port, 3); pil_run_metrics(mdl, W, vars); pil_step('close');
Simulink.sdi.clear;
end

function pcDoesNotLimit(mdl, ctrl)
sub = [mdl '/Model_' ctrl];
b = find_system([sub '/Actuator'], 'SearchDepth', 1, 'BlockType', 'Inport', 'Name', 'T_a_max');
p = str2double(get_param(b{1}, 'Port'));
ph = get_param([sub '/Actuator'], 'PortHandles');
ln = get_param(ph.Inport(p), 'Line');
delete_line(sub, get_param(ln, 'SrcPortHandle'), ph.Inport(p));
add_block('simulink/Sources/Constant', [sub '/NoLimit'], 'Value', '1e6');
add_line(sub, 'NoLimit/1', sprintf('Actuator/%d', p), 'autorouting', 'on');
end

function x = cpuLoad()
% total CPU load of the PC [%] (all processes), for the record only
[st, out] = system('powershell -NoProfile -Command "(Get-CimInstance Win32_Processor | Measure-Object -Property LoadPercentage -Average).Average"');
x = str2double(strtrim(out));
if st ~= 0, x = NaN; end
end

function row = summarize(ctrl, ca, tag, M, R, nExpected, limV, limT)
s = R.stats;
n = numel(R.t); k = (1:n).';
sc = (k - 1) * 1e-3 >= 2;                                 % scored part of the PC steps
w = sc & R.k_used > 0;
D = k(w) - R.k_used(w); Ds = sort(D); E = k(w) - R.k_esc(w);
q = @(x, p) x(max(1, ceil(p * numel(x))));
late = (R.t - (k - 1) * 1e-3) * 1e3; ls = sort(late(sc));
used = false(n, 1); used(R.rx_k_used(R.rx_k_used >= 1 & R.rx_k_used <= n)) = true;
skip = 100 * mean(~used(sc & k < n - 20));
fw = R.rx_pc_step > 2000 & R.rx_pc_step < n;              % chip frames that arrived during the scored part of the run
reuse = 100 * mean(bitand(R.rx_flags(fw), 1) > 0);
stall = max(diff(R.t(sc))) * 1e3;                         % longest time between two PC steps in the scored part
m = interp1(limV, limT, min(max(R.u(:, 2), limV(1)), limV(end)));
nLim = sum(sc & abs(R.y) > m + 1e-5);                     % steps in which a limit on the PC would have changed the command
staleTs = sum(R.rx_age_ts_us(fw) > 2000); staleEsc = sum(R.rx_age_esc_us(fw) > 20000);
p = polyfit(R.rx_tick(fw) * 1e-3, R.rx_t(fw) - R.rx_tick(fw) * 1e-3, 1);   % chip crystal against the clock of the PC
c = sort(R.rx_ctrl_cyc);
% parts of the loop delay, step by step (frame used at PC step j: index = its tick, frames complete)
j = find(w);
fr = R.tick_used(j);
ok = fr >= 1 & fr <= numel(R.rx_tick); j = j(ok); fr = fr(ok);
ok = R.rx_tick(fr) == R.tick_used(j); j = j(ok); fr = fr(ok);
tTake = R.t_send(j); tSample = R.t_send(R.rx_k_used(fr)); tRx = R.rx_t(fr);
waitChip = R.rx_age_ts_us(fr) * 1e-3;                     % ms
chipRun = (R.rx_resp_cyc(fr) - R.rx_lat_cyc(fr)) * 1e-5;  % ms
total = (tTake - tSample) * 1e3;
link = (tRx - tSample) * 1e3 - waitChip - chipRun;        % both serial/USB legs together
pcWait = (tTake - tRx) * 1e3;
row = table({ctrl}, {ca}, {tag}, n, nExpected, R.t(end) - R.t(1), (n - 1) * 1e-3, M.Wall_s, ...
    M.E_RMS_Nm, M.S_Nm, M.MaxAbs_eT_Nm, M.MaxAbs_Ts_Nm, M.MaxAbs_Ta_Nm, ...
    mean(D), q(Ds, 0.5), q(Ds, 0.99), q(Ds, 0.999), max(D), 100 * mean(D > 5), mean(E), min(E), max(E), ...
    mean(total), mean(link), mean(waitChip), mean(chipRun), mean(pcWait), ...
    q(ls, 0.5), q(ls, 0.99), q(ls, 0.999), max(ls), sum(ls > 1), sum(sc), 1e6 * mean(R.t_io), 1e6 * max(R.t_io), ...
    s.ticks, s.ticks - s.pc_frames, s.miss, s.tx_drop, s.rx_bad, s.pc_bad_frames, s.rx_frames, s.esc_frames, s.ts_stale, s.esc_stale, ...
    reuse, skip, mean(c) / 100, q(c, 0.999) / 100, s.max_ctrl_cyc / 100, s.max_lat_cyc / 100, s.max_resp_cyc / 100, s.max_dper_cyc / 100, ...
    100 * s.busy_kcyc * 1000 / (s.ticks * 1e5), 1e6 * p(1), nLim, stall, staleTs, staleEsc, sum(fw), ...
    'VariableNames', {'Ctrl', 'Case', 'Tag', 'PC_steps', 'PC_steps_expected', 'Wall_first_to_last_s', 'Sim_first_to_last_s', 'Wall_total_s', ...
    'E_RMS_Nm', 'S_Nm', 'MaxAbs_eT_Nm', 'MaxAbs_Ts_Nm', 'MaxAbs_Ta_Nm', ...
    'DelayT_mean_ms', 'DelayT_p50_ms', 'DelayT_p99_ms', 'DelayT_p999_ms', 'DelayT_max_ms', 'DelayT_over5ms_pct', ...
    'DelayE_mean_ms', 'DelayE_min_ms', 'DelayE_max_ms', ...
    'Part_total_ms', 'Part_link_ms', 'Part_waitchip_ms', 'Part_chiprun_ms', 'Part_pcwait_ms', ...
    'PcLate_p50_ms', 'PcLate_p99_ms', 'PcLate_p999_ms', 'PcLate_max_ms', 'PcLate_over1ms', 'PcSteps_scored', 'PcIo_mean_us', 'PcIo_max_us', ...
    'Chip_ticks', 'Frames_lost', 'Chip_deadline_miss', 'Chip_tx_drop', 'Chip_rx_bad', 'PC_bad_frames', 'Chip_ts_frames', 'Chip_esc_frames', ...
    'Chip_ts_stale', 'Chip_esc_stale', 'Chip_reuse_pct', 'Input_unused_pct', 'Ctrl_mean_us', 'Ctrl_p999_us', 'Ctrl_max_us', ...
    'IsrLatency_max_us', 'Response_max_us', 'PeriodDev_max_us', 'CpuLoad_pct', 'ChipVsPcClock_ppm', 'PC_limit_steps', 'PcStall_max_ms', ...
    'Stale_ts_scored', 'Stale_esc_scored', 'Chip_ticks_scored'});
end

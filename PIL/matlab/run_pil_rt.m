function run_pil_rt(ctrls, cases, satMode, tag, tStop, port, workDir)
%RUN_PIL_RT  Real-time closed loop: plant in Simulink on the PC paced at 1 ms of wall clock, controller on the STM32F411 running
%   from its own 1 kHz timer; neither side waits for the other. Needs the board, the CP2102 and pil_rt_mex (build_rt_mex).
%
%   run_pil_rt({'Map','PID','MapPID'}, {'SLIP'}, 1, 'main')
%
% satMode 1: the PC sends the saturation deficit (limit handled as inside the ECU); 0: the PC sends T_a_lim as it is.
% tag: name of the series in the file names. tStop [s] optional (default: the whole case, 100 s). Cases of make_cases('SSW'),
% seed 99999. Models PIL/models/Model_<Ctrl>_PIL.mdl, changed in memory only (fixed step ode3 1 ms, signal logging off).
% Output: PIL/results/rt/PIL_RT_<Ctrl>_<CA>_<tag>_s99999.mat (signals on the 1 ms grid, logs of the PC and of the chip, counters)
%   and one row per run in PIL/results/rt/PIL_RT_summary_s99999.csv. A run whose .mat exists is skipped.
% Plan: PIL/docs/KeHoach_PIL.md section 11.0c.

if nargin < 3 || isempty(satMode), satMode = 1; end
if nargin < 4 || isempty(tag), tag = 'main'; end
if nargin < 5, tStop = []; end
if nargin < 6 || isempty(port), port = 'COM3'; end
if nargin < 7 || isempty(workDir), workDir = 'D:\tmp\pil_rt'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
addpath(fullfile(pilDir, 'matlab'), fullfile(pilDir, 'build'), fullfile(pilDir, 'models'));
Simulink.fileGenControl('set', 'CacheFolder', fullfile(workDir, 'cache_rt'), 'CodeGenFolder', fullfile(workDir, 'code_rt'), 'createDir', true);
outDir = fullfile(pilDir, 'results', 'rt'); if ~isfolder(outDir), mkdir(outDir); end
sumFile = fullfile(outDir, 'PIL_RT_summary_s99999.csv');
TC = make_cases('SSW');
cleaner = onCleanup(@() pil_step('close'));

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
        bdclose('all'); load_system(mdl);
        set_param(mdl, 'SignalLogging', 'off', 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3');
        vars = sensor_noise_vars(99999);
        vars.ctrl_delay = 0;
        % warm-up (2 s in real time, discarded): the first real-time simulation of a session stalls for some tenths of a second
        W = S; nw = find(S.t <= 2, 1, 'last');
        W.t = S.t(1:nw); W.theta1 = S.theta1(1:nw); W.v = S.v(1:nw); W.mu = S.mu(1:nw);
        pil_step('mode', 'rt', port, satMode); pil_run_metrics(mdl, W, vars); pil_step('close');
        pil_step('mode', 'rt', port, satMode);
        [M, L] = pil_run_metrics(mdl, S, vars);
        R = pil_step('rtlog');
        assert(~isempty(R), 'no real-time log');
        row = summarize(ctrl, S.tag, tag, satMode, M, R, numel(S.t));
        sig = struct('T_s', single(L.T_s), 'T_d_ref', single(L.T_d_ref), 'e_T', single(L.e_T), 'T_a', single(L.T_a), 'a_y', single(L.a_y));
        pc = struct('t', R.t, 't_enter', R.t_enter, 'y', single(R.y), 'k_used', uint32(R.k_used), 'tick_used', uint32(R.tick_used), ...
            'n_rx', uint8(R.n_rx), 'u', R.u, 'x4', single(R.x4), 't_io', single(R.t_io));
        chip = struct('tick', uint32(R.rx_tick), 'k_used', uint32(R.rx_k_used), 'y', single(R.rx_y), 'ctrl_cyc', uint16(R.rx_ctrl_cyc), ...
            'lat_cyc', uint16(R.rx_lat_cyc), 'resp_cyc', uint16(R.rx_resp_cyc), 'dper_cyc', int16(R.rx_dper_cyc), ...
            'flags', uint8(R.rx_flags), 't', R.rx_t, 'pc_step', uint32(R.rx_pc_step));
        stats = R.stats;
        save(f, 'sig', 'pc', 'chip', 'stats', 'satMode', 'M', 'row', '-v7');
        if isfile(sumFile)
            old = readtable(sumFile, 'Delimiter', ',');
            old = old(~(strcmp(old.Ctrl, ctrl) & strcmp(old.Case, S.tag) & strcmp(old.Tag, tag)), :);
            writetable([old; row], sumFile);
        else
            writetable(row, sumFile);
        end
        fprintf(['RT %-6s %-6s %-6s E_RMS %.5f S %.5f | delay mean %.2f p99 %g max %g ms | PC late p99 %.3f max %.2f ms | ' ...
                 'chip ticks %d lost %d miss %d reuse %.1f %% | deficit steps %d | longest gap %.1f ms | wall %.1f s\n'], ctrl, S.tag, tag, ...
                 M.E_RMS_Nm, M.S_Nm, row.Delay_mean_ms, row.Delay_p99_ms, row.Delay_max_ms, row.PcLate_p99_ms, row.PcLate_max_ms, row.Chip_ticks, ...
                 row.Frames_lost, row.Chip_deadline_miss, row.Chip_reuse_pct, row.Deficit_nonzero_steps, row.PcStall_max_ms, M.Wall_s);
        bdclose('all');                                  % never save the modified model
        pil_step('close'); Simulink.sdi.clear;
    end
end
disp('[PilRt] DONE');
end

function row = summarize(ctrl, ca, tag, satMode, M, R, nExpected)
s = R.stats;
n = numel(R.t); k = (1:n).';
w = R.k_used > 0 & (k - 1) * 1e-3 >= 2;                  % scored part, an output is present
D = k(w) - R.k_used(w); Ds = sort(D);
q = @(x, p) x(max(1, ceil(p * numel(x))));
late = (R.t - (k - 1) * 1e-3) * 1e3; ls = sort(late((k - 1) * 1e-3 >= 2));
used = false(n, 1); used(R.rx_k_used(R.rx_k_used >= 1 & R.rx_k_used <= n)) = true;
skip = 100 * mean(~used((k - 1) * 1e-3 >= 2 & k < n - 20));
fw = R.rx_pc_step > 2000 & R.rx_pc_step < n;             % chip frames that arrived during the scored part of the run
reuse = 100 * mean(bitand(R.rx_flags(fw), 1) > 0);
x4 = R.x4((k - 1) * 1e-3 >= 2);
if strcmp(ctrl, 'Map'), x4 = 0 * x4; end                 % Map has no T_a_lim port: the fourth value means nothing
stall = max(diff(R.t((k - 1) * 1e-3 >= 2))) * 1e3;       % longest time between two PC steps in the scored part
% chip crystal against the clock of the PC: slope of (arrival time - tick x 1 ms) over (tick x 1 ms), scored part
p = polyfit(R.rx_tick(fw) * 1e-3, R.rx_t(fw) - R.rx_tick(fw) * 1e-3, 1);
c = sort(R.rx_ctrl_cyc);
row = table({ctrl}, {ca}, {tag}, satMode, n, nExpected, R.t(end) - R.t(1), (n - 1) * 1e-3, M.Wall_s, ...
    M.E_RMS_Nm, M.S_Nm, M.MaxAbs_eT_Nm, M.MaxAbs_Ts_Nm, M.MaxAbs_Ta_Nm, ...
    mean(D), q(Ds, 0.5), q(Ds, 0.99), q(Ds, 0.999), max(D), 100 * mean(D > 5), ...
    q(ls, 0.5), q(ls, 0.99), q(ls, 0.999), max(ls), sum(ls > 1), 1e6 * mean(R.t_io), 1e6 * max(R.t_io), ...
    s.ticks, s.ticks - s.pc_frames, s.miss, s.tx_drop, s.rx_bad, s.pc_bad_frames, s.rx_frames, reuse, skip, ...
    mean(c) / 100, q(c, 0.999) / 100, s.max_ctrl_cyc / 100, s.max_lat_cyc / 100, s.max_resp_cyc / 100, s.max_dper_cyc / 100, ...
    100 * s.busy_kcyc * 1000 / (s.ticks * 1e5), 1e6 * p(1), max(abs(x4)) * satMode, sum(x4 ~= 0) * satMode, stall, ...
    'VariableNames', {'Ctrl', 'Case', 'Tag', 'SatMode', 'PC_steps', 'PC_steps_expected', 'Wall_first_to_last_s', 'Sim_first_to_last_s', 'Wall_total_s', ...
    'E_RMS_Nm', 'S_Nm', 'MaxAbs_eT_Nm', 'MaxAbs_Ts_Nm', 'MaxAbs_Ta_Nm', ...
    'Delay_mean_ms', 'Delay_p50_ms', 'Delay_p99_ms', 'Delay_p999_ms', 'Delay_max_ms', 'Delay_over5ms_pct', ...
    'PcLate_p50_ms', 'PcLate_p99_ms', 'PcLate_p999_ms', 'PcLate_max_ms', 'PcLate_over1ms', 'PcIo_mean_us', 'PcIo_max_us', ...
    'Chip_ticks', 'Frames_lost', 'Chip_deadline_miss', 'Chip_tx_drop', 'Chip_rx_bad', 'PC_bad_frames', 'Chip_inputs', 'Chip_reuse_pct', 'Input_unused_pct', ...
    'Ctrl_mean_us', 'Ctrl_p999_us', 'Ctrl_max_us', 'IsrLatency_max_us', 'Response_max_us', 'PeriodDev_max_us', 'CpuLoad_pct', 'ChipVsPcClock_ppm', 'MaxAbs_deficit_Nm', ...
    'Deficit_nonzero_steps', 'PcStall_max_ms'});
end

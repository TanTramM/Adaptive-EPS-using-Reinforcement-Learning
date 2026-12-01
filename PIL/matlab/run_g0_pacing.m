function T = run_g0_pacing(label, tStop, cfgNames, ctrlNames, pcTag)
%RUN_G0_PACING  Test G0: can this PC run the closed loop in real time at a 1 ms period? No board: controller = C code on the PC (sil_d).
%
%   run_g0_pacing('screen', 10, {'var_free', 'ode3_free'}, {'Map'}, 'PC')
%
% The committed models PIL/models/Model_<Ctrl>_PIL.mdl are changed in memory only and never saved. Case SLIP of the set SSW, seed 99999.
% Configuration names: <solver>_<pacer>[_accel]
%   solver : var (as saved, variable step) | ode3 | ode4 (fixed step 1 ms) | ode3h | ode4h (fixed step 0.5 ms)
%   pacer  : free (as fast as possible) | simpace (Simulation Pacing of Simulink) | swpace (rt_pace.m in a MATLAB Function block)
% Step period = wall time between two controller calls (pil_step log). Lag of call k = wall time of the call minus k*Ts.
% Lateness = lag minus the on-time level (1st percentile of the lag after SKIP); meaningful only for the paced configurations.
% Only samples after SKIP seconds are counted (start-up). The step data of runs longer than 50 s are saved to a .mat file.
% Output: PIL/results/g0_pacing/PIL_G0_<label>_<pcTag>.csv (one row per controller and configuration, appended).
% Plan: PIL/docs/KeHoach_PIL.md section 11.0c.

SKIP = 0.5;
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
outDir = fullfile(pilDir, 'results', 'g0_pacing');
if ~isfolder(outDir), mkdir(outDir); end
outFile = fullfile(outDir, sprintf('PIL_G0_%s_%s.csv', label, pcTag));

TC = make_cases('SSW');
S = TC(strcmp({TC.tag}, 'SLIP'));
noiseVars = sensor_noise_vars(99999);
assignin('base', 'sc_theta1', [S.t S.theta1]);
assignin('base', 'sc_v', [S.t S.v]);
assignin('base', 'sc_mu', [S.t S.mu]);
T = table();
for ic = 1:numel(ctrlNames)
    ctrl = ctrlNames{ic};
    evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
    ref = [];                                           % reference trajectory: variable step, free running
    names = cfgNames;
    if ~strcmp(names{1}, 'var_free'), names = [{'var_free'}, names]; end
    for i = 1:numel(names)
        cfg = names{i};
        parts = strsplit(cfg, '_');
        mdl = ['Model_' ctrl '_PIL'];
        bdclose('all');
        load_system(mdl);
        set_param(mdl, 'SignalLogging', 'off');
        solver = parts{1};
        if ~strcmp(solver, 'var')
            h = '1e-3'; if solver(end) == 'h', h = '5e-4'; solver = solver(1:end-1); end
            set_param(mdl, 'SolverType', 'Fixed-step', 'Solver', solver, 'FixedStep', h);
        end
        if strcmp(parts{2}, 'simpace'), set_param(mdl, 'EnablePacing', 'on', 'PacingRate', 1); end
        if strcmp(parts{2}, 'swpace'), addPacer(mdl); end
        if numel(parts) > 2 && strcmp(parts{3}, 'accel'), set_param(mdl, 'SimulationMode', 'accelerator'); end
        pil_step('mode', 'sil_d');
        in = Simulink.SimulationInput(mdl);
        in = in.setModelParameter('StopTime', sprintf('%.15g', tStop));
        fn = fieldnames(noiseVars);
        for k = 1:numel(fn), in = in.setVariable(fn{k}, noiseVars.(fn{k})); end
        tw = tic;
        ok = true; msg = '';
        try
            so = sim(in);
        catch err
            ok = false; msg = regexprep(err.message, '[\r\n,]+', ' ');
        end
        wall = toc(tw);
        if ~ok
            fprintf('G0 %-6s %-18s FAILED: %s\n', ctrl, cfg, msg);
            bdclose('all'); Simulink.sdi.clear; continue;
        end
        L = pil_step('log');
        Ts = 1e-3; n = numel(L.tcall);
        k = (0:n-1).'; t = k * Ts;
        per = [NaN; diff(L.tcall)] * 1e3;                % ms
        lag = (L.tcall - t) * 1e3;                       % ms
        w = t >= SKIP; w2 = find(w);
        perS = per(w); lagS = sort(lag(w)); q = @(x, p) x(max(1, ceil(p * numel(x))));
        lateS = lag(w) - q(lagS, 0.01); ps = sort(perS); ls = sort(lateS);
        e = diff([0; lateS > 1; 0]); runMax = max([0; find(e == -1) - find(e == 1)]);   % longest run of late steps
        sig = struct();
        for nm = {'T_s', 'e_T', 'T_a'}
            ts = so.get(['log_' nm{1}]);
            [tu, iu] = unique(ts.Time, 'last');
            sig.(nm{1}) = interp1(tu, squeeze(ts.Data(iu)), (0:Ts:tStop).', 'previous', 'extrap');
        end
        if isempty(ref), ref = sig; end
        tg = (0:Ts:tStop).'; sc = tg >= 2;
        eRms = sqrt(mean(sig.e_T(sc).^2)); eRmsRef = sqrt(mean(ref.e_T(sc).^2));
        row = table({ctrl}, {cfg}, tStop, wall, (L.tcall(end) - L.tcall(w2(1))) / (t(end) - t(w2(1))), mean(perS), q(ps, 0.5), q(ps, 0.99), q(ps, 0.999), max(perS), ...
            100 * mean(perS > 1.5), q(ls, 0.5), q(ls, 0.99), q(ls, 0.999), max(lateS), sum(lateS > 0.5), sum(lateS > 1), sum(lateS > 2), runMax, ...
            eRms, 100 * (eRms - eRmsRef) / eRmsRef, max(abs(sig.T_s - ref.T_s)), 1e6 * mean(L.tin), ...
            'VariableNames', {'Ctrl', 'Config', 'tStop_s', 'Wall_s', 'RealTimeFactor', 'Per_mean_ms', 'Per_p50_ms', 'Per_p99_ms', 'Per_p999_ms', 'Per_max_ms', ...
            'Per_over1p5ms_pct', 'Late_p50_ms', 'Late_p99_ms', 'Late_p999_ms', 'Late_max_ms', 'Late_over0p5ms', 'Late_over1ms', 'Late_over2ms', 'Late_longest_run', ...
            'E_RMS_Nm', 'dE_RMS_vs_var_pct', 'MaxAbs_dTs_vs_var_Nm', 'CtrlCall_mean_us'});
        T = [T; row]; %#ok<AGROW>
        fprintf('G0 %-6s %-18s wall %6.1f s | period ms mean %.3f p99 %.3f max %7.2f | late ms p99 %.3f max %7.2f, >1ms %d, >2ms %d | dE %+.3f%%\n', ...
                ctrl, cfg, wall, row.Per_mean_ms, row.Per_p99_ms, row.Per_max_ms, row.Late_p99_ms, row.Late_max_ms, row.Late_over1ms, row.Late_over2ms, row.dE_RMS_vs_var_pct);
        if tStop > 50
            d = struct('lag_ms', single(lag), 'period_ms', single(per), 'tin_s', single(L.tin));
            save(fullfile(outDir, sprintf('PIL_G0_%s_%s_%s.mat', ctrl, cfg, pcTag)), '-struct', 'd');
        end
        if isfile(outFile), old = readtable(outFile, 'Delimiter', ',');
            old = old(~(strcmp(old.Ctrl, ctrl) & strcmp(old.Config, cfg)), :);
            writetable([old; row], outFile);
        else
            writetable(row, outFile);
        end
        bdclose('all');                                  % never save the modified model
        Simulink.sdi.clear;
    end
end
pil_step('close');
evalin('base', 'clear sc_theta1 sc_v sc_mu');
end

function addPacer(mdl)
% Digital Clock (1 ms) -> MATLAB Function calling rt_pace; added to the loaded model only.
add_block('simulink/Sources/Digital Clock', [mdl '/G0_clock'], 'SampleTime', '1e-3');
blk = [mdl '/G0_pacer'];
add_block('simulink/User-Defined Functions/MATLAB Function', blk);
rt = sfroot;
ch = rt.find('-isa', 'Stateflow.EMChart', 'Path', blk);
ch.Script = sprintf('function G0_pacer(t)\ncoder.extrinsic(''rt_pace'');\nrt_pace(t);\nend\n');
add_line(mdl, 'G0_clock/1', 'G0_pacer/1');
end

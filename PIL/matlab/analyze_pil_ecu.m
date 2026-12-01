function analyze_pil_ecu(workDir)
%ANALYZE_PIL_ECU  Compare every real-time run of the ECU mode (PIL/results/rt_ecu) with MIL, both with ode3 1 ms and seed 99999:
%   (a) the original MIL model (no delay);
%   (b) MIL with the delays measured step by step in that run (pil_add_ecu_delay): the controller samples T_s delayed by
%       D_T(k) = k - k_used(k) steps and v, a_y delayed by D_E(k) = k - k_esc(k) steps.
% Output: PIL/results/rt_ecu/PIL_RT_vs_MIL_s99999.csv; the MIL signals in <workDir>/mil_ecu_sig (single), used by the figures.

if nargin < 1, workDir = 'D:\tmp\pil_rt'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
addpath(fullfile(pilDir, 'matlab'));
Simulink.fileGenControl('set', 'CacheFolder', fullfile(workDir, 'cache_an'), 'CodeGenFolder', fullfile(workDir, 'code_an'), 'createDir', true);
rtDir = fullfile(pilDir, 'results', 'rt_ecu');
milDir = fullfile(workDir, 'mil_ecu_sig'); if ~isfolder(milDir), mkdir(milDir); end
R = readtable(fullfile(rtDir, 'PIL_RT_summary_s99999.csv'), 'Delimiter', ',');
R = sortrows(R, {'Ctrl', 'Case', 'Tag'});
TC = make_cases('SSW');
out = table();
loaded = '';
for i = 1:height(R)
    ctrl = R.Ctrl{i}; ca = R.Case{i}; tag = R.Tag{i};
    S = TC(strcmp({TC.tag}, ca));
    rt = load(fullfile(rtDir, sprintf('PIL_RT_%s_%s_%s_s99999.mat', ctrl, ca, tag)));
    if numel(rt.sig.T_s) ~= numel(S.t), continue; end                  % short trial runs are not compared
    if ~strcmp(ctrl, loaded)
        evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
        loaded = ctrl;
    end
    mdl = ['Model_' ctrl];
    vars = sensor_noise_vars(99999); vars.ctrl_delay = 0;

    f0 = fullfile(milDir, sprintf('%s_%s_mil.mat', ctrl, ca));
    if isfile(f0)
        L0 = load(f0);
    else
        bdclose('all'); load_system(mdl);
        set_param(mdl, 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3');
        [~, L] = pil_run_metrics(mdl, S, vars);
        L0 = struct('t', L.t, 'T_s', L.T_s, 'e_T', L.e_T, 'T_a', L.T_a);
        save(f0, '-struct', 'L0');
    end

    n = numel(rt.pc.k_used); k = (1:n).';
    DT = min(max(k - double(rt.pc.k_used), 0), 300);
    DE = min(max(k - double(rt.pc.k_esc), 0), 300);
    assignin('base', 'pil_DT', [(k - 1) * 1e-3, DT]);
    assignin('base', 'pil_DE', [(k - 1) * 1e-3, DE]);
    assignin('base', 'pil_v0', rt.pc.u(1, 2));
    bdclose('all'); load_system(mdl);
    set_param(mdl, 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3');
    pil_add_ecu_delay(ctrl);
    [~, Lq] = pil_run_metrics(mdl, S, vars);
    bdclose('all');
    d = struct('t', Lq.t, 'T_s', single(Lq.T_s), 'e_T', single(Lq.e_T), 'T_a', single(Lq.T_a));
    save(fullfile(milDir, sprintf('%s_%s_%s_delay.mat', ctrl, ca, tag)), '-struct', 'd');

    Lr = struct('t', S.t, 'T_s', double(rt.sig.T_s), 'e_T', double(rt.sig.e_T), 'T_a', double(rt.sig.T_a));
    M0 = pil_score(L0); Mq = pil_score(Lq); Mr = pil_score(Lr);
    w = S.t >= 2;
    rms_ = @(x) sqrt(mean(x(w).^2));
    pct = @(a, b) 100 * (a - b) / b;
    sc = k >= 2001;
    row = table({ctrl}, {ca}, {tag}, mean(DT(sc)), mean(DE(sc)), ...
        M0.E_RMS_Nm, Mq.E_RMS_Nm, Mr.E_RMS_Nm, pct(Mr.E_RMS_Nm, M0.E_RMS_Nm), pct(Mr.E_RMS_Nm, Mq.E_RMS_Nm), pct(Mq.E_RMS_Nm, M0.E_RMS_Nm), ...
        M0.S_Nm, Mq.S_Nm, Mr.S_Nm, pct(Mr.S_Nm, M0.S_Nm), pct(Mr.S_Nm, Mq.S_Nm), pct(Mq.S_Nm, M0.S_Nm), ...
        rms_(Lr.T_a - L0.T_a), rms_(Lr.T_a - Lq.T_a), max(abs(Lr.T_a(w) - L0.T_a(w))), max(abs(Lr.T_a(w) - Lq.T_a(w))), ...
        rms_(Lr.T_s - L0.T_s), rms_(Lr.T_s - Lq.T_s), max(abs(Lr.T_s(w) - L0.T_s(w))), max(abs(Lr.T_s(w) - Lq.T_s(w))), ...
        'VariableNames', {'Ctrl', 'Case', 'Tag', 'DelayT_mean_ms', 'DelayE_mean_ms', ...
        'E_MIL', 'E_MILdelay', 'E_RT', 'dE_RT_MIL_pct', 'dE_RT_MILdelay_pct', 'dE_MILdelay_MIL_pct', ...
        'S_MIL', 'S_MILdelay', 'S_RT', 'dS_RT_MIL_pct', 'dS_RT_MILdelay_pct', 'dS_MILdelay_MIL_pct', ...
        'RMS_dTa_RT_MIL', 'RMS_dTa_RT_MILdelay', 'Max_dTa_RT_MIL', 'Max_dTa_RT_MILdelay', ...
        'RMS_dTs_RT_MIL', 'RMS_dTs_RT_MILdelay', 'Max_dTs_RT_MIL', 'Max_dTs_RT_MILdelay'});
    out = [out; row]; %#ok<AGROW>
    writetable(out, fullfile(rtDir, 'PIL_RT_vs_MIL_s99999.csv'));
    fprintf('AN %-6s %-6s %-5s D %.2f/%.2f | E: MIL %.4f MIL+D %.4f RT %.4f (RT-MIL %+.2f %%, RT-MIL+D %+.2f %%) | S: %+.2f %% %+.2f %% | rms dTa %.4f -> %.4f\n', ...
        ctrl, ca, tag, row.DelayT_mean_ms, row.DelayE_mean_ms, M0.E_RMS_Nm, Mq.E_RMS_Nm, Mr.E_RMS_Nm, row.dE_RT_MIL_pct, ...
        row.dE_RT_MILdelay_pct, row.dS_RT_MIL_pct, row.dS_RT_MILdelay_pct, row.RMS_dTa_RT_MIL, row.RMS_dTa_RT_MILdelay);
    Simulink.sdi.clear;
end
bdclose('all');
disp('[AnalyzePilEcu] DONE');
end

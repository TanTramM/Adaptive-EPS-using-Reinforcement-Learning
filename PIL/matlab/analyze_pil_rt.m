function analyze_pil_rt(workDir)
%ANALYZE_PIL_RT  Compare every real-time run (PIL/results/rt) with MIL: (a) MIL without delay and (b) MIL with the delay measured
%   in that run (its mean), both with the fixed-step solver ode3 1 ms of the real-time runs.
%
%   satMode 1 runs: the delay is put on the applied torque (T_a_lim not delayed, pil_add_act_delay);
%   satMode 0 runs: the delay is ctrl_delay (before the Actuator, T_a_lim delayed as well);
%   and (c) MIL that replays the measured delay of every step as a whole number of periods (pil_add_delay_seq): the transport delay
%   of (b) interpolates when the mean delay is not a whole number of milliseconds, which smooths the command and lowers S.
% Needs the signals of the sweep (run_pil_sweep, tag ode3) in <workDir>/sweep_sig.
% Output: PIL/results/rt/PIL_RT_vs_MIL_s99999.csv, signals of the delayed MIL runs in <workDir>/mil_delay_sig.

if nargin < 1, workDir = 'D:\tmp\pil_rt'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
addpath(fullfile(pilDir, 'matlab'));
Simulink.fileGenControl('set', 'CacheFolder', fullfile(workDir, 'cache_an'), 'CodeGenFolder', fullfile(workDir, 'code_an'), 'createDir', true);
rtDir = fullfile(pilDir, 'results', 'rt');
milDir = fullfile(workDir, 'mil_delay_sig'); if ~isfolder(milDir), mkdir(milDir); end
R = readtable(fullfile(rtDir, 'PIL_RT_summary_s99999.csv'), 'Delimiter', ',');
R = sortrows(R, {'Ctrl', 'SatMode', 'Case', 'Tag'});
TC = make_cases('SSW');
out = table();
loaded = '';
for i = 1:height(R)
    ctrl = R.Ctrl{i}; ca = R.Case{i}; tag = R.Tag{i}; sm = R.SatMode(i);
    D = R.Delay_mean_ms(i);
    S = TC(strcmp({TC.tag}, ca));
    rt = load(fullfile(rtDir, sprintf('PIL_RT_%s_%s_%s_s99999.mat', ctrl, ca, tag)));
    if numel(rt.sig.T_s) ~= numel(S.t), continue; end                  % short trial runs are not compared
    m0 = load(fullfile(workDir, 'sweep_sig', sprintf('%s_%s_ode3.mat', ctrl, ca)));
    % MIL with the measured delay
    mdl = ['Model_' ctrl];
    kind = sprintf('%s_%d', ctrl, sm);
    if ~strcmp(kind, loaded)
        evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
        bdclose('all'); load_system(mdl);
        set_param(mdl, 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3');
        if sm == 1, pil_add_act_delay(ctrl); end
        loaded = kind;
    end
    vars = sensor_noise_vars(99999);
    vars.ctrl_delay = 0;
    if sm == 1
        vars.pil_delay_act = D / 1000; assignin('base', 'pil_delay_act', D / 1000);
    else
        vars.ctrl_delay = D / 1000; assignin('base', 'ctrl_delay', D / 1000);
    end
    [Md, Ld] = pil_run_metrics(mdl, S, vars);
    assignin('base', 'ctrl_delay', 0);
    d = struct('T_s', single(Ld.T_s), 'e_T', single(Ld.e_T), 'T_a', single(Ld.T_a));
    save(fullfile(milDir, sprintf('%s_%s_%s.mat', ctrl, ca, tag)), '-struct', 'd');

    L0 = struct('t', S.t, 'T_s', double(m0.T_s), 'e_T', double(m0.e_T), 'T_a', double(m0.T_a));
    Lr = struct('t', S.t, 'T_s', double(rt.sig.T_s), 'e_T', double(rt.sig.e_T), 'T_a', double(rt.sig.T_a));
    M0 = pil_score(L0); Mr = pil_score(Lr);
    w = S.t >= 2;
    rms_ = @(x) sqrt(mean(x(w).^2));
    pct = @(a, b) 100 * (a - b) / b;
    row = table({ctrl}, {ca}, {tag}, sm, D, ...
        M0.E_RMS_Nm, Md.E_RMS_Nm, Mr.E_RMS_Nm, pct(Mr.E_RMS_Nm, M0.E_RMS_Nm), pct(Mr.E_RMS_Nm, Md.E_RMS_Nm), pct(Md.E_RMS_Nm, M0.E_RMS_Nm), ...
        M0.S_Nm, Md.S_Nm, Mr.S_Nm, pct(Mr.S_Nm, M0.S_Nm), pct(Mr.S_Nm, Md.S_Nm), pct(Md.S_Nm, M0.S_Nm), ...
        rms_(Lr.T_a - L0.T_a), rms_(Lr.T_a - Ld.T_a), max(abs(Lr.T_a(w) - L0.T_a(w))), max(abs(Lr.T_a(w) - Ld.T_a(w))), ...
        rms_(Lr.T_s - L0.T_s), rms_(Lr.T_s - Ld.T_s), max(abs(Lr.T_s(w) - L0.T_s(w))), max(abs(Lr.T_s(w) - Ld.T_s(w))), ...
        'VariableNames', {'Ctrl', 'Case', 'Tag', 'SatMode', 'Delay_mean_ms', ...
        'E_MIL', 'E_MILdelay', 'E_RT', 'dE_RT_MIL_pct', 'dE_RT_MILdelay_pct', 'dE_MILdelay_MIL_pct', ...
        'S_MIL', 'S_MILdelay', 'S_RT', 'dS_RT_MIL_pct', 'dS_RT_MILdelay_pct', 'dS_MILdelay_MIL_pct', ...
        'RMS_dTa_RT_MIL', 'RMS_dTa_RT_MILdelay', 'Max_dTa_RT_MIL', 'Max_dTa_RT_MILdelay', ...
        'RMS_dTs_RT_MIL', 'RMS_dTs_RT_MILdelay', 'Max_dTs_RT_MIL', 'Max_dTs_RT_MILdelay'});
    % MIL that applies the command with the delay sequence measured in this run, step by step (pil_add_delay_seq)
    bdclose('all'); loaded = '';
    load_system(mdl);
    set_param(mdl, 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3');
    pil_add_delay_seq(ctrl, sm);
    k = (1:numel(rt.pc.k_used)).';
    Dk = min(max(k - double(rt.pc.k_used), 0), 200);
    assignin('base', 'pil_delay_seq', [(k - 1) * 1e-3, Dk]);
    vars = sensor_noise_vars(99999); vars.ctrl_delay = 0;
    [Mq, Lq] = pil_run_metrics(mdl, S, vars);
    bdclose('all');
    d = struct('T_s', single(Lq.T_s), 'e_T', single(Lq.e_T), 'T_a', single(Lq.T_a));
    save(fullfile(milDir, sprintf('%s_%s_%s_seq.mat', ctrl, ca, tag)), '-struct', 'd');
    row.E_MILseq = Mq.E_RMS_Nm; row.dE_RT_MILseq_pct = pct(Mr.E_RMS_Nm, Mq.E_RMS_Nm);
    row.S_MILseq = Mq.S_Nm; row.dS_RT_MILseq_pct = pct(Mr.S_Nm, Mq.S_Nm);
    row.RMS_dTa_RT_MILseq = rms_(Lr.T_a - Lq.T_a); row.Max_dTa_RT_MILseq = max(abs(Lr.T_a(w) - Lq.T_a(w)));
    row.RMS_dTs_RT_MILseq = rms_(Lr.T_s - Lq.T_s); row.Max_dTs_RT_MILseq = max(abs(Lr.T_s(w) - Lq.T_s(w)));
    fprintf('   seq: E MIL %.4f (RT-MIL %+.3f %%) | S %.4f (RT-MIL %+.2f %%) | rms dTa %.4f\n', Mq.E_RMS_Nm, row.dE_RT_MILseq_pct, ...
        Mq.S_Nm, row.dS_RT_MILseq_pct, row.RMS_dTa_RT_MILseq);
    out = [out; row]; %#ok<AGROW>
    writetable(out, fullfile(rtDir, 'PIL_RT_vs_MIL_s99999.csv'));
    fprintf('AN %-6s %-6s %-5s D %.2f | E: MIL %.4f MIL+D %.4f RT %.4f (RT-MIL %+.2f %%, RT-MIL+D %+.2f %%) | S: %+.2f %% %+.2f %% | rms dTa %.4f -> %.4f\n', ...
        ctrl, ca, tag, D, M0.E_RMS_Nm, Md.E_RMS_Nm, Mr.E_RMS_Nm, row.dE_RT_MIL_pct, row.dE_RT_MILdelay_pct, row.dS_RT_MIL_pct, ...
        row.dS_RT_MILdelay_pct, row.RMS_dTa_RT_MIL, row.RMS_dTa_RT_MILdelay);
end
bdclose('all');
disp('[AnalyzePilRt] DONE');
end

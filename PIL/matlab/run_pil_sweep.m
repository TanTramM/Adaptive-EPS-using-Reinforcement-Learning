function run_pil_sweep(ctrl, workDir)
%RUN_PIL_SWEEP  MIL runs of one controller that change one deployment quantity at a time (no board).
%
%   run_pil_sweep('PID', 'D:\tmp\pil_rt')
%
% Cases STEADY, SLIP, WEAVE (set SSW), seed 99999. Original models Model/original/Controllers/<ctrl>/Model_<ctrl>.mdl, changed in
% memory only. One row per run is appended to PIL/results/sweep/PIL_sweep_<ctrl>_s99999.csv; runs already in the file are skipped.
%   base      variable-step solver of the model, nothing changed (must equal PIL/results/ssw_mil)
%   ode3      fixed step 1 ms (reference of the real-time runs)
%   dcmd<d>   ctrl_delay = d ms (delay on the command before the Actuator; T_a_lim is delayed too)
%   dact<d>   delay d ms on the applied torque after the Actuator (T_a_lim not delayed); not run for Map (no T_a_lim input)
%   fm<f>     motor bandwidth f Hz (nominal 100)
%   gain<g>   motor torque gain act_gain_mult (nominal 1)
%   can<T>    update period of v and a_y, T ms (nominal 10)
% Signals on the 1 ms grid are saved for base, ode3, dcmd and dact runs to <workDir>/sweep_sig (outside the repository).
% Plan: PIL/docs/KeHoach_PIL.md sections 11.0b and 11.0c.

if nargin < 2, workDir = 'D:\tmp\pil_rt'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
addpath(fullfile(pilDir, 'matlab'));
Simulink.fileGenControl('set', 'CacheFolder', fullfile(workDir, ['cache_' ctrl]), 'CodeGenFolder', fullfile(workDir, ['code_' ctrl]), 'createDir', true);
outDir = fullfile(pilDir, 'results', 'sweep'); if ~isfolder(outDir), mkdir(outDir); end
sigDir = fullfile(workDir, 'sweep_sig'); if ~isfolder(sigDir), mkdir(sigDir); end
outFile = fullfile(outDir, sprintf('PIL_sweep_%s_s99999.csv', ctrl));

evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
TC = make_cases('SSW');
mdl = ['Model_' ctrl];

J = job('base', 'var', 0, 0, 100, 1, 10);
J(end + 1) = job('ode3', 'ode3', 0, 0, 100, 1, 10);
for d = [1 2 3 5 10], J(end + 1) = job(sprintf('dcmd%d', d), 'var', d, 0, 100, 1, 10); end %#ok<AGROW>
if ~strcmp(ctrl, 'Map')
    for d = [1 2 3 5 10], J(end + 1) = job(sprintf('dact%d', d), 'var', 0, d, 100, 1, 10); end %#ok<AGROW>
end
for f = [50 25], J(end + 1) = job(sprintf('fm%d', f), 'var', 0, 0, f, 1, 10); end
for g = [0.8 1.2], J(end + 1) = job(sprintf('gain%g', g), 'var', 0, 0, 100, g, 10); end
for T = [20 50 100], J(end + 1) = job(sprintf('can%d', T), 'var', 0, 0, 100, 1, T); end

loadedKind = '';
for ij = 1:numel(J)
    q = J(ij);
    kind = q.solver; if q.dact > 0, kind = [kind '_act']; end
    for ic = 1:numel(TC)
        S = TC(ic);
        if isfile(outFile)
            old = readtable(outFile, 'Delimiter', ',');
            if any(strcmp(old.Tag, q.tag) & strcmp(old.Case, S.tag)), continue; end
        end
        if ~strcmp(kind, loadedKind)                      % (re)load the model in the form this job needs
            bdclose('all'); load_system(mdl);
            if strcmp(q.solver, 'ode3'), set_param(mdl, 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3'); end
            if q.dact > 0, pil_add_act_delay(ctrl); end
            loadedKind = kind;
        end
        vars = sensor_noise_vars(99999);
        vars.sens_Tupd_v = q.Tcan / 1000; vars.sens_Tupd_a_y = q.Tcan / 1000;
        vars.ctrl_delay = q.dcmd / 1000;
        vars.motor_wm = 2 * pi * q.fm;
        vars.act_gain_mult = q.gain;
        if q.dact > 0, vars.pil_delay_act = q.dact / 1000; assignin('base', 'pil_delay_act', q.dact / 1000); end
        try
            [M, L] = pil_run_metrics(mdl, S, vars);
        catch err
            fprintf('SWEEP %s %s %s FAILED: %s\n', ctrl, q.tag, S.tag, regexprep(err.message, '[\r\n]+', ' '));
            loadedKind = '';
            continue;
        end
        row = table({ctrl}, {S.tag}, {q.tag}, {q.solver}, q.dcmd, q.dact, q.fm, q.gain, q.Tcan, M.E_RMS_Nm, M.S_Nm, M.MaxAbs_eT_Nm, ...
            M.MaxAbs_Ts_Nm, M.MaxAbs_Ta_Nm, M.Wall_s, 'VariableNames', {'Ctrl', 'Case', 'Tag', 'Solver', 'DelayCmd_ms', 'DelayAct_ms', ...
            'Fm_Hz', 'Gain', 'Tcan_ms', 'E_RMS_Nm', 'S_Nm', 'MaxAbs_eT_Nm', 'MaxAbs_Ts_Nm', 'MaxAbs_Ta_Nm', 'Wall_s'});
        if isfile(outFile), writetable([readtable(outFile, 'Delimiter', ','); row], outFile); else, writetable(row, outFile); end
        if any(strcmp(q.tag, {'base', 'ode3'})) || q.dcmd > 0 || q.dact > 0
            d = struct('T_s', single(L.T_s), 'e_T', single(L.e_T), 'T_a', single(L.T_a));
            save(fullfile(sigDir, sprintf('%s_%s_%s.mat', ctrl, S.tag, q.tag)), '-struct', 'd');
        end
        fprintf('SWEEP %-6s %-7s %-6s E_RMS %.5f S %.5f wall %.1f s\n', ctrl, q.tag, S.tag, M.E_RMS_Nm, M.S_Nm, M.Wall_s);
    end
end
bdclose('all');
fprintf('SWEEP %s DONE\n', ctrl);
end

function q = job(tag, solver, dcmd, dact, fm, gain, Tcan)
q = struct('tag', tag, 'solver', solver, 'dcmd', dcmd, 'dact', dact, 'fm', fm, 'gain', gain, 'Tcan', Tcan);
end

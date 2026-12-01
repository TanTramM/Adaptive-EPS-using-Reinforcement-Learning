function test_pil_ecu_mil(cases, workDir)
%TEST_PIL_ECU_MIL  Checks before the real-time runs of the ECU mode:
%   (a) the MIL model of pil_add_ecu_delay with D_T = D_E = 0 equals the original MIL model (ode3 1 ms, seed 99999);
%   (b) in the logged MIL runs, v and a_y at the controller input change only at steps k with mod(k, 10) = 0 (k from 0),
%       the steps at which the bridge sends the ESC frame.
if nargin < 1 || isempty(cases), cases = {'STEADY', 'SLIP', 'WEAVE'}; end
if nargin < 2, workDir = 'D:\tmp\pil_rt'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
addpath(fullfile(pilDir, 'matlab'));
Simulink.fileGenControl('set', 'CacheFolder', fullfile(workDir, 'cache_t'), 'CodeGenFolder', fullfile(workDir, 'code_t'), 'createDir', true);
ctrls = {'Map', 'PID', 'MapPID'}; pass = true;
allCases = {'STEADY', 'SLIP', 'WEAVE'};
for ic = 1:3
    for ik = 1:3
        D = load(fullfile(pilDir, 'results', sprintf('PIL_%s_%s_io_s99999.mat', ctrls{ic}, allCases{ik})));
        chg = find(any(diff(D.u(:, 2:3)) ~= 0, 2));       % 0-based step of the new value = chg
        nBad = sum(mod(chg, 10) ~= 0);
        fprintf('phase %-6s %-6s: %d changes of v or a_y, %d off the 10 ms grid\n', ctrls{ic}, allCases{ik}, numel(chg), nBad);
        pass = pass && nBad == 0;
    end
end
TC = make_cases('SSW');
for ic = 1:3
    ctrl = ctrls{ic};
    evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
    mdl = ['Model_' ctrl];
    for ik = 1:numel(cases)
        S = TC(strcmp({TC.tag}, cases{ik}));
        vars = sensor_noise_vars(99999); vars.ctrl_delay = 0;
        bdclose('all'); load_system(mdl);
        set_param(mdl, 'SolverType', 'Fixed-step', 'Solver', 'ode3', 'FixedStep', '1e-3');
        [M0, L0] = pil_run_metrics(mdl, S, vars);
        pil_add_ecu_delay(ctrl);
        assignin('base', 'pil_DT', [S.t, 0 * S.t]); assignin('base', 'pil_DE', [S.t, 0 * S.t]);
        assignin('base', 'pil_v0', S.v(1));
        [M1, L1] = pil_run_metrics(mdl, S, vars);
        bdclose('all');
        dTa = max(abs(L1.T_a - L0.T_a)); dTs = max(abs(L1.T_s - L0.T_s));
        dE = abs(M1.E_RMS_Nm / M0.E_RMS_Nm - 1); dS = abs(M1.S_Nm / M0.S_Nm - 1);
        fprintf('D=0 %-6s %-6s: E %.6f / %.6f (rel %.2g) S %.6f / %.6f (rel %.2g) max dTa %.3g dTs %.3g\n', ctrl, S.tag, ...
            M1.E_RMS_Nm, M0.E_RMS_Nm, dE, M1.S_Nm, M0.S_Nm, dS, dTa, dTs);
        pass = pass && dE <= 1e-6 && dS <= 1e-6;
    end
end
if pass, disp('[PilEcuMil] TEST PASS'); else, disp('[PilEcuMil] TEST FAIL'); end
end

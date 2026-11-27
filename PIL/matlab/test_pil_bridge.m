function res = test_pil_bridge(ctrlNames, tStop, caseTag)
%TEST_PIL_BRIDGE  Closed-loop Model_<Ctrl>_PIL in 'sil_d' mode against MIL (seed 99999), at the samples k*Ts_ctrl.
%
%   test_pil_bridge                          % Map, PID, MapPID, case STEADY (thesis set SSW), first 5 s
%   test_pil_bridge({'PID'}, 10, 'SLIP')
%
% Two comparisons per controller (T_a of the controller block, step by step):
%   (1) replay: the inputs logged by pil_step fed to ctrl_sil_d('run') give the same T_a  -> wiring, order of ports, init are right.
%   (2) MIL: the original Model_<Ctrl>. ctrl_step takes T_a_lim of the previous step (ctrl_api.h), which the PIL model provides
%       through a Unit Delay on T_a_lim, so all three controllers must match MIL to rounding.
% [PilBridge] TEST PASS needs (1) < 1e-9 and (2) < 1e-6 N.m, (2) measured BEFORE the first step where an input differs: a 1e-13
% difference of the plant state flips a sensor quantizer (0.01 N.m step) now and then and the loop then differs for a while
% (printed as full-run max). Compare metrics, not samples, after the first flip.
% Plan: PIL/docs/KeHoach_PIL.md section 5.3, step 4.

if nargin < 1 || isempty(ctrlNames), ctrlNames = {'Map', 'PID', 'MapPID'}; end
if nargin < 2 || isempty(tStop), tStop = 5; end
if nargin < 3 || isempty(caseTag), caseTag = 'STEADY'; end
tol = 1e-6; seed = 99999;
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
TC = make_cases('SSW');
S = TC(strcmp({TC.tag}, caseTag));
assert(numel(S) == 1, 'case %s not found', caseTag);
noiseVars = sensor_noise_vars(seed); sens = sensor_tag(seed);
assignin('base', 'sc_theta1', [S.t S.theta1]);
assignin('base', 'sc_v', [S.t S.v]);
assignin('base', 'sc_mu', [S.t S.mu]);
hasLim = struct('Map', false, 'PID', true, 'MapPID', true);

allOk = true;
res = struct('ctrl', {}, 'dReplay', {}, 'dMIL', {}, 'firstFlip', {}, 'dMILfull', {}, 'nSteps', {}, 'wall', {});
fprintf('%-7s %6s %7s %13s %13s %11s\n', 'ctrl', 'steps', 'wall s', 'replay N.m', 'vs MIL N.m', 'ms/step');
for ic = 1:numel(ctrlNames)
    ctrl = ctrlNames{ic};
    evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
    Ts = evalin('base', iff(strcmp(ctrl, 'PID'), 'Ts_ctrl', [ctrl '_Ts_ctrl']));
    N = round(tStop / Ts) + 1;
    mdl = build_pil_model(ctrl, true);
    pil_step('mode', 'sil_d');
    load_system(mdl);
    tw = tic; sim(makeInput(mdl, tStop, noiseVars)); wall = toc(tw);
    close_system(mdl, 0);
    L = pil_step('log');
    assert(numel(L.T_a) == N, '%s: %d controller calls, expected %d', ctrl, numel(L.T_a), N);
    % (1) replay of the logged inputs
    ctrl_sil_d('init', L.ctrlId);
    dReplay = max(abs(ctrl_sil_d('run', L.u) - L.T_a));
    % (2) MIL; the logged MIL inputs hold T_a_lim of the same step, the C code gets the previous one
    ref = load(fullfile(pilDir, 'results', sprintf('PIL_%s_%s_io_%s.mat', ctrl, caseTag, sens)));
    uRef = ref.u(1:N, :); uRef(:, 4) = [0; ref.u(1:N-1, 4)];
    cols = 1:3; if hasLim.(ctrl), cols = 1:4; end
    dMILfull = max(abs(L.T_a - ref.y(1:N)));
    firstFlip = find(any(abs(L.u(:, cols) - uRef(:, cols)) > 1e-9, 2), 1);   % first step where the inputs differ (a quantizer flipped)
    if isempty(firstFlip), firstFlip = N + 1; end
    dMIL = max(abs(L.T_a(1:firstFlip-1) - ref.y(1:firstFlip-1)));    % T_a difference before the first flip
    fprintf('%-7s %6d %7.2f %13.3g %13.3g %11.3f   (first input flip k=%d, full-run max vs MIL %.3g)\n', ctrl, N, wall, dReplay, dMIL, 1e3 * wall / N, firstFlip, dMILfull);
    res(end + 1) = struct('ctrl', ctrl, 'dReplay', dReplay, 'dMIL', dMIL, 'firstFlip', firstFlip, 'dMILfull', dMILfull, 'nSteps', N, 'wall', wall); %#ok<AGROW>
    allOk = allOk && dReplay < 1e-9 && dMIL < tol && firstFlip > min(100, N);
end
pil_step('close');
evalin('base', 'clear sc_theta1 sc_v sc_mu');
if allOk, disp('[PilBridge] TEST PASS'); else, disp('[PilBridge] TEST FAIL'); end
end

function in = makeInput(mdl, tStop, noiseVars)
in = Simulink.SimulationInput(mdl);
in = in.setModelParameter('StopTime', sprintf('%.15g', tStop));
fn = fieldnames(noiseVars);
for k = 1:numel(fn), in = in.setVariable(fn{k}, noiseVars.(fn{k})); end
end

function v = iff(c, a, b)
if c, v = a; else, v = b; end
end


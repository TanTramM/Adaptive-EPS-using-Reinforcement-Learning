function log_ctrl_io(ctrlNames, caseTags, runSeed, caseSet)
%LOG_CTRL_IO Run the MIL closed loop and log the input and output of the controller block every Ts_ctrl.
%
%   log_ctrl_io                                  % Map, PID, MapPID x STEADY, SLIP, WEAVE of the thesis set 'SSW', seed 99999
%   caseSet 'SSW' (default, the thesis cases) or 'V3' (DREWS v3, default set of make_cases)
%   log_ctrl_io({'Map'}, {'SLIP'}, 99999)
%
% For every controller and case it writes PIL/results/PIL_<Ctrl>_<CA>_io_s<seed>.mat with
%   t       (N x 1)  time of the controller samples, t = k Ts_ctrl
%   u       (N x 4)  [T_s v a_y T_a_lim] at the controller input (ports a controller does not have are 0)
%   y       (N x 1)  T_a at the controller output (MIL, double)
%   Ts_ctrl, ctrl, tag, seed
% Logging is switched on a temporary COPY of Model_<Ctrl> in PIL/build/ (the original model is not touched).
% Plan: PIL/docs/KeHoach_PIL.md section 4.1, step 5.

if nargin < 1 || isempty(ctrlNames), ctrlNames = {'Map', 'PID', 'MapPID'}; end
if nargin < 2 || isempty(caseTags), caseTags = {'STEADY', 'SLIP', 'WEAVE'}; end
if nargin < 4 || isempty(caseSet), caseSet = 'SSW'; end
if nargin < 3 || isempty(runSeed), runSeed = 99999; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
buildDir = fullfile(pilDir, 'build'); resDir = fullfile(pilDir, 'results');
if ~isfolder(buildDir), mkdir(buildDir); end
if ~isfolder(resDir), mkdir(resDir); end
if strcmp(caseSet, 'SSW'), TC = make_cases('SSW'); else, TC = make_cases(); end
noiseVars = sensor_noise_vars(runSeed);
sens = sensor_tag(runSeed);
portNames = {'T_s', 'v', 'a_y', 'T_a_lim'};

for ic = 1:numel(ctrlNames)
    ctrl = ctrlNames{ic};
    evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
    if strcmp(ctrl, 'PID'), Ts = evalin('base', 'Ts_ctrl'); else, Ts = evalin('base', [ctrl '_Ts_ctrl']); end
    tmp = prepareCopy(modelDir, buildDir, ctrl, portNames);
    for ik = 1:numel(caseTags)
        S = TC(strcmp({TC.tag}, caseTags{ik}));
        assert(numel(S) == 1, 'case %s not found in make_cases', caseTags{ik});
        assignin('base', 'sc_theta1', [S.t S.theta1]);
        assignin('base', 'sc_v', [S.t S.v]);
        assignin('base', 'sc_mu', [S.t S.mu]);
        in = Simulink.SimulationInput(tmp);
        in = in.setModelParameter('StopTime', sprintf('%.15g', S.t(end)));
        fn = fieldnames(noiseVars);
        for k = 1:numel(fn), in = in.setVariable(fn{k}, noiseVars.(fn{k})); end
        so = sim(in);
        ls = so.get('logsout');
        N = round(S.t(end) / Ts) + 1; t = (0:N-1)' * Ts;
        u = zeros(N, 4);
        for p = 1:4
            if ~any(strcmp(ls.getElementNames, ['in_' portNames{p}])), continue; end   % port the controller does not have
            el = ls.getElement(['in_' portNames{p}]);
            u(:, p) = sampleAt(el, t);
        end
        y = sampleAt(ls.getElement('out_T_a'), t);
        file = fullfile(resDir, sprintf('PIL_%s_%s_io_%s.mat', ctrl, S.tag, sens));
        tag = S.tag; seed = runSeed; Ts_ctrl = Ts; %#ok<NASGU>
        save(file, 't', 'u', 'y', 'Ts_ctrl', 'ctrl', 'tag', 'seed');
        fprintf('log_ctrl_io: %s %s -> %s (%d samples)\n', ctrl, S.tag, file, N);
    end
    close_system(tmp, 0);
end
evalin('base', 'clear sc_theta1 sc_v sc_mu');
end

function name = prepareCopy(modelDir, buildDir, ctrl, portNames)
% Load Model_<Ctrl>, save it as a copy in build/ and switch on logging of the controller ports.
    src = fullfile(modelDir, 'original', 'Controllers', ctrl, ['Model_' ctrl '.mdl']);
    name = ['PILlog_' ctrl];
    if bdIsLoaded(name), close_system(name, 0); end
    load_system(src);
    save_system(['Model_' ctrl], fullfile(buildDir, [name '.mdl']));   % the loaded model is now the copy (original file untouched)
    set_param(name, 'StopFcn', '', 'SignalLogging', 'on', 'SignalLoggingName', 'logsout');
    sub = [name '/Model_' ctrl '/' ctrl];
    assert(~isempty(find_system(name, 'SearchDepth', 3, 'Name', ctrl, 'BlockType', 'SubSystem')), 'controller block %s not found', ctrl);
    ph = get_param(sub, 'PortHandles');
    inBlocks = find_system(sub, 'SearchDepth', 1, 'BlockType', 'Inport');
    for i = 1:numel(inBlocks)
        pname = get_param(inBlocks{i}, 'Name');
        pn = str2double(get_param(inBlocks{i}, 'Port'));
        lh = get_param(ph.Inport(pn), 'Line');
        sp = get_param(lh, 'SrcPortHandle');
        set_param(sp, 'DataLogging', 'on', 'DataLoggingNameMode', 'Custom', 'DataLoggingName', ['in_' pname]);
        assert(any(strcmp(pname, portNames)), 'unexpected controller port %s', pname);
    end
    set_param(ph.Outport(1), 'DataLogging', 'on', 'DataLoggingNameMode', 'Custom', 'DataLoggingName', 'out_T_a');
end

function x = sampleAt(el, t)
% Values of a logged signal at the controller sample times t (the value after the major step at t: last sample with that time stamp).
    tt = el.Values.Time; xx = squeeze(el.Values.Data);
    [tu, iu] = unique(round(tt / 1e-9) * 1e-9, 'last');
    xu = xx(iu);
    x = interp1(tu, xu, t, 'previous', 'extrap');
    hit = abs(interp1(tu, tu, t, 'nearest', 'extrap') - t) < 1e-9;
    assert(all(hit), 'logged signal has no sample at some controller times');
    x = x(:);
    x(hit) = interp1(tu, xu, t(hit), 'nearest', 'extrap');
end

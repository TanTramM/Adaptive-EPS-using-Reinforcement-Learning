function name = build_pil_model(ctrl, overwrite, limDelay)
%BUILD_PIL_MODEL  Copy Model_<Ctrl> to PIL/models/Model_<Ctrl>_PIL.mdl and replace ONLY the controller block by a MATLAB Function
%   that calls pil_step. Plant, Reference, Sensors, AssistLimit, Actuator and the solver stay as in the source (double).
%
%   name = build_pil_model('Map')            % 'Map', 'PID' or 'MapPID'
%   name = build_pil_model('PID', false)     % do not overwrite: writes Model_PID_PIL_1 if the file exists
%
% overwrite defaults to TRUE here (unlike the PRSM builders) because the output is a derived copy that is regenerated from the
% source every time; the source model Model/original/Controllers/<Ctrl>/Model_<Ctrl>.mdl is never written.
% Inside Model_<Ctrl>_PIL/Model_<Ctrl>/<Ctrl> the original ports are kept (same names and order), every other block is removed
% and one MATLAB Function block 'PIL_ctrl' (sample time Ts_ctrl of the controller) calls pil_step('step', [T_s v a_y T_a_lim])
% through coder.extrinsic. Model InitFcn: pil_step('begin', id); StopFcn: pil_step('end') (closes the port in 'pil' mode,
% the original StopFcn that saves results is dropped). Choose the mode before sim: pil_step('mode', 'sil_d'|'sil_s'|'pil').
% Needs load_<ctrl> to have run (Ts_ctrl variable of the controller) before sim.
% Plan: PIL/docs/KeHoach_PIL.md section 5.3, step 3.

if nargin < 2, overwrite = true; end
if nargin < 3, limDelay = true; end   % one-sample delay on T_a_lim: ctrl_step takes T_a_lim of the previous step (ctrl_api.h)
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
ids = struct('Map', 1, 'PID', 2, 'MapPID', 3);
assert(isfield(ids, ctrl), 'unknown controller %s', ctrl);
tsVar = [ctrl '_Ts_ctrl']; if strcmp(ctrl, 'PID'), tsVar = 'Ts_ctrl'; end   % names used by the load_<ctrl> scripts

src = fullfile(modelDir, 'original', 'Controllers', ctrl, ['Model_' ctrl '.mdl']);
outDir = fullfile(pilDir, 'models');
if ~isfolder(outDir), mkdir(outDir); end
name = ['Model_' ctrl '_PIL'];
if ~overwrite
    base = name; i = 0;
    while isfile(fullfile(outDir, [name '.mdl'])), i = i + 1; name = sprintf('%s_%d', base, i); end
end
if bdIsLoaded(name), close_system(name, 0); end
if bdIsLoaded(['Model_' ctrl]), close_system(['Model_' ctrl], 0); end

load_system(src);
save_system(['Model_' ctrl], fullfile(outDir, [name '.mdl']));   % the loaded model becomes the copy (source file untouched)
assert(bdIsLoaded(name), 'copy %s not loaded', name);

sub = [name '/Model_' ctrl '/' ctrl];
assert(strcmp(get_param(sub, 'BlockType'), 'SubSystem'), 'controller block %s not found', sub);
% keep the ports, remove everything else inside the controller block
lines = find_system(sub, 'SearchDepth', 1, 'FindAll', 'on', 'Type', 'line');
for i = 1:numel(lines)
    if ishandle(lines(i)) && strcmp(get_param(lines(i), 'Type'), 'line'), try, delete_line(lines(i)); catch, end, end   %#ok<TRYNC> (branches vanish with their trunk)
end
blks = find_system(sub, 'SearchDepth', 1, 'Type', 'Block');
inNames = {}; outNames = {};
for i = 1:numel(blks)
    if strcmp(blks{i}, sub), continue; end
    bt = get_param(blks{i}, 'BlockType');
    if strcmp(bt, 'Inport')
        inNames{str2double(get_param(blks{i}, 'Port'))} = get_param(blks{i}, 'Name'); %#ok<AGROW>
    elseif strcmp(bt, 'Outport')
        outNames{end + 1} = get_param(blks{i}, 'Name'); %#ok<AGROW>
    else
        delete_block(blks{i});
    end
end
assert(isequal(outNames, {'T_a'}), 'controller output must be T_a');
portNames = {'T_s', 'v', 'a_y', 'T_a_lim'};
assert(all(ismember(inNames, portNames)), 'unexpected controller input port');

% MATLAB Function block
blk = [sub '/PIL_ctrl'];
add_block('simulink/User-Defined Functions/MATLAB Function', blk, 'Position', [260 40 400 40 + 30 * max(numel(inNames), 2)]);
code = sprintf('function y = PIL_ctrl(%s)\n', strjoin(inNames, ', '));
code = [code sprintf(['%% Calls the controller of PIL/matlab/pil_step.m (sil_d, sil_s or board), once per sample.\n' ...
                      'coder.extrinsic(''pil_step'');\n' 'u = zeros(1, 4);\n'])];
for i = 1:numel(inNames)
    code = [code sprintf('u(%d) = %s;\n', find(strcmp(portNames, inNames{i})), inNames{i})]; %#ok<AGROW>
end
code = [code sprintf('y = 0;\ny = pil_step(''step'', u);\n')];
rt = sfroot;
ch = rt.find('-isa', 'Stateflow.EMChart', 'Path', blk);
assert(numel(ch) == 1, 'MATLAB Function chart not found');
ch.Script = code;
ch.ChartUpdate = 'DISCRETE';
ch.SampleTime = tsVar;
% wire: Inport i -> PIL_ctrl input i (inputs appear in the order of the function signature = inNames), PIL_ctrl -> T_a
for i = 1:numel(inNames)
    if strcmp(inNames{i}, 'T_a_lim') && limDelay
        % T_a_lim = clipped T_a of the same step, so a block that takes it and returns T_a in ONE call is an algebraic loop.
        % ctrl_step therefore takes T_a_lim of the previous step and finishes that step's integrator update first, which is
        % exactly the Simulink controller (no direct feedthrough from T_a_lim). The delay supplies T_a_lim(k-1).
        add_block('simulink/Discrete/Unit Delay', [sub '/Delay_T_a_lim'], 'SampleTime', tsVar, 'InitialCondition', '0', ...
                  'Position', [150 40 + 30 * (i - 1) 190 70 + 30 * (i - 1)]);
        add_line(sub, 'T_a_lim/1', 'Delay_T_a_lim/1', 'autorouting', 'on');
        add_line(sub, 'Delay_T_a_lim/1', sprintf('PIL_ctrl/%d', i), 'autorouting', 'on');
    else
        add_line(sub, [inNames{i} '/1'], sprintf('PIL_ctrl/%d', i), 'autorouting', 'on');
    end
end
add_line(sub, 'PIL_ctrl/1', 'T_a/1', 'autorouting', 'on');

set_param(name, 'InitFcn', sprintf('pil_step(''begin'', %d);', ids.(ctrl)), 'StopFcn', 'pil_step(''end'');');
save_system(name);
close_system(name, 0);
fprintf('build_pil_model: %s written (controller %s -> MATLAB Function PIL_ctrl, Ts = %s)\n', fullfile(outDir, [name '.mdl']), ctrl, tsVar);
end

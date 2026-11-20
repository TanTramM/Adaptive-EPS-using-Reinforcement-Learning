function mdlName = build_closed_loop_driver(ctrlName, overwrite)
%BUILD_CLOSED_LOOP_DRIVER Closed loop Model_<ctrl>_DriverC.slx: the loop of build_closed_loop.m with the hand-force driver (plan C, D3).
%
%   mdlName = build_closed_loop_driver('Map')     % also 'MapPID' (any controller that already has Model_<ctrl>.mdl)
%
%   The steering angle is no longer the prescribed table sc_theta1: the block Driver (Driver.slx, equation D1) takes the hand force T_h(t)
%   (From Workspace sc_Th, [t value] in base) and the TRUE torsion bar torque T_s of the Plant, and gives theta1 to the Plant and the Sensors.
%   Everything else (Plant, Sensors, controller, AssistLimit, Actuator, Reference_true) is the copy of Model_<ctrl>.mdl: that file and
%   build_closed_loop.m are NOT modified. The copy differs from the original in:
%     - From Workspace theta1 is replaced by Driver (+ From Workspace sc_Th); T_s of the loop returns to the Driver;
%     - two extra outputs of the inner subsystem, gamma and theta2_dot (true Plant outputs), and the logs log_theta1, log_gamma, log_theta2_dot;
%     - StopFcn is empty (the copy never writes manual_run files into Result/Controllers/<ctrl>/).
%   Run order: load_<ctrl> (it loads the PRSM variables), load_driver, then this function.
%   overwrite = false (default) never replaces an existing file (a new name Model_<ctrl>_DriverC_1 ... is used instead).

if nargin < 2, overwrite = false; end
scriptDir = fileparts(mfilename('fullpath'));
driverDir = fileparts(scriptDir);
modelDir  = fileparts(fileparts(fileparts(driverDir)));
addpath(fullfile(modelDir, 'shared')); setup_paths;

srcMdl = fullfile(modelDir, 'original', 'Controllers', ctrlName, ['Model_' ctrlName '.mdl']);
assert(exist(srcMdl, 'file') ~= 0, 'Model_%s.mdl not found (run build_closed_loop(''%s'') first)', ctrlName, ctrlName);
mdlName = ['Model_' ctrlName '_DriverC'];
k = 0;
while ~overwrite && exist(fullfile(driverDir, [mdlName '.slx']), 'file')
    k = k + 1; mdlName = sprintf('Model_%s_DriverC_%d', ctrlName, k);
end
srcName = ['Model_' ctrlName];
if bdIsLoaded(srcName), close_system(srcName, 0); end
if bdIsLoaded(mdlName), close_system(mdlName, 0); end
load_system(srcMdl);
drvFile = fullfile(driverDir, 'Driver.slx');
if bdIsLoaded('Driver'), close_system('Driver', 0); end
load_system(drvFile);
save_system(srcName, fullfile(driverDir, [mdlName '.slx']));        % "save as": from here on the loaded model is the copy, the original file is untouched
assert(bdIsLoaded(mdlName), 'copy %s is not loaded', mdlName);
sub = [mdlName '/' srcName];

% ---- extra outputs of the inner subsystem: true gamma and theta2_dot ----
extra = {'gamma', 'theta2_dot'};
nOut = numel(find_system(sub, 'SearchDepth', 1, 'BlockType', 'Outport'));
for i = 1:numel(extra)
    ob = [sub '/' extra{i}];
    add_block('simulink/Sinks/Out1', ob, 'Port', num2str(nOut + i), 'Position', [1500 700 + 60*i 1530 714 + 60*i]);
    fb = add_block('simulink/Signal Routing/From', [sub '/From'], 'MakeNameUnique', 'on', 'GotoTag', [extra{i} '_true'], 'Position', [1400 700 + 60*i 1460 714 + 60*i]);
    add_line(sub, [get_param(fb, 'Name') '/1'], [extra{i} '/1'], 'autorouting', 'on');
end

% ---- replace From Workspace theta1 by the Driver ----
fwOld = [mdlName '/From Workspace theta1'];
assert(strcmp(get_param(fwOld, 'VariableName'), 'sc_theta1'), 'unexpected source of theta1');
lhOld = get_param(fwOld, 'LineHandles'); if lhOld.Outport(1) > 0, delete_line(lhOld.Outport(1)); end
delete_block(fwOld);
add_block('simulink/Sources/From Workspace', [mdlName '/From Workspace T_h'], 'VariableName', 'sc_Th', 'Interpolate', 'on', ...
    'OutputAfterFinalValue', 'Holding final value', 'Position', [40 40 130 70]);
add_block('Driver/Driver', [mdlName '/Driver'], 'Position', [170 30 260 90]);
ph = get_param(sub, 'PortHandles');
inNames = get_param(find_system(sub, 'SearchDepth', 1, 'BlockType', 'Inport'), 'Name');
inPorts = get_param(find_system(sub, 'SearchDepth', 1, 'BlockType', 'Inport'), 'Port');
outNames = get_param(find_system(sub, 'SearchDepth', 1, 'BlockType', 'Outport'), 'Name');
outPorts = get_param(find_system(sub, 'SearchDepth', 1, 'BlockType', 'Outport'), 'Port');
iTheta = str2double(inPorts{strcmp(inNames, 'theta1')});
iTs = str2double(outPorts{strcmp(outNames, 'T_s')});
add_line(mdlName, 'From Workspace T_h/1', 'Driver/1', 'autorouting', 'on');
add_line(mdlName, 'Driver/1', [srcName '/' num2str(iTheta)], 'autorouting', 'on');
add_line(mdlName, [srcName '/' num2str(iTs)], 'Driver/2', 'autorouting', 'on');

% ---- logs: the Driver angle (the theta1 the Plant sees) and the two extra true outputs ----
logs = {'theta1', 'Driver/1'; 'gamma', ''; 'theta2_dot', ''};
for i = 1:3
    blk = [mdlName '/To Workspace ' logs{i, 1} '_C'];
    add_block('simulink/Sinks/To Workspace', blk, 'VariableName', ['log_' logs{i, 1}], 'SaveFormat', 'Timeseries', 'Position', [700 700 + 50*i 790 720 + 50*i]);
    if i == 1
        add_line(mdlName, 'Driver/1', [get_param(blk, 'Name') '/1'], 'autorouting', 'on');
    else
        iOut = str2double(outPorts{strcmp(outNames, logs{i, 1})});
        add_line(mdlName, [srcName '/' num2str(iOut)], [get_param(blk, 'Name') '/1'], 'autorouting', 'on');
    end
end
set_param(mdlName, 'StopFcn', '');
save_system(mdlName, fullfile(driverDir, [mdlName '.slx']));
close_system(mdlName, 0);
if bdIsLoaded('Driver'), close_system('Driver', 0); end
fprintf('Created: %s\n', fullfile(driverDir, [mdlName '.slx']));
end

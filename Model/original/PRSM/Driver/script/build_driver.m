function name = build_driver(overwrite)
%BUILD_DRIVER Build Driver.slx: the steering wheel + hand of the driver (plan C, Documents/Shared/KeHoach_NguoiLai.txt, section 1).
%
%   J_h*theta1_ddot = T_h - C_h*theta1_dot - K_h*theta1 - T_s          (D1)
%
%   Root subsystem 'Driver'. In : T_h (hand force given by the scenario), T_s (torsion bar torque of the Plant). Out: theta1 (steering wheel angle).
%   Parameters are read from the base variables Driver_J, Driver_C, Driver_K (load_driver.m). theta1 is the output of an integrator and T_s is
%   computed by the Plant from theta1 and the state theta2, so the loop Driver -> Plant -> Driver has no algebraic loop.
%   overwrite = false (default): never overwrite an existing Driver.slx (a new file Driver_1.slx, Driver_2.slx ... is written instead).
%   Usage: run load_driver.m first, then >> build_driver

if nargin < 1, overwrite = false; end
scriptDir = fileparts(mfilename('fullpath'));
driverDir = fileparts(scriptDir);                           % Model/original/PRSM/Driver
name = 'Driver';
k = 0;
while ~overwrite && exist(fullfile(driverDir, [name '.slx']), 'file')
    k = k + 1; name = sprintf('Driver_%d', k);
end
if bdIsLoaded(name), close_system(name, 0); end
new_system(name);
open_system(name);
sub = [name '/Driver'];
createSubsystem(sub);
moveBlock(sub, 200, 100);

addInport(sub, 'T_h', 1, 40, 60);
addInport(sub, 'T_s', 2, 40, 260);
addOutport(sub, 'theta1', 1, 1000, 120);

% acceleration: theta1_ddot = (T_h - C_h*theta1_dot - K_h*theta1 - T_s) / J_h
addSum(sub, 'Sum_acc', '+---', 300, 100);
addProduct(sub, 'Div_acc', '*/', 450, 100);
addConstant(sub, 'Driver_J', 450, 170);
addIntegrator(sub, 'Int_theta1_dot', 600, 100);
addIntegrator(sub, 'Int_theta1', 750, 100);
add_line(sub, 'T_h/1', 'Sum_acc/1', 'autorouting', 'on');
add_line(sub, 'T_s/1', 'Sum_acc/4', 'autorouting', 'on');
add_line(sub, 'Sum_acc/1', 'Div_acc/1', 'autorouting', 'on');
add_line(sub, 'Constant/1', 'Div_acc/2', 'autorouting', 'on');
add_line(sub, 'Div_acc/1', 'Int_theta1_dot/1', 'autorouting', 'on');
g = addGoto(sub, 'theta1_dot', 700, 40);
add_line(sub, 'Int_theta1_dot/1', [g '/1'], 'autorouting', 'on');
add_line(sub, 'Int_theta1_dot/1', 'Int_theta1/1', 'autorouting', 'on');
g = addGoto(sub, 'theta1', 850, 40);
add_line(sub, 'Int_theta1/1', [g '/1'], 'autorouting', 'on');
add_line(sub, 'Int_theta1/1', 'theta1/1', 'autorouting', 'on');

% damping and stiffness torques fed back into Sum_acc
addProduct(sub, 'Prod_Cw', '**', 300, 330);
addConstant(sub, 'Driver_C', 300, 400);
add_line(sub, [addFrom(sub, 'theta1_dot', 200, 330) '/1'], 'Prod_Cw/1', 'autorouting', 'on');
add_line(sub, 'Constant1/1', 'Prod_Cw/2', 'autorouting', 'on');
add_line(sub, 'Prod_Cw/1', 'Sum_acc/2', 'autorouting', 'on');
addProduct(sub, 'Prod_Kth', '**', 500, 330);
addConstant(sub, 'Driver_K', 500, 400);
add_line(sub, [addFrom(sub, 'theta1', 400, 330) '/1'], 'Prod_Kth/1', 'autorouting', 'on');
add_line(sub, 'Constant2/1', 'Prod_Kth/2', 'autorouting', 'on');
add_line(sub, 'Prod_Kth/1', 'Sum_acc/3', 'autorouting', 'on');

set_param(name, 'StopTime', '10');
save_system(name, fullfile(driverDir, [name '.slx']));
close_system(name, 0);
fprintf('Created: %s\n', fullfile(driverDir, [name '.slx']));
end

%% ===================== Shared utility functions ========================
function moveBlock(blk, x, y)
    pos = get_param(blk, 'Position');
    set_param(blk, 'Position', [x, y, x + pos(3) - pos(1), y + pos(4) - pos(2)]);
end

function createSubsystem(path)
    add_block('simulink/Ports & Subsystems/Subsystem', path);
    delete_line(path, 'In1/1', 'Out1/1');
    delete_block([path '/In1']);
    delete_block([path '/Out1']);
end

function addInport(sys, name, port, x, y)
    full = [sys '/' name];
    add_block('simulink/Sources/In1', full);
    set_param(full, 'Port', num2str(port));
    moveBlock(full, x, y);
end

function addOutport(sys, name, port, x, y)
    full = [sys '/' name];
    add_block('simulink/Sinks/Out1', full);
    set_param(full, 'Port', num2str(port));
    moveBlock(full, x, y);
end

function addConstant(sys, valueStr, x, y)
% Constant block, DEFAULT name; Value points straight at a base workspace variable
    h = add_block('simulink/Sources/Constant', [sys '/Constant'], 'MakeNameUnique', 'on');
    set_param(h, 'Value', valueStr);
    moveBlock(h, x, y);
end

function nm = addGoto(sys, tag, x, y)
    h = add_block('simulink/Signal Routing/Goto', [sys '/Goto'], 'MakeNameUnique', 'on');
    set_param(h, 'GotoTag', tag, 'TagVisibility', 'local');
    moveBlock(h, x, y);
    nm = get_param(h, 'Name');
end

function nm = addFrom(sys, tag, x, y)
    h = add_block('simulink/Signal Routing/From', [sys '/From'], 'MakeNameUnique', 'on');
    set_param(h, 'GotoTag', tag);
    moveBlock(h, x, y);
    nm = get_param(h, 'Name');
end

function addProduct(sys, name, inputsStr, x, y)
    full = [sys '/' name];
    add_block('simulink/Math Operations/Product', full);
    set_param(full, 'Inputs', inputsStr);
    moveBlock(full, x, y);
end

function addSum(sys, name, inputsStr, x, y)
    full = [sys '/' name];
    add_block('simulink/Math Operations/Add', full);
    set_param(full, 'Inputs', inputsStr);
    moveBlock(full, x, y);
end

function addIntegrator(sys, name, x, y)
    full = [sys '/' name];
    add_block('simulink/Continuous/Integrator', full);
    set_param(full, 'InitialCondition', '0');
    moveBlock(full, x, y);
end

function pil_add_ecu_delay(ctrl)
%PIL_ADD_ECU_DELAY  Make the LOADED model Model_<ctrl> behave as the real-time loop of the ECU mode, in MIL. In memory only.
%   - the controller samples T_s delayed by D_T(k) steps and v, a_y delayed by D_E(k) steps (base variables pil_DT, pil_DE,
%     each [t D] on the 1 ms grid; pil_v0 = initial value of the delayed speed);
%   - the assist limit is computed from the delayed speed and applied right after the controller, and the anti-windup gets that
%     limited command (as the chip does in one step);
%   - the Actuator keeps only the motor: its T_a_max input is set to 1e6.
%   With D_T = D_E = 0 the model equals the original one.
mdl = ['Model_' ctrl];
load_system(mdl);
sub = [mdl '/Model_' ctrl];
cb = [sub '/' ctrl];
act = [sub '/Actuator'];

add_block('simulink/Sources/From Workspace', [sub '/Seq_DT'], 'VariableName', 'pil_DT', 'SampleTime', '1e-3', ...
    'Interpolate', 'off', 'OutputAfterFinalValue', 'Holding final value');
add_block('simulink/Sources/From Workspace', [sub '/Seq_DE'], 'VariableName', 'pil_DE', 'SampleTime', '1e-3', ...
    'Interpolate', 'off', 'OutputAfterFinalValue', 'Holding final value');

% delayed inputs of the controller
insertDelay(sub, cb, ctrl, 'T_s', 'Delay_Ts', 'Seq_DT', '0');
insertDelay(sub, cb, ctrl, 'v', 'Delay_v', 'Seq_DE', 'pil_v0');
if hasPort(cb, 'a_y'), insertDelay(sub, cb, ctrl, 'a_y', 'Delay_ay', 'Seq_DE', '0'); end

% assist limit from the delayed speed
disconnect(sub, 'AssistLimit', 1);
add_line(sub, 'Delay_v/1', 'AssistLimit/1', 'autorouting', 'on');

% clamp right after the controller
ph = get_param(cb, 'PortHandles');
ln = get_param(ph.Outport(1), 'Line');
dst = get_param(ln, 'DstBlockHandle');
names = arrayfun(@(h) get_param(h, 'Name'), dst, 'UniformOutput', false);
dport = get_param(ln, 'DstPortHandle');
dnum = arrayfun(@(h) get_param(h, 'PortNumber'), dport);
delete_line(ln);
add_block('simulink/Discontinuities/Saturation Dynamic', [sub '/Sat_ecu']);
add_block('simulink/Math Operations/Unary Minus', [sub '/Neg_ecu']);
pl = get_param([sub '/AssistLimit'], 'PortHandles');
add_line(sub, pl.Outport(1), portH([sub '/Sat_ecu'], 'Inport', 1), 'autorouting', 'on');
add_line(sub, [ctrl '/1'], 'Sat_ecu/2', 'autorouting', 'on');
add_line(sub, pl.Outport(1), portH([sub '/Neg_ecu'], 'Inport', 1), 'autorouting', 'on');
add_line(sub, 'Neg_ecu/1', 'Sat_ecu/3', 'autorouting', 'on');
for i = 1:numel(names), add_line(sub, 'Sat_ecu/1', sprintf('%s/%d', names{i}, dnum(i)), 'autorouting', 'on'); end

% anti-windup input = the limited command of the controller itself
if hasPort(cb, 'T_a_lim')
    p = portNumber(cb, 'T_a_lim');
    disconnect(sub, ctrl, p);
    add_line(sub, 'Sat_ecu/1', sprintf('%s/%d', ctrl, p), 'autorouting', 'on');
end

% the actuator on the PC is only the motor
p = portNumber(act, 'T_a_max');
disconnect(sub, 'Actuator', p);
add_block('simulink/Sources/Constant', [sub '/NoLimit'], 'Value', '1e6');
add_line(sub, 'NoLimit/1', sprintf('Actuator/%d', p), 'autorouting', 'on');
end

function insertDelay(sub, cb, ctrl, port, name, seq, ic)
p = portNumber(cb, port);
ph = get_param(cb, 'PortHandles');
ln = get_param(ph.Inport(p), 'Line');
src = get_param(ln, 'SrcPortHandle');
delete_line(ln);
add_block('simulink/Discrete/Delay', [sub '/' name], 'DelayLengthSource', 'Input port', 'DelayLengthUpperLimit', '300', ...
    'InitialCondition', ic, 'SampleTime', '1e-3', 'PreventDirectFeedthrough', 'off');
add_line(sub, src, portH([sub '/' name], 'Inport', 1), 'autorouting', 'on');
add_line(sub, [seq '/1'], [name '/2'], 'autorouting', 'on');
add_line(sub, [name '/1'], sprintf('%s/%d', ctrl, p), 'autorouting', 'on');
end

function disconnect(sub, blk, p)
ph = get_param([sub '/' blk], 'PortHandles');
ln = get_param(ph.Inport(p), 'Line');
assert(ln > 0, '%s inport %d is not connected', blk, p);
delete_line(sub, get_param(ln, 'SrcPortHandle'), ph.Inport(p));
end

function h = portH(blk, kind, n)
ph = get_param(blk, 'PortHandles');
h = ph.(kind)(n);
end

function tf = hasPort(blk, name)
tf = ~isempty(find_system(blk, 'SearchDepth', 1, 'BlockType', 'Inport', 'Name', name));
end

function p = portNumber(blk, name)
b = find_system(blk, 'SearchDepth', 1, 'BlockType', 'Inport', 'Name', name);
assert(numel(b) == 1, 'inport %s of %s not found', name, blk);
p = str2double(get_param(b{1}, 'Port'));
end

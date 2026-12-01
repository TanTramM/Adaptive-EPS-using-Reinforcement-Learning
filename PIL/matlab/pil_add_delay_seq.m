function pil_add_delay_seq(ctrl, satMode)
%PIL_ADD_DELAY_SEQ  Make the LOADED model Model_<ctrl> apply the command with the delay measured step by step in a real-time run:
%   applied(k) = command(k - D(k)), D(k) in whole controller periods, from the base variable pil_delay_seq = [t D].
%   In memory only: the model is never saved.
% satMode 1 (as the firmware does): the controller gets T_a_lim = command(k) + [T_a_lim - applied](k), the saturation deficit of
%   the applied command added to its own command. satMode 0: T_a_lim stays the limited applied command.
mdl = ['Model_' ctrl];
load_system(mdl);
sub = [mdl '/Model_' ctrl];
act = [sub '/Actuator'];
pIn = get_param([act '/T_a_cmd'], 'Port');
add_block('simulink/Sources/From Workspace', [sub '/Seq_D'], 'VariableName', 'pil_delay_seq', 'SampleTime', '1e-3', ...
    'Interpolate', 'off', 'OutputAfterFinalValue', 'Holding final value');
add_block('simulink/Discrete/Delay', [sub '/Delay_seq'], 'DelayLengthSource', 'Input port', 'DelayLengthUpperLimit', '200', ...
    'InitialCondition', '0', 'SampleTime', '1e-3');
delete_line(sub, 'Delay_ctrl/1', ['Actuator/' pIn]);
add_line(sub, 'Delay_ctrl/1', 'Delay_seq/1', 'autorouting', 'on');
add_line(sub, 'Seq_D/1', 'Delay_seq/2', 'autorouting', 'on');
add_line(sub, 'Delay_seq/1', ['Actuator/' pIn], 'autorouting', 'on');
if satMode == 1
    pLim = get_param([act '/T_a_lim'], 'Port');
    ph = get_param(act, 'PortHandles');
    ln = get_param(ph.Outport(str2double(pLim)), 'Line');
    dst = get_param(ln, 'DstBlockHandle');
    gotoName = get_param(dst(1), 'Name');
    assert(strcmp(get_param(dst(1), 'GotoTag'), 'T_a_lim'), 'Goto of T_a_lim not found');
    delete_line(ln);
    add_block('simulink/Signal Routing/From', [sub '/From_cmd_seq'], 'GotoTag', 'T_a_cmd');
    add_block('simulink/Math Operations/Add', [sub '/Sum_lim_seq'], 'Inputs', '+-+');
    add_line(sub, ['Actuator/' pLim], 'Sum_lim_seq/1', 'autorouting', 'on');
    add_line(sub, 'Delay_seq/1', 'Sum_lim_seq/2', 'autorouting', 'on');
    add_line(sub, 'From_cmd_seq/1', 'Sum_lim_seq/3', 'autorouting', 'on');
    add_line(sub, 'Sum_lim_seq/1', [gotoName '/1'], 'autorouting', 'on');
end
end

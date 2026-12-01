function pil_add_act_delay(ctrl)
%PIL_ADD_ACT_DELAY  Put a pure delay 'pil_delay_act' [s] on the applied torque T_a (after the Actuator, before Gain_act) of the
%   LOADED model Model_<ctrl>. In memory only: the model is never saved.
% With this placement T_a_lim (anti-windup input) stays the clipped value of the CURRENT command, as in an ECU that limits the
% command in its own software; with the existing variable ctrl_delay (before the Actuator) T_a_lim is delayed as well.
mdl = ['Model_' ctrl];
load_system(mdl);
sub = [mdl '/Model_' ctrl];
act = [sub '/Actuator'];
port = get_param([act '/T_a'], 'Port');
delete_line(sub, ['Actuator/' port], 'Gain_act/1');
blk = [sub '/Delay_act'];
add_block('simulink/Continuous/Transport Delay', blk);
set_param(blk, 'DelayTime', 'pil_delay_act', 'InitialOutput', '0', 'BufferSize', '16384');
add_line(sub, ['Actuator/' port], 'Delay_act/1', 'autorouting', 'on');
add_line(sub, 'Delay_act/1', 'Gain_act/1', 'autorouting', 'on');
end

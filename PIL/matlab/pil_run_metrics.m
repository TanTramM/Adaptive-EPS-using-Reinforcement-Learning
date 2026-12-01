function [M, L] = pil_run_metrics(mdl, S, vars)
%PIL_RUN_METRICS  One closed-loop run of case S on the loaded (or loadable) model mdl; metrics computed as in run_cases.m.
%
%   [M, L] = pil_run_metrics('Model_PID', S, vars)    S = one element of make_cases('SSW'), vars = struct of per-run variables
%
% M: E_RMS_Nm (RMS of the true e_T, t >= 2 s), S_Nm (RMS of T_a high-passed at 5 Hz), MaxAbs_eT_Nm, MaxAbs_Ts_Nm, MaxAbs_Ta_Nm, Wall_s.
% L: signals on the time grid of the case (1 ms): t, T_s, T_d_ref, e_T, T_a, a_y (T_a held between controller samples).
% Needs sc_* to be free in the base workspace; they are assigned here.

assignin('base', 'sc_theta1', [S.t S.theta1]);
assignin('base', 'sc_v',      [S.t S.v]);
assignin('base', 'sc_mu',     [S.t S.mu]);
if ~bdIsLoaded(mdl), load_system(mdl); end
in = Simulink.SimulationInput(mdl);
in = in.setModelParameter('StopTime', sprintf('%.15g', S.t(end)));
fn = fieldnames(vars);
for k = 1:numel(fn), in = in.setVariable(fn{k}, vars.(fn{k})); end
tw = tic;
so = sim(in);
wall = toc(tw);
L.t = S.t;
names = {'T_s', 'T_d_ref', 'e_T', 'T_a', 'a_y'};
for i = 1:numel(names)
    ts = so.get(['log_' names{i}]);
    [tu, iu] = unique(ts.Time, 'last');
    method = 'linear';
    if strcmp(names{i}, 'T_a'), method = 'previous'; end
    L.(names{i}) = interp1(tu, squeeze(ts.Data(iu)), S.t, method, 'extrap');
end
M = pil_score(L);
M.Wall_s = wall;
Simulink.sdi.clear;
end

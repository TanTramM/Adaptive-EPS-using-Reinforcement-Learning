function M = pil_score(L)
%PIL_SCORE  Metrics of one run from signals on the 1 ms grid (same definitions as run_cases.m): first 2 s not scored.
%   L needs t, T_s, e_T, T_a.
w = L.t >= 2;
dt = L.t(2) - L.t(1); a = dt / (1 / (2 * pi * 5) + dt);
hp = L.T_a - filter(a, [1 -(1 - a)], L.T_a);
M.E_RMS_Nm = sqrt(mean(L.e_T(w).^2));
M.S_Nm = sqrt(mean(hp(w).^2));
M.MaxAbs_eT_Nm = max(abs(L.e_T(w)));
M.MaxAbs_Ts_Nm = max(abs(L.T_s(w)));
M.MaxAbs_Ta_Nm = max(abs(L.T_a(w)));
end

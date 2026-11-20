%RUN_DEVIATION Part 1 of the verification, descriptive report of the deviation between the model and the Golf measurements (no thresholds).
%   Uses the LOCKED identified parameters (RealData_ident_golf.mat) on the TEST files, same preprocessing, warm-up and bands as run_evaluate.m.
%   Per band of |v*r| (below 0.1 g, 0.1-0.2 g, 0.2-0.3 g, above 0.3 g): seconds, RMS of the measured signal, RMS error and mean error (bias)
%   of a_y [m/s2, g] and of the yaw rate [rad/s, deg/s], the NRMSE, and the disagreement between the two measuring channels (a_y against v*r)
%   as the noise floor. Output: Result/Verification/RealData/RealData_deviation_golf.csv and a printed table.

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
I = load(fullfile(outDir, 'RealData_ident_golf.mat')); p = I.p; d0 = I.delta0;
testFiles = {'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
seg = []; for f = 1:numel(testFiles), seg = [seg, load_jkk(testFiles{f})]; end %#ok<AGROW>
E = [0 1 2 3 Inf]; nm = {'<0.1 g'; '0.1-0.2 g'; '0.2-0.3 g'; '>0.3 g'};
S = zeros(4, 9);     % n, sum e_ay, sum e_ay^2, sum ay^2, sum e_r, sum e_r^2, sum r^2, sum (ay - v r)^2, sum (vr)^2
for i = 1:numel(seg)
    s = seg(i); [g, a] = sim_cum23(s.delta - d0, s.v, 0.05, p);
    j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), E);
    for k = 1:4
        q = j(b == k); ea = a(q) - s.ay(q); er = g(q) - s.r(q);
        S(k, :) = S(k, :) + [numel(q), sum(ea), sum(ea.^2), sum(s.ay(q).^2), sum(er), sum(er.^2), sum(s.r(q).^2), sum((s.ay(q) - s.vr(q)).^2), sum(s.vr(q).^2)];
    end
end
n = S(:, 1);
T = table(nm, n * 0.05, sqrt(S(:,4) ./ n), sqrt(S(:,3) ./ n), sqrt(S(:,3) ./ n) / 9.81, S(:,2) ./ n, 100 * sqrt(S(:,3) ./ S(:,4)), ...
    sqrt(S(:,7) ./ n), sqrt(S(:,6) ./ n) * 180 / pi, S(:,5) ./ n * 180 / pi, 100 * sqrt(S(:,6) ./ S(:,7)), sqrt(S(:,8) ./ n), 100 * sqrt(S(:,8) ./ S(:,4)), ...
    'VariableNames', {'band', 'seconds', 'ay_meas_rms_ms2', 'ay_err_rms_ms2', 'ay_err_rms_g', 'ay_bias_ms2', 'ay_nrmse_pct', ...
    'yaw_meas_rms_rads', 'yaw_err_rms_degs', 'yaw_bias_degs', 'yaw_nrmse_pct', 'sensors_ay_vs_vr_rms_ms2', 'sensors_nrmse_pct'});
disp(T); writetable(T, fullfile(outDir, 'RealData_deviation_golf.csv'));

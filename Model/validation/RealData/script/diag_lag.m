%DIAG_LAG Diagnostic (not a threshold): does a time shift between the model and the sensors explain the error in the 0.1-0.2 g band?
%   The model output is shifted by -0.30 ... +0.30 s (steps of 0.05 s) and the NRMSE of a_y and yaw rate is recomputed on the test files. The first
%   and last 8 samples of every segment are skipped (circular shift). Also prints the absolute RMS error of a_y in the band.
%   Output: Result/Verification/RealData/RealData_lag_golf.csv

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
I = load(fullfile(outDir, 'RealData_ident_golf.mat')); p = I.p; d0 = I.delta0;
testFiles = {'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
seg = []; for f = 1:numel(testFiles), seg = [seg, load_jkk(testFiles{f})]; end %#ok<AGROW>
lags = -6:6; res = zeros(numel(lags), 4);
for li = 1:numel(lags)
    sa = 0; ms = 0; sy = 0; my = 0; n = 0;
    for i = 1:numel(seg)
        s = seg(i); [g, a] = sim_cum23(s.delta - d0, s.v, 0.05, p);
        a2 = circshift(a, lags(li)); g2 = circshift(g, lags(li));
        j = (s.warm + 8:numel(s.v) - 8)'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), [0 1 2 3 Inf]); q = j(b == 2);
        sa = sa + sum((a2(q) - s.ay(q)).^2); ms = ms + sum(s.ay(q).^2); sy = sy + sum((g2(q) - s.r(q)).^2); my = my + sum(s.r(q).^2); n = n + numel(q);
    end
    res(li, :) = [lags(li) * 0.05, 100 * sqrt(sa / ms), 100 * sqrt(sy / my), sqrt(sa / n)];
end
T = array2table(res, 'VariableNames', {'lag_s', 'NRMSE_ay_pct', 'NRMSE_yaw_pct', 'rms_err_ay_ms2'});
disp(T); writetable(T, fullfile(outDir, 'RealData_lag_golf.csv'));
fprintf('absolute RMS a_y error at zero lag: %.3f m/s2 = %.3f g\n', res(lags == 0, 4), res(lags == 0, 4) / 9.81);

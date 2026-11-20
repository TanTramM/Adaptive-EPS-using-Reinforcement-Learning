%DIAG_FLOOR Diagnostic (NOT part of the thresholds): how large is the disagreement between the two measuring channels themselves?
%   Per band of |v*r| on the test files: NRMSE of the measured a_y against v*r (two sensors of the same physical quantity, no model involved),
%   and the bias of the model: least-squares slope of the measured a_y on the model a_y. Helps to read the NRMSE of run_evaluate.m.
%   Output: Result/Verification/RealData/RealData_floor_golf.csv

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
I = load(fullfile(outDir, 'RealData_ident_golf.mat')); p = I.p; delta0 = I.delta0;
testFiles = {'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
edges = [0 1 2 3 Inf]; bandName = {'<0.1 g'; '0.1-0.2 g'; '0.2-0.3 g'; '>0.3 g'};
S = zeros(4, 6);       % n, sse(ay vs v r), ssm(ay), sum(model*meas), sum(model^2), sum(meas - model)
for f = 1:numel(testFiles)
    seg = load_jkk(testFiles{f});
    for i = 1:numel(seg)
        s = seg(i); [~, a] = sim_cum23(s.delta - delta0, s.v, 0.05, p);
        j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), edges);
        for k = 1:4
            q = j(b == k);
            S(k, :) = S(k, :) + [numel(q), sum((s.ay(q) - s.vr(q)).^2), sum(s.ay(q).^2), sum(a(q) .* s.ay(q)), sum(a(q).^2), sum(s.ay(q) - a(q))];
        end
    end
end
T = table(bandName, S(:,1) * 0.05, 100 * sqrt(S(:,2) ./ S(:,3)), S(:,4) ./ S(:,5), S(:,6) ./ S(:,1), ...
    'VariableNames', {'band', 'seconds', 'NRMSE_ay_vs_vr_pct', 'slope_meas_on_model', 'mean_meas_minus_model_ms2'});
disp(T); writetable(T, fullfile(outDir, 'RealData_floor_golf.csv'));

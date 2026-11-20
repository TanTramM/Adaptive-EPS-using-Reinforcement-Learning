%RUN_SENSITIVITY Step 7 of P1 (protocol 4.3): re-identify C_alpha and delta0 for assumed-parameter variants, then evaluate on the test files.
%   Variants: m -10 %, +10 %; l_f/L 0.40, 0.50; Iz factor 0.8, 1.2. For each: identified C_alpha_f, C_alpha_r, K_us and the NRMSE of a_y and
%   yaw rate on the test files in the 0.1-0.2 g band (same banding and warm-up as run_evaluate). Output: RealData_sens_golf.csv.
%   About 2 minutes per variant (identification).

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
trainFiles = {'Dr001_2022-03-08_62A_M7A.mat', 'Dr002_2022-03-08_M6A.mat', 'Dr003_2022-05-09_M6A.mat'};
testFiles = {'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
train = []; test = [];
for i = 1:numel(trainFiles), train = [train, load_jkk(trainFiles{i})]; end %#ok<AGROW>
for i = 1:numel(testFiles), test = [test, load_jkk(testFiles{i})]; end %#ok<AGROW>
V = {'baseline', {}; 'm_minus10', {'m', 1380 * 0.9}; 'm_plus10', {'m', 1380 * 1.1}; 'lfL_040', {'lfL', 0.40}; 'lfL_050', {'lfL', 0.50}; 'Iz_x0p8', {'Iz_factor', 0.8}; 'Iz_x1p2', {'Iz_factor', 1.2}};
edges = [0 1 2 3 Inf]; rows = cell(size(V, 1), 1);
for v = 1:size(V, 1)
    p0 = golf_params(V{v, 2}{:});
    evalc('[p, d0] = identify_cum23(train, p0);');
    sa = 0; ma = 0; sr = 0; mr = 0; na = 0;
    for i = 1:numel(test)
        s = test(i); [g, a] = sim_cum23(s.delta - d0, s.v, 0.05, p);
        j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), edges); q = j(b == 2);
        sa = sa + sum((a(q) - s.ay(q)).^2); ma = ma + sum(s.ay(q).^2); sr = sr + sum((g(q) - s.r(q)).^2); mr = mr + sum(s.r(q).^2); na = na + numel(q);
    end
    Kus = (p.m / p.L) * (p.lr / p.Caf - p.lf / p.Car) * p.g * 180 / pi;
    rows{v} = {V{v, 1}, p.m, p.lf / p.L, p.Iz, p.Caf, p.Car, d0 * 180 / pi, Kus, 100 * sqrt(sa / ma), 100 * sqrt(sr / mr)};
    fprintf('%-10s C_af %.0f C_ar %.0f K_us %.2f | NRMSE ay %.1f %%  yaw %.1f %% (0.1-0.2 g)\n', rows{v}{1}, p.Caf, p.Car, Kus, rows{v}{9}, rows{v}{10});
end
T = cell2table(vertcat(rows{:}), 'VariableNames', {'variant', 'm', 'lf_over_L', 'Iz', 'C_alpha_f', 'C_alpha_r', 'delta0_deg', 'Kus_deg_per_g', 'NRMSE_ay_0p1_0p2g_pct', 'NRMSE_yaw_0p1_0p2g_pct'});
writetable(T, fullfile(outDir, 'RealData_sens_golf.csv'));

%DIAG_THESIS_PLANT Diagnostic (not a threshold): how far is the thesis plant (params.json: m 1573, C_alpha 160 000 N/rad per axle) from the Golf data?
%   Same test files, same warm-up and same bands as run_evaluate.m; the model is sim_cum23 with (a) the identified Golf parameters and
%   (b) the thesis parameters (Cluster 2 and 3 only; the steering column is not part of this check). The road-wheel angle offset of the Golf is removed in both.
%   Output: Result/Verification/RealData/RealData_thesisplant_golf.csv and a printed table.

scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
I = load(fullfile(outDir, 'RealData_ident_golf.mat')); pg = I.p; d0 = I.delta0;
raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
pt = struct('m', raw.cum2.m.value, 'lf', raw.cum2.l_f.value, 'lr', raw.cum2.l_r.value, 'Iz', raw.cum3.Iz.value, 'g', 9.81, ...
    'Caf', raw.cum2.C_alpha_f.value, 'Car', raw.cum2.C_r.value, 'C', raw.cum2.C.value, 'E', raw.cum2.E.value, 'mu', 1);
pt.L = pt.lf + pt.lr;
Kus = @(p) (p.m / (p.lf + p.lr)) * (p.lr / p.Caf - p.lf / p.Car) * 9.81 * 180 / pi;
fprintf('K_us: thesis plant %.2f deg/g, Golf %.2f deg/g; C_alpha_f/m: thesis %.1f, Golf %.1f\n', Kus(pt), Kus(pg), pt.Caf / pt.m, pg.Caf / pg.m);

testFiles = {'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
seg = []; for f = 1:numel(testFiles), seg = [seg, load_jkk(testFiles{f})]; end %#ok<AGROW>
E = [0 1 2 3 Inf]; nm = {'<0.1 g'; '0.1-0.2 g'; '0.2-0.3 g'; '>0.3 g'}; S = zeros(4, 7);
for i = 1:numel(seg)
    s = seg(i);
    [gG, aG] = sim_cum23(s.delta - d0, s.v, 0.05, pg); [gT, aT] = sim_cum23(s.delta - d0, s.v, 0.05, pt);
    j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), E);
    for k = 1:4
        q = j(b == k);
        S(k, :) = S(k, :) + [numel(q), sum((aG(q) - s.ay(q)).^2), sum((aT(q) - s.ay(q)).^2), sum(s.ay(q).^2), sum((gG(q) - s.r(q)).^2), sum((gT(q) - s.r(q)).^2), sum(s.r(q).^2)];
    end
end
T = table(nm, S(:,1) * 0.05, 100 * sqrt(S(:,2) ./ S(:,4)), 100 * sqrt(S(:,3) ./ S(:,4)), sqrt(S(:,2) ./ S(:,1)), sqrt(S(:,3) ./ S(:,1)), 100 * sqrt(S(:,5) ./ S(:,7)), 100 * sqrt(S(:,6) ./ S(:,7)), ...
    'VariableNames', {'band', 'seconds', 'NRMSE_ay_golf_pct', 'NRMSE_ay_thesis_pct', 'rms_err_ay_golf_ms2', 'rms_err_ay_thesis_ms2', 'NRMSE_yaw_golf_pct', 'NRMSE_yaw_thesis_pct'});
disp(T); writetable(T, fullfile(outDir, 'RealData_thesisplant_golf.csv'));

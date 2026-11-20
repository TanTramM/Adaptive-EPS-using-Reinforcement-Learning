%RUN_IDENTIFY Step 3-4 of P1: load the training files, identify C_alpha_f, C_alpha_r, delta0, lock the result.
%   Does NOT touch the test files. Result: Result/Verification/RealData/RealData_ident_golf.mat and RealData_params_golf.csv.
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); run_identify

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData'); if ~isfolder(outDir), mkdir(outDir); end

trainFiles = {'Dr001_2022-03-08_62A_M7A.mat', 'Dr002_2022-03-08_M6A.mat', 'Dr003_2022-05-09_M6A.mat'};   % fixed by the protocol (TheoDoi_KiemChung.md 4.1)
train = [];
for i = 1:numel(trainFiles)
    s = load_jkk(trainFiles{i});
    fprintf('%s: %d segments, %.0f s at v > 8 m/s\n', trainFiles{i}, numel(s), sum(arrayfun(@(q) numel(q.v), s)) / 20);
    train = [train, s]; %#ok<AGROW>
end
p0 = golf_params();
t0 = tic;
[p, delta0, info] = identify_cum23(train, p0);
fprintf('identification done in %.0f s: C_alpha_f = %.0f, C_alpha_r = %.0f N/rad, delta0 = %.4f deg, resnorm %.4g, %d iterations, exitflag %d\n', ...
    toc(t0), p.Caf, p.Car, delta0 * 180 / pi, info.resnorm, info.iterations, info.exitflag);
Kus = (p.m / p.L) * (p.lr / p.Caf - p.lf / p.Car) * p.g * 180 / pi;      % understeer gradient, deg per g
fprintf('understeer gradient K_us = %.2f deg/g\n', Kus);

save(fullfile(outDir, 'RealData_ident_golf.mat'), 'p', 'delta0', 'info', 'Kus', 'trainFiles');
T = table({'m'; 'L'; 'l_f'; 'l_r'; 'Iz'; 'n_st'; 'C_alpha_f'; 'C_alpha_r'; 'delta0_deg'; 'K_us_deg_per_g'; 'C'; 'E'; 'mu'}, ...
    [p.m; p.L; p.lf; p.lr; p.Iz; p.nst; p.Caf; p.Car; delta0 * 180 / pi; Kus; p.C; p.E; p.mu], ...
    {'assumed'; 'assumed'; 'assumed (0.45 L)'; 'assumed'; 'assumed (m lf lr)'; 'assumed (ISO conversion only)'; 'identified'; 'identified'; 'identified'; 'derived'; 'thesis (Pacejka)'; 'thesis (Pacejka)'; 'fixed'}, ...
    'VariableNames', {'name', 'value', 'status'});
writetable(T, fullfile(outDir, 'RealData_params_golf.csv'));

%DIAG_KIT_UNDERSTEER Follow-up of diag_kit_valid (diagnostic only). Claim to test: the larger error inside |delta| <= 10 deg comes from the
%   missing understeer of the A0 parameters (C_f = C_r with l_f > l_r gives K_us = -0.23 deg/g, slight oversteer), an error that grows with v^2,
%   and small-angle samples are the faster ones. Test: (1) gain measured/model by speed bin for A0 and kinematic; (2) B0 (C_f, C_r identified
%   on trainB by run_kit, K_us = 2.05 deg/g) scored on testB only, inside and outside.
scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
dt = 0.05; nsub = 10; lim = 10 * pi / 180;
run(fullfile(dataDir, 'parameter.m'));
p0 = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', 9.81, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
L = params.vehicle.l;
id = readtable(fullfile(outDir, 'KIT_ident_kit.csv')); b = strcmp(id.variant, 'B0');
pB = p0; pB.Caf = id.C_alpha_f(b); pB.Car = id.C_alpha_r(b); d0B = id.delta0_deg(b) * pi / 180;
kus = @(p) p.m / L * (p.lr / p.Caf - p.lf / p.Car) * 9.81 * 180 / pi;
fprintf('K_us: A0 %.2f deg/g, B0 %.2f deg/g\n', kus(p0), kus(pB));
trainNames = arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), [1 3 5 7 9], 'UniformOutput', false);
files = [arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), 1:9, 'UniformOutput', false), {'dynamic_driving_cobble_1.mat'}];
X = [];
for f = files
    s = load_kit_tr(f{1}, dataDir); mu = 1.1; if contains(f{1}, 'cobble'), mu = 0.7; end
    isTest = ~any(strcmp(f{1}, trainNames));
    for i = 1:numel(s)
        q = s(i); pa = p0; pa.mu = mu; pb = pB; pb.mu = mu;
        [~, aA] = sim_cum23(q.delta, q.v, dt, pa, nsub);
        [~, aB] = sim_cum23(q.delta - d0B, q.v, dt, pb, nsub);
        aK = q.v.^2 .* q.delta / L; j = (q.warm:numel(q.v))';
        X = [X; abs(q.delta(j)) <= lim, isTest * ones(numel(j), 1), q.v(j), q.ay(j), aA(j), aB(j), aK(j)]; %#ok<AGROW>
    end
end
in = X(:, 1) == 1; te = X(:, 2) == 1; v = X(:, 3); ay = X(:, 4); M = X(:, 5:7); names = {'A0', 'B0', 'kinematic'};
rmsf = @(x) sqrt(mean(x.^2)); gainf = @(m, y) (m' * y) / (m' * m);
fprintf('\n(1) gain measured/model by speed (all samples): 1 = no scale error\n');
vb = [4 8 10 12 Inf]; rows = {};
for k = 1:4
    sel = v >= vb(k) & v < vb(k+1);
    fprintf('  v %2g-%3g m/s [%3.0f s]:', vb(k), vb(k+1), nnz(sel) * dt);
    for m = 1:3, g = gainf(M(sel, m), ay(sel)); fprintf('  %s %.3f', names{m}, g); rows(end+1, :) = {'gain_by_speed', sprintf('%g-%g', vb(k), vb(k+1)), names{m}, nnz(sel) * dt, g}; end %#ok<AGROW>
    fprintf('\n');
end
fprintf('\n(2) testB only (files not used to identify B0): a_y error RMS m/s2 (NRMSE %%)\n');
for side = [1 0]
    sel = te & (in == side);
    fprintf('  %-7s [%3.0f s]:', ternary(side, 'inside', 'outside'), nnz(sel) * dt);
    for m = 1:3
        er = rmsf(M(sel, m) - ay(sel)); nr = 100 * er / rmsf(ay(sel));
        fprintf('  %s %.2f (%.1f%%)', names{m}, er, nr); rows(end+1, :) = {'testB', ternary(side, 'inside', 'outside'), names{m}, nnz(sel) * dt, nr}; %#ok<AGROW>
    end
    fprintf('\n');
end
writetable(cell2table(rows, 'VariableNames', {'test', 'bin', 'model', 'seconds', 'value'}), fullfile(outDir, 'KIT_diag_understeer.csv'));

function r = ternary(c, a, b)
    if c, r = a; else, r = b; end
end

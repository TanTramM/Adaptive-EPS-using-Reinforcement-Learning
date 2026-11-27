%DIAG_KIT_LOWSPEED Two checks for section 6.1 (2026-11-25), diagnostic:
%   (1) at low speed the measured/model a_y ratio is above 1. Claim: the small-angle form v^2*delta/L under-predicts at large steering angles
%       (exact kinematics: v^2*tan(delta)/L). Test: ratio measured / (v^2*tan(delta)/L) and median |delta| by speed bin.
%   (2) yaw rate: paired segment bootstrap of NRMSE(A0) - NRMSE(B0) on the test files, inside and outside the small-angle range.
scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
dt = 0.05; nsub = 10; lim = 10 * pi / 180; rng(2026); NB = 500;
run(fullfile(dataDir, 'parameter.m')); L = params.vehicle.l;
pA = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', 9.81, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
id = readtable(fullfile(outDir, 'KIT_ident_kit.csv')); b = strcmp(id.variant, 'B0');
pB = pA; pB.Caf = id.C_alpha_f(b); pB.Car = id.C_alpha_r(b); d0B = id.delta0_deg(b) * pi / 180;
trainNames = arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), [1 3 5 7 9], 'UniformOutput', false);
files = [arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), 1:9, 'UniformOutput', false), {'dynamic_driving_cobble_1.mat'}];
X = []; seg = 0;
for f = files
    s = load_kit_tr(f{1}, dataDir); mu = 1.1; if contains(f{1}, 'cobble'), mu = 0.7; end
    isTest = ~any(strcmp(f{1}, trainNames));
    for i = 1:numel(s)
        q = s(i); seg = seg + 1; pa = pA; pa.mu = mu; pb = pB; pb.mu = mu;
        [gA, aA] = sim_cum23(q.delta, q.v, dt, pa, nsub); [gB, ~] = sim_cum23(q.delta - d0B, q.v, dt, pb, nsub);
        beta = atan((q.vy + 2.395 * q.r) ./ q.v); j = (q.warm:numel(q.v))';
        X = [X; seg * ones(numel(j), 1), isTest * ones(numel(j), 1), abs(q.delta(j)) <= lim & abs(beta(j)) <= lim, q.v(j), q.ay(j), q.r(j), ...
            q.v(j).^2 .* q.delta(j) / L, q.v(j).^2 .* tan(q.delta(j)) / L, aA(j), gA(j), gB(j), abs(q.delta(j))]; %#ok<AGROW>
    end
end
sg = X(:, 1); te = X(:, 2) == 1; in = X(:, 3) == 1; v = X(:, 4); ay = X(:, 5); r = X(:, 6);
kin = X(:, 7); kint = X(:, 8); aA = X(:, 9); gA = X(:, 10); gB = X(:, 11); ad = X(:, 12);
fprintf('(1) ratio measured/model by speed: small-angle kinematic | exact kinematic (tan) | A0 | median |delta| deg\n');
edges = 4:2:16;
for k = 1:numel(edges) - 1
    sel = v >= edges(k) & v < edges(k+1);
    fprintf('  %2d-%2d m/s [%4.0f s]: %.3f | %.3f | %.3f | %5.1f\n', edges(k), edges(k+1), nnz(sel) * dt, (kin(sel)' * ay(sel)) / (kin(sel)' * kin(sel)), ...
        (kint(sel)' * ay(sel)) / (kint(sel)' * kint(sel)), (aA(sel)' * ay(sel)) / (aA(sel)' * aA(sel)), median(ad(sel)) * 180 / pi);
end
fprintf('(2) yaw rate, test files: NRMSE(A0) - NRMSE(B0)\n');
for side = [0 1]
    sel = te & (in == side); us = unique(sg(sel)); d = zeros(NB, 1);
    for k = 1:NB
        pick = us(randi(numel(us), numel(us), 1)); w = zeros(size(v));
        for u = pick', w(sg == u) = w(sg == u) + 1; end
        w = w .* sel; den = sum(w .* r.^2);
        d(k) = 100 * (sqrt(sum(w .* (gA - r).^2) / den) - sqrt(sum(w .* (gB - r).^2) / den));
    end
    d0 = 100 * (sqrt(sum((gA(sel) - r(sel)).^2) / sum(r(sel).^2)) - sqrt(sum((gB(sel) - r(sel)).^2) / sum(r(sel).^2)));
    fprintf('  %s: %.1f points, 95%% CI [%.1f, %.1f], %d segments\n', ternary(side, 'inside', 'outside'), d0, prctile(d, 2.5), prctile(d, 97.5), numel(us));
end
function o = ternary(c, a, b)
    if c, o = a; else, o = b; end
end

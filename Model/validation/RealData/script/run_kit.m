%RUN_KIT Part 1b of the verification: the Cluster 2+3 equations of the thesis plant against the KIT IONIQ 5 measurements, WITHOUT and WITH tire lag.
%   Protocol fixed before running: Documents/Thesis/Verification/TheoDoi_KiemChung.md section 9. Descriptive report, no thresholds.
%
%   Variants: A0 = thesis equations, parameters of the dataset (parameter.m), nothing identified (a real prediction);
%             A1 = A0 plus tire lag (relaxation length 0.609 m, value of the earlier VDB lag block, NOT measured for this tire);
%             B0 = C_alpha_f, C_alpha_r and the steering offset identified on trainB; B1 = B0 plus the relaxation length identified;
%             lin, kin = linear bicycle model and kinematic model (baselines, A parameters).
%   Memory and speed: only 4 signals per file are read and block-averaged to 20 Hz at once (the 20 Hz segments are cached in
%   KIT_segments.mat, about a few hundred kB, so a rerun does not read the 15 MB files again); every segment is simulated once per variant
%   at 20 Hz with 10 RK4 sub-steps; identification uses only the five trainB files. Run with -batch (no desktop).
%   Output in Result/Verification/RealData/: KIT_metrics_kit.csv (long table), KIT_ident_kit.csv, two figures.
%
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); run_kit

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData'); if ~isfolder(outDir), mkdir(outDir); end
cacheFile = fullfile(outDir, 'KIT_segments.mat');
dt = 0.05; nsub = 10; edges = [0 1 3 6 Inf]; bandName = {'<1 m/s2'; '1-3 m/s2'; '3-6 m/s2'; '>6 m/s2'};
sigmaFix = 0.609;                                  % m, protocol 9.4 (A1)

% ---- segments (cached)
mainFiles = [arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), 1:9, 'UniformOutput', false), {'dynamic_driving_cobble_1.mat'}];
extraFiles = {'dynamic_driving_asphalt_b_1.mat', 'dynamic_driving_asphalt_a_cobble_1.mat', 'dynmic_asphalt_b_cobble_1.mat'};
trainNames = arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), [1 3 5 7 9], 'UniformOutput', false);
if isfile(cacheFile)
    load(cacheFile, 'segs');
else
    segs = struct('name', {}, 't', {}, 'v', {}, 'delta', {}, 'r', {}, 'ay', {}, 'vr', {}, 'warm', {}, 'group', {}, 'set', {}, 'mu', {});
    for f = [mainFiles, extraFiles]
        s = load_kit(f{1}, dataDir);
        if isempty(s), fprintf('skipped (missing signal): %s\n', f{1}); continue; end
        for i = 1:numel(s)
            if any(strcmp(f{1}, extraFiles)), g = 'extra'; st = 'extra'; mu = NaN;
            elseif contains(f{1}, 'cobble'), g = 'cobble'; st = 'testB'; mu = 0.7;
            else, g = 'asphalt'; mu = 1.1; st = 'testB'; if any(strcmp(f{1}, trainNames)), st = 'trainB'; end
            end
            s(i).group = g; s(i).set = st; s(i).mu = mu;
        end
        segs = [segs, s]; %#ok<AGROW>
    end
    save(cacheFile, 'segs');
end
group = {segs.group}'; setTag = {segs.set}'; mu = [segs.mu]';
isMain = ismember(group, {'asphalt', 'cobble'});
fprintf('segments: %d (main %d, trainB %d, testB %d, extra %d); main seconds %.0f\n', numel(segs), nnz(isMain), nnz(strcmp(setTag, 'trainB')), nnz(strcmp(setTag, 'testB')), nnz(strcmp(group, 'extra')), ...
    sum(arrayfun(@(q) numel(q.v), segs(isMain))) * dt);

% ---- parameters of the dataset (parameter.m, not modified)
run(fullfile(dataDir, 'parameter.m'));
p0 = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', 9.81, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
L = params.vehicle.l;
fprintf('dataset parameters: m %.0f, lf %.3f, lr %.3f, Iz %.0f, C_f %.0f, C_r %.0f, mu asphalt_a %.2f, cobble %.2f\n', p0.m, p0.lf, p0.lr, p0.Iz, p0.Caf, p0.Car, params.mu.asphalt_a, params.mu.cobblestone);

% ---- identification of B0 and B1 on trainB
train = segs(strcmp(setTag, 'trainB'));
t0 = tic; [pB0, d0B0] = identify_kit(train, p0, false, dt, nsub);
fprintf('B0: C_f %.0f, C_r %.0f, delta0 %.3f deg (%.0f s)\n', pB0.Caf, pB0.Car, d0B0 * 180 / pi, toc(t0));
t0 = tic; [pB1, d0B1] = identify_kit(train, p0, true, dt, nsub);
fprintf('B1: C_f %.0f, C_r %.0f, delta0 %.3f deg, sigma %.3f m (%.0f s)\n', pB1.Caf, pB1.Car, d0B1 * 180 / pi, pB1.sigma, toc(t0));
writetable(table({'A0'; 'A1'; 'B0'; 'B1'}, [p0.Caf; p0.Caf; pB0.Caf; pB1.Caf], [p0.Car; p0.Car; pB0.Car; pB1.Car], [0; 0; d0B0; d0B1] * 180 / pi, [0; sigmaFix; 0; pB1.sigma], ...
    'VariableNames', {'variant', 'C_alpha_f', 'C_alpha_r', 'delta0_deg', 'sigma_m'}), fullfile(outDir, 'KIT_ident_kit.csv'));

% ---- simulate every variant once and collect per-segment sums
allSegs = segs;
V = struct('name', {}, 'p', {}, 'd0', {}, 'kind', {});
V(end+1) = struct('name', 'A0', 'p', p0, 'd0', 0, 'kind', 'mf');
pA1 = p0; pA1.sigma = sigmaFix;  V(end+1) = struct('name', 'A1', 'p', pA1, 'd0', 0, 'kind', 'mf');
V(end+1) = struct('name', 'B0', 'p', pB0, 'd0', d0B0, 'kind', 'mf');
V(end+1) = struct('name', 'B1', 'p', pB1, 'd0', d0B1, 'kind', 'mf');
pl = p0; pl.linear = true;       V(end+1) = struct('name', 'linear', 'p', pl, 'd0', 0, 'kind', 'mf');
V(end+1) = struct('name', 'kinematic', 'p', p0, 'd0', 0, 'kind', 'kin');
pI = p0; pI.Iz = p0.m * p0.lf * p0.lr;       V(end+1) = struct('name', 'sens_Iz_m_lf_lr', 'p', pI, 'd0', 0, 'kind', 'mf');
pC = p0; pC.Caf = 0.5 * p0.Caf; pC.Car = 0.5 * p0.Car;  V(end+1) = struct('name', 'sens_Ca_x0p5', 'p', pC, 'd0', 0, 'kind', 'mf');
pC = p0; pC.Caf = 2 * p0.Caf; pC.Car = 2 * p0.Car;      V(end+1) = struct('name', 'sens_Ca_x2', 'p', pC, 'd0', 0, 'kind', 'mf');
SUM = cell(numel(V), 1); SIM = cell(numel(V), 1);
for k = 1:numel(V)
    t0 = tic; sims = simulate_all(allSegs, V(k), mu, L, dt, nsub, 1.1);
    SUM{k} = seg_sums(allSegs, sims, edges); if any(strcmp(V(k).name, {'A0', 'A1', 'B1'})), SIM{k} = sims; end
    fprintf('simulated %-18s %.1f s\n', V(k).name, toc(t0));
end
% extra files (mu unknown): A0 and A1 with both values of mu as a bracket
ex = strcmp(group, 'extra'); exSegs = segs(ex);
EX = struct('name', {}, 'S', {});
for muv = [1.1 0.7]
    for lagOn = [0 1]
        pp = p0; if lagOn, pp.sigma = sigmaFix; end
        sims = simulate_all(exSegs, struct('p', pp, 'd0', 0, 'kind', 'mf'), muv * ones(numel(exSegs), 1), L, dt, nsub, muv);
        EX(end+1) = struct('name', sprintf('extra_%s_mu%gp%g', ternary(lagOn, 'A1', 'A0'), floor(muv), round(10*(muv-floor(muv)))), 'S', seg_sums(exSegs, sims, edges)); %#ok<AGROW>
    end
end

% ---- long table
rng(2026); rows = {};
sets = {'main', isMain; 'testB', strcmp(setTag, 'testB'); 'trainB', strcmp(setTag, 'trainB')};
groups = {'all', true(numel(segs), 1); 'asphalt', strcmp(group, 'asphalt'); 'cobble', strcmp(group, 'cobble')};
for k = 1:numel(V)
    for si = 1:size(sets, 1)
        for gi = 1:size(groups, 1)
            sel = sets{si, 2} & groups{gi, 2};
            if nnz(sel) == 0, continue; end
            rows = [rows; metric_rows(SUM{k}, sel, bandName, V(k).name, sets{si, 1}, groups{gi, 1}, dt)]; %#ok<AGROW>
        end
    end
end
for e = 1:numel(EX)
    rows = [rows; metric_rows(permute(EX(e).S, [1 2 3]), true(size(EX(e).S, 1), 1), bandName, EX(e).name, 'extra', 'extra', dt)]; %#ok<AGROW>
end
T = cell2table(rows, 'VariableNames', {'variant', 'set', 'group', 'band', 'seconds', 'ay_meas_rms_ms2', 'ay_err_rms_ms2', 'ay_err_rms_g', 'ay_bias_ms2', 'ay_nrmse_pct', 'ay_nrmse_lo', 'ay_nrmse_hi', ...
    'yaw_meas_rms_degs', 'yaw_err_rms_degs', 'yaw_bias_degs', 'yaw_nrmse_pct'});
writetable(T, fullfile(outDir, 'KIT_metrics_kit.csv'));

% ---- printed summary: main set by band, then testB
for sname = {'main', 'testB'}
    fprintf('\n=== set %s, group all: a_y error RMS [m/s2] (NRMSE %%) | yaw error RMS [deg/s] by band ===\n', sname{1});
    for k = [1 2 6 5 3 4]
        fprintf('%-18s', V(k).name);
        for b = 1:5
            r = T(strcmp(T.variant, V(k).name) & strcmp(T.set, sname{1}) & strcmp(T.group, 'all'), :);
            if isempty(r), fprintf(' %20s', '-'); continue; end
            fprintf(' %5.2f (%5.1f%%)/%5.2f ', r.ay_err_rms_ms2(b), r.ay_nrmse_pct(b), r.yaw_err_rms_degs(b));
        end
        fprintf('\n');
    end
    r = T(strcmp(T.variant, 'A0') & strcmp(T.set, sname{1}) & strcmp(T.group, 'all'), :);
    fprintf('seconds per band (+ all): %s\n', mat2str(round(r.seconds')));
end

% ---- figures
isel = find(strcmp({segs.name}, 'dynamic_driving_asphalt_a_4.mat'), 1);
if ~isempty(isel)
    s = segs(isel); a0 = SIM{1}(isel); a1 = SIM{2}(isel); b1 = SIM{4}(isel);
    f = figure('Visible', 'off', 'Position', [100 100 1100 800]);
    subplot(3, 1, 1); plot(s.t, s.delta * 180/pi, 'k'); ylabel('steering angle [deg]'); grid on; title(strrep(s.name, '_', '\_'));
    subplot(3, 1, 2); plot(s.t, s.ay, 'k', s.t, a0.a, 'r', s.t, a1.a, 'b', s.t, b1.a, 'g'); ylabel('a_y [m/s^2]'); legend('measured', 'A0 dataset parameters', 'A1 with lag', 'B1 identified with lag'); grid on;
    subplot(3, 1, 3); plot(s.t, s.r * 180/pi, 'k', s.t, a0.g * 180/pi, 'r', s.t, a1.g * 180/pi, 'b', s.t, b1.g * 180/pi, 'g'); ylabel('yaw rate [deg/s]'); xlabel('t [s]'); grid on;
    exportgraphics(f, fullfile(outDir, 'KIT_ay_time_kit.png'), 'Resolution', 110); close(f);
end
im = find(isMain);
am = []; a0m = []; a1m = [];
for i = im'
    j = (segs(i).warm:numel(segs(i).v))'; j = j(1:5:end);
    am = [am; segs(i).ay(j)]; a0m = [a0m; SIM{1}(i).a(j)]; a1m = [a1m; SIM{2}(i).a(j)]; %#ok<AGROW>
end
f = figure('Visible', 'off', 'Position', [100 100 1100 520]);
subplot(1, 2, 1); plot(am, a0m, '.', 'MarkerSize', 3); hold on; plot([-12 12], [-12 12], 'k'); axis equal; grid on; xlim([-13 13]); ylim([-13 13]); xlabel('measured a_y [m/s^2]'); ylabel('model a_y [m/s^2]'); title('A0: dataset parameters, no lag');
subplot(1, 2, 2); plot(am, a1m, '.', 'MarkerSize', 3); hold on; plot([-12 12], [-12 12], 'k'); axis equal; grid on; xlim([-13 13]); ylim([-13 13]); xlabel('measured a_y [m/s^2]'); title('A1: dataset parameters, with lag');
exportgraphics(f, fullfile(outDir, 'KIT_scatter_kit.png'), 'Resolution', 110); close(f);
fprintf('\nresults in %s\n', outDir);

% =============== local functions ===============
function sims = simulate_all(segs, v, mu, L, dt, nsub, muDefault)
    n = numel(segs); sims = struct('g', cell(1, n), 'a', cell(1, n));
    for i = 1:n
        s = segs(i); d = s.delta - v.d0;
        if strcmp(v.kind, 'kin')
            sims(i).g = s.v .* d / L; sims(i).a = s.v.^2 .* d / L;
        else
            pp = v.p; if isnan(mu(i)), pp.mu = muDefault; else, pp.mu = mu(i); end
            [sims(i).g, sims(i).a] = sim_cum23(d, s.v, dt, pp, nsub);
        end
    end
end

function A = seg_sums(segs, sims, edges)
    nb = numel(edges) - 1; A = zeros(numel(segs), nb, 7);
    for i = 1:numel(segs)
        s = segs(i); j = (s.warm:numel(s.v))'; b = discretize(abs(s.vr(j)), edges);
        for k = 1:nb
            q = j(b == k); ea = sims(i).a(q) - s.ay(q); er = sims(i).g(q) - s.r(q);
            A(i, k, :) = [numel(q), sum(ea.^2), sum(s.ay(q).^2), sum(ea), sum(er.^2), sum(s.r(q).^2), sum(er)];
        end
    end
end

function rows = metric_rows(A, sel, bandName, variant, setName, groupName, dt)
    nb = size(A, 2); rows = cell(nb + 1, 1); idx = find(sel); B = 500;
    for k = 1:nb + 1
        if k <= nb, S = squeeze(sum(A(idx, k, :), 1)); else, S = squeeze(sum(sum(A(idx, :, :), 1), 2)); end
        S = S(:); n = S(1);
        if n == 0, rows{k} = {variant, setName, groupName, ternary(k <= nb, bandName{min(k, nb)}, 'all'), 0, NaN, NaN, NaN, NaN, NaN, NaN, NaN, NaN, NaN, NaN, NaN}; continue; end
        nr = sqrt(S(2) / S(3)); lo = NaN; hi = NaN;
        if numel(idx) > 1
            bs = zeros(B, 1);
            for b = 1:B
                pick = idx(randi(numel(idx), numel(idx), 1));
                if k <= nb, T2 = squeeze(sum(A(pick, k, :), 1)); else, T2 = squeeze(sum(sum(A(pick, :, :), 1), 2)); end
                bs(b) = sqrt(T2(2) / T2(3));
            end
            lo = prctile(bs, 2.5); hi = prctile(bs, 97.5);
        end
        rows{k} = {variant, setName, groupName, ternary(k <= nb, bandName{min(k, nb)}, 'all'), n * dt, sqrt(S(3) / n), sqrt(S(2) / n), sqrt(S(2) / n) / 9.81, S(4) / n, 100 * nr, 100 * lo, 100 * hi, ...
            sqrt(S(6) / n) * 180 / pi, sqrt(S(5) / n) * 180 / pi, S(7) / n * 180 / pi, 100 * sqrt(S(5) / S(6))};
    end
    rows = vertcat(rows{:});
end

function [p, d0] = identify_kit(train, p0, withLag, dt, nsub)
    sa = 0; sr = 0; n = 0;
    for i = 1:numel(train), s = train(i); j = (s.warm:numel(s.v))'; sa = sa + sum(s.ay(j).^2); sr = sr + sum(s.r(j).^2); n = n + numel(j); end
    ayr = sqrt(sa / n); rr = sqrt(sr / n);
    x0 = [p0.Caf / 1e5, p0.Car / 1e5, 0]; lb = [0.5, 0.5, -2]; ub = [6, 6, 2];
    if withLag, x0(4) = 0.6; lb(4) = 0.05; ub(4) = 2; end
    opts = optimoptions('lsqnonlin', 'Display', 'off', 'FunctionTolerance', 1e-8, 'StepTolerance', 1e-8, 'MaxIterations', 30);
    xs = lsqnonlin(@resid, x0, lb, ub, opts);
    p = p0; p.Caf = xs(1) * 1e5; p.Car = xs(2) * 1e5; d0 = xs(3) * pi / 180; if withLag, p.sigma = xs(4); end
    function res = resid(x)
        q = p0; q.Caf = x(1) * 1e5; q.Car = x(2) * 1e5; dd0 = x(3) * pi / 180; if withLag, q.sigma = x(4); end
        res = zeros(2 * n, 1); k = 0;
        for ii = 1:numel(train)
            ss = train(ii); q.mu = ss.mu;
            [g, a] = sim_cum23(ss.delta - dd0, ss.v, dt, q, nsub);
            jj = (ss.warm:numel(ss.v))'; m = numel(jj);
            res(k+1:k+m) = (a(jj) - ss.ay(jj)) / ayr; res(k+m+1:k+2*m) = (g(jj) - ss.r(jj)) / rr; k = k + 2 * m;
        end
        res = res(1:k);
    end
end

function r = ternary(c, a, b)
    if c, r = a; else, r = b; end
end

%RUN_KIT_VALID IONIQ 5 check restricted to the validity range of the small-angle plant (section 2.4): |delta| <= 10 deg and |beta| <= 10 deg.
%   Criterion fixed before running (2026-11-25): both angles are MEASURED, so the sample selection does not depend on any model:
%     delta = effective steering angle of the dataset, beta = atan((v_y,sensor + 2.395*yaw_rate)/v) (sensor to CoG distance given by the authors).
%   Preprocessing, parameters and simulations are those of run_kit (every segment is simulated whole; only the scored samples change).
%   Sets: all (must reproduce run_kit), valid (both angles <= 10 deg), outside (the rest), delta_only (|delta| <= 10 deg, beta ignored).
%   Output: Result/Verification/RealData/KIT_metrics_valid10.csv.   The previous results are not modified.
%
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); run_kit_valid

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
dt = 0.05; nsub = 10; lim = 10 * pi / 180; dSensor = 2.395;
edges = [0 1 3 6 Inf]; bandName = {'<1 m/s2', '1-3 m/s2', '3-6 m/s2', '>6 m/s2'};

run(fullfile(dataDir, 'parameter.m'));
p0 = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', 9.81, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
L = params.vehicle.l;

files = [arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), 1:9, 'UniformOutput', false), {'dynamic_driving_cobble_1.mat'}];
models = {'A0', 'A1', 'linear', 'kinematic'};
sets = {'all', 'valid', 'outside', 'delta_only'};
D = struct('model', {}, 'seg', {}, 'sets', {}, 'band', {}, 'ea', {}, 'er', {}, 'ay', {}, 'r', {});
nseg = 0; maxBeta = 0; maxDelta = 0;
for f = files
    s = load_kit_tr(f{1}, dataDir);
    assert(~isempty(s), 'missing signals in %s', f{1});
    mu = 1.1; if contains(f{1}, 'cobble'), mu = 0.7; end
    for i = 1:numel(s)
        q = s(i); nseg = nseg + 1; j = (q.warm:numel(q.v))';
        beta = atan((q.vy + dSensor * q.r) ./ q.v);
        inD = abs(q.delta(j)) <= lim; inB = abs(beta(j)) <= lim;
        maxBeta = max(maxBeta, max(abs(beta(j)))); maxDelta = max(maxDelta, max(abs(q.delta(j))));
        mask = [true(numel(j), 1), inD & inB, ~(inD & inB), inD];
        for m = 1:numel(models)
            p = p0; p.mu = mu;
            switch models{m}
                case 'A0', [g, a] = sim_cum23(q.delta, q.v, dt, p, nsub);
                case 'A1', p.sigma = 0.609; [g, a] = sim_cum23(q.delta, q.v, dt, p, nsub);
                case 'linear', p.linear = true; [g, a] = sim_cum23(q.delta, q.v, dt, p, nsub);
                case 'kinematic', g = q.v .* q.delta / L; a = q.v.^2 .* q.delta / L;
            end
            D(end+1) = struct('model', m, 'seg', nseg, 'sets', mask, 'band', discretize(abs(q.vr(j)), edges), ...
                'ea', a(j) - q.ay(j), 'er', g(j) - q.r(j), 'ay', q.ay(j), 'r', q.r(j)); %#ok<SAGROW>
        end
    end
end
fprintf('segments %d, max |delta| %.1f deg, max |beta| %.1f deg\n', nseg, maxDelta * 180 / pi, maxBeta * 180 / pi);

rng(2026); B = 500; rows = {};
for m = 1:numel(models)
    Dm = D([D.model] == m);
    for si = 1:numel(sets)
        for b = 1:5
            A = zeros(numel(Dm), 5);                       % per segment: n, sum ea^2, sum ay^2, sum er^2, sum r^2
            for i = 1:numel(Dm)
                k = Dm(i).sets(:, si); if b <= 4, k = k & Dm(i).band == b; end
                A(i, :) = [nnz(k), sum(Dm(i).ea(k).^2), sum(Dm(i).ay(k).^2), sum(Dm(i).er(k).^2), sum(Dm(i).r(k).^2)];
            end
            S = sum(A, 1); n = S(1); used = nnz(A(:, 1) > 0);
            if b <= 4, bn = bandName{b}; else, bn = 'all'; end
            if n == 0, rows(end+1, :) = {models{m}, sets{si}, bn, 0, 0, NaN, NaN, NaN, NaN, NaN, NaN, NaN}; continue; end %#ok<SAGROW>
            idx = find(A(:, 1) > 0); lo = NaN; hi = NaN;
            if numel(idx) > 1
                bs = zeros(B, 1);
                for r = 1:B, T = sum(A(idx(randi(numel(idx), numel(idx), 1)), :), 1); bs(r) = 100 * sqrt(T(2) / T(3)); end
                lo = prctile(bs, 2.5); hi = prctile(bs, 97.5);
            end
            rows(end+1, :) = {models{m}, sets{si}, bn, n * dt, used, sqrt(S(3) / n), sqrt(S(2) / n), 100 * sqrt(S(2) / S(3)), lo, hi, ...
                sqrt(S(4) / n) * 180 / pi, 100 * sqrt(S(4) / S(5))}; %#ok<SAGROW>
        end
    end
end
T = cell2table(rows, 'VariableNames', {'model', 'set', 'band', 'seconds', 'segments', 'ay_meas_rms_ms2', 'ay_err_rms_ms2', 'ay_nrmse_pct', 'ay_nrmse_lo', 'ay_nrmse_hi', 'yaw_err_rms_degs', 'yaw_nrmse_pct'});
writetable(T, fullfile(outDir, 'KIT_metrics_valid10.csv'));
disp(T(:, [1:8, 11, 12]));

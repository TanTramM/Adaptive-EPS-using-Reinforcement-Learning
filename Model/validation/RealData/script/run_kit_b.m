%RUN_KIT_B IONIQ 5 (KIT) verification with the SAME method as the Golf (run_golf_b.m), inside the working range of the thesis.
%   1 kHz -> 20 Hz by 50-sample block average only, NO low-pass filter; the series is cut only below 20 km/h (segments of at least 10 s) and every
%   segment is simulated whole from zero state. The SAME mask is used for the identification objective and for scoring: after the first 2 s of a
%   segment, 20 <= v <= 100 km/h, |v*r| <= 0.4 g (v*r from the unfiltered signals). Bands by |v*r|: <0.1, 0.1-0.2, 0.2-0.3, 0.3-0.4 g.
%   Two splits of the ten files (asphalt a_1..a_9 and cobble). After the 20 km/h cut and the 10 s rule only a_1, a_3..a_9 keep segments (about 148 s scored
%   in all; a_2 and cobble keep none), so the files are split into two halves of similar scored time: K0 identifies on a_1, a_5, a_6, a_9 and tests on a_3, a_4,
%   a_7, a_8; K1 swaps the two sets. mu of the surface is known (asphalt 1.1, cobble 0.7) and used by every model. On the test files five models get
%   the same inputs, the steering offset delta0 of the split removed from the steering angle for all of them (sensor zero offset, as for the Golf):
%     fit        Magic Formula + single track, vehicle data of the authors (parameter.m), C_alpha_f, C_alpha_r and delta0 identified on the training files
%     author     the same equations with the parameters of the authors (C_f = C_r = 234 008 N/rad), nothing identified
%     thesis     the same equations with the thesis parameters of params.json (m 1573 kg ...), mu of the surface
%     linear     linear bicycle model with the identified C_alpha
%     kinematic  a_y = v^2*delta/L, L = 3.0 m
%   RK4 uses NSUB sub-steps per 50 ms sample (identification and scoring).
%   Outputs in Result/Verification/RealData/KitB/: KitB_ident.csv, KitB_<K0,K1>_metrics.csv, KitB_dataset.csv, KitB_summary.txt.
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); run_kit_b
%   Needs References/Dataset_KIT (not in git, 164 MB).

scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData', 'KitB'); if ~isfolder(outDir), mkdir(outDir); end

DT = 0.05; NSUB = 4; G = 9.81;
VMIN = 20 / 3.6; VMAX = 100 / 3.6; AYMAX = 0.4 * G;
files = [arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), 1:9, 'UniformOutput', false), {'dynamic_driving_cobble_1.mat'}];
short = [arrayfun(@(k) sprintf('a_%d', k), 1:9, 'UniformOutput', false), {'cobble'}];
muFile = [repmat(1.1, 1, 9), 0.7];
splits = struct('name', {'K0', 'K1'}, 'train', {[1 5 6 9], [3 4 7 8]}, 'test', {[3 4 7 8], [1 5 6 9]});   % about 77 s / 71 s scored each
models = {'fit', 'author', 'thesis', 'linear', 'kinematic'};
bandName = {'<0.1 g', '0.1-0.2 g', '0.2-0.3 g', '0.3-0.4 g', '0.1-0.4 g', '0-0.4 g'};
bandSet = {1, 2, 3, 4, [2 3 4], [1 2 3 4]};
edges = (0:0.1:0.4) * G;

fid = fopen(fullfile(outDir, 'KitB_summary.txt'), 'w', 'n', 'UTF-8');
say = @(varargin) [fprintf(varargin{:}), fprintf(fid, varargin{:})];
say('IONIQ 5, same method as the Golf: cut below 20 km/h only; no low-pass filter (50-sample block average to 20 Hz); mask 20-100 km/h and |v r| <= 0.4 g (fit and scoring); RK4 sub-steps %d\n\n', NSUB);

% ---- data
data = cell(numel(files), 1);
for f = 1:numel(files)
    s = load_kit_b(files{f}, dataDir, 'vcut', VMIN);
    if isempty(s), s = struct('name', {}, 't', {}, 'v', {}, 'delta', {}, 'r', {}, 'ay', {}, 'vr', {}, 'warm', {}, 'ok', {}, 'mu', {}); end
    n = 0; nb = zeros(1, 4);
    for i = 1:numel(s)
        s(i).ok = s(i).v >= VMIN & s(i).v <= VMAX & abs(s(i).vr) <= AYMAX; s(i).mu = muFile(f);
        j = (s(i).warm:numel(s(i).v))'; j = j(s(i).ok(j));
        n = n + numel(j);
        for k = 1:4, nb(k) = nb(k) + nnz(discretize(abs(s(i).vr(j)), edges) == k); end
    end
    data{f} = s;
    say('%-7s %3d segments, %6.0f s simulated, %6.1f s scored; by band %6.1f / %5.1f / %5.1f / %5.1f s\n', short{f}, numel(s), ...
        sum(arrayfun(@(q) numel(q.v), s)) * DT, n * DT, nb * DT);
end

% ---- parameters: authors (parameter.m) and thesis (params.json)
run(fullfile(dataDir, 'parameter.m'));
p0 = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', G, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
p0.L = params.vehicle.l;
raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
pt = struct('m', raw.cum2.m.value, 'lf', raw.cum2.l_f.value, 'lr', raw.cum2.l_r.value, 'Iz', raw.cum3.Iz.value, 'g', G, ...
    'Caf', raw.cum2.C_alpha_f.value, 'Car', raw.cum2.C_r.value, 'C', raw.cum2.C.value, 'E', raw.cum2.E.value, 'mu', 1);
pt.L = pt.lf + pt.lr;
say('\nIONIQ 5 (authors): m %.0f kg, l_f %.3f, l_r %.3f m, I_z %.0f, C_alpha %.0f / %.0f N/rad\n', p0.m, p0.lf, p0.lr, p0.Iz, p0.Caf, p0.Car);
say('Thesis plant:     m %.0f kg, l_f %.2f, l_r %.2f m, I_z %.0f, C_alpha %.0f / %.0f N/rad\n', pt.m, pt.lf, pt.lr, pt.Iz, pt.Caf, pt.Car);

% ---- splits
identRows = {}; fits = struct([]);
for k = 1:numel(splits)
    sp = splits(k);
    train = [data{sp.train}]; test = [data{sp.test}];
    t0 = tic;
    [p, d0, info] = identify_kit_b(train, p0, DT, NSUB);
    trainSec = scored_seconds(train, DT); testSec = scored_seconds(test, DT);
    say('\n===== %s  fit: %s | test: %s\n', sp.name, strjoin(short(sp.train), ', '), strjoin(short(sp.test), ', '));
    say('C_alpha_f %.0f, C_alpha_r %.0f N/rad per axle, delta0 %.4f deg (resnorm %.5g, %d iterations, exitflag %d, %.0f s)\n', ...
        p.Caf, p.Car, d0 * 180 / pi, info.resnorm, info.iterations, info.exitflag, toc(t0));
    say('scored seconds: fit %.0f, test %.0f\n', trainSec, testSec);
    identRows(end+1, :) = {sp.name, strjoin(short(sp.train), ' + '), strjoin(short(sp.test), ' + '), p.Caf, p.Car, d0 * 180 / pi, trainSec, testSec, ...
        info.resnorm, info.iterations, info.exitflag}; %#ok<SAGROW>

    S = zeros(4, 3); E = zeros(4, 5, 3); vb = cell(4, 1);   % S: n, sum ay^2, sum r^2; E(band, model, [sum e, sum e_ay^2, sum e_r^2])
    for i = 1:numel(test)
        s = test(i); d = s.delta - d0;
        pf = p; pf.mu = s.mu; pa = p0; pa.mu = s.mu; ptt = pt; ptt.mu = s.mu; pl = pf; pl.linear = true;
        [gF, aF] = sim_cum23(d, s.v, DT, pf, NSUB);
        [gA, aA] = sim_cum23(d, s.v, DT, pa, NSUB);
        [gT, aT] = sim_cum23(d, s.v, DT, ptt, NSUB);
        [gL, aL] = sim_cum23(d, s.v, DT, pl, NSUB);
        aK = s.v.^2 .* d / p0.L; gK = s.v .* d / p0.L;
        A = [aF, aA, aT, aL, aK]; R = [gF, gA, gT, gL, gK];
        j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), edges);
        for ib = 1:4
            q = j(b == ib);
            S(ib, :) = S(ib, :) + [numel(q), sum(s.ay(q).^2), sum(s.r(q).^2)];
            ea = A(q, :) - s.ay(q); er = R(q, :) - s.r(q);
            E(ib, :, 1) = E(ib, :, 1) + sum(ea, 1);
            E(ib, :, 2) = E(ib, :, 2) + sum(ea.^2, 1);
            E(ib, :, 3) = E(ib, :, 3) + sum(er.^2, 1);
            vb{ib} = [vb{ib}; s.v(q)];
        end
    end
    rows = {};
    for ib = 1:numel(bandName)
        set_ = bandSet{ib}; T = sum(S(set_, :), 1); n = T(1); vv = vertcat(vb{set_});
        for m = 1:numel(models)
            e = reshape(sum(E(set_, m, :), 1), 1, 3);
            rows(end+1, :) = {sp.name, bandName{ib}, models{m}, n * DT, median(vv) * 3.6, sqrt(T(2) / n), sqrt(e(2) / n), sqrt(e(2) / n) / G, ...
                100 * sqrt(e(2) / T(2)), e(1) / n, sqrt(T(3) / n) * 180 / pi, sqrt(e(3) / n) * 180 / pi, 100 * sqrt(e(3) / T(3))}; %#ok<SAGROW>
        end
    end
    M = cell2table(rows, 'VariableNames', {'split', 'band', 'model', 'seconds', 'v_median_kmh', 'ay_meas_rms_ms2', 'ay_err_rms_ms2', ...
        'ay_err_rms_g', 'NRMSE_ay_pct', 'ay_bias_model_minus_meas_ms2', 'yaw_meas_rms_degs', 'yaw_err_rms_degs', 'NRMSE_yaw_pct'});
    writetable(M, fullfile(outDir, sprintf('KitB_%s_metrics.csv', sp.name)));
    say('band        sec     RMS_ay | model      e_ay m/s2  e_ay g   NRMSE_ay  bias_ay  e_yaw deg/s  NRMSE_yaw\n');
    for i = 1:height(M)
        say('%-10s %7.1f %7.3f | %-10s %8.3f %8.4f %8.1f %% %8.3f %10.3f %10.1f %%\n', M.band{i}, M.seconds(i), M.ay_meas_rms_ms2(i), M.model{i}, ...
            M.ay_err_rms_ms2(i), M.ay_err_rms_g(i), M.NRMSE_ay_pct(i), M.ay_bias_model_minus_meas_ms2(i), M.yaw_err_rms_degs(i), M.NRMSE_yaw_pct(i));
    end
    fits(k).name = sp.name; fits(k).p = p; fits(k).delta0 = d0;
end

I = cell2table(identRows, 'VariableNames', {'split', 'fit_files', 'test_files', 'C_alpha_f', 'C_alpha_r', 'delta0_deg', 'fit_seconds', 'test_seconds', ...
    'resnorm', 'iterations', 'exitflag'});
writetable(I, fullfile(outDir, 'KitB_ident.csv'));
save(fullfile(outDir, 'KitB_ident.mat'), 'fits', 'pt', 'p0', 'NSUB');

% ---- dataset numbers (scored samples; delta with the offset of K0 removed; beta of the K0 fit model)
rows = cell(2, 1); setFiles = {1:10, splits(1).test}; setName = {'all ten files', 'K0 test'};
for k = 1:2
    segs = [data{setFiles{k}}]; v = []; ay = []; vr = []; d = []; bt = [];
    for i = 1:numel(segs)
        s = segs(i); pf = fits(1).p; pf.mu = s.mu;
        [~, ~, beta] = sim_cum23(s.delta - fits(1).delta0, s.v, DT, pf, NSUB);
        j = (s.warm:numel(s.v))'; j = j(s.ok(j));
        v = [v; s.v(j)]; ay = [ay; s.ay(j)]; vr = [vr; s.vr(j)]; d = [d; s.delta(j) - fits(1).delta0]; bt = [bt; beta(j)]; %#ok<AGROW>
    end
    ad = sort(abs(d)) * 180 / pi;
    rows{k} = {setName{k}, numel(v) * DT, min(v) * 3.6, max(v) * 3.6, max(abs(ay)) / G, max(abs(vr)) / G, ad(end), ad(ceil(0.99 * numel(ad))), ...
        max(abs(bt)) * 180 / pi, 100 * mean(ad <= 10 & abs(bt) * 180 / pi <= 10), sqrt(mean((ay - vr).^2))};
end
D = cell2table(vertcat(rows{:}), 'VariableNames', {'set', 'seconds', 'v_min_kmh', 'v_max_kmh', 'ay_meas_max_g', 'vr_max_g', 'delta_max_deg', ...
    'delta_p99_deg', 'beta_model_max_deg', 'small_angle_share_pct', 'ay_minus_vr_rms_ms2'});
writetable(D, fullfile(outDir, 'KitB_dataset.csv'));
say('\n===== dataset numbers\n');
for k = 1:2
    say('%-14s %6.0f s | v %.1f-%.1f km/h | |a_y| max %.3f g | |v r| max %.3f g | |delta| max %.2f, p99 %.2f deg | model |beta| max %.2f deg | small-angle %.1f %% | rms(a_y - v r) %.3f m/s2\n', ...
        D.set{k}, D.seconds(k), D.v_min_kmh(k), D.v_max_kmh(k), D.ay_meas_max_g(k), D.vr_max_g(k), D.delta_max_deg(k), D.delta_p99_deg(k), ...
        D.beta_model_max_deg(k), D.small_angle_share_pct(k), D.ay_minus_vr_rms_ms2(k));
end
fclose(fid);
fprintf('KIT_B DONE: %s\n', outDir);

function sec = scored_seconds(segs, dt)
    sec = 0;
    for i = 1:numel(segs)
        s = segs(i); j = (s.warm:numel(s.v))'; sec = sec + nnz(s.ok(j)) * dt;
    end
end

function [p, delta0, info] = identify_kit_b(train, p0, dt, nsub)
% C_alpha_f, C_alpha_r (N/rad per axle) and delta0 on the masked samples; every residual divided by the RMS of the measured signal (as identify_cum23).
    sa = 0; sr = 0; n = 0;
    for i = 1:numel(train), s = train(i); j = (s.warm:numel(s.v))'; j = j(s.ok(j)); sa = sa + sum(s.ay(j).^2); sr = sr + sum(s.r(j).^2); n = n + numel(j); end
    ayr = sqrt(sa / n); rr = sqrt(sr / n);
    x0 = [p0.Caf / 1e5, p0.Car / 1e5, 0]; lb = [0.3, 0.3, -1]; ub = [6, 6, 1];
    opts = optimoptions('lsqnonlin', 'Display', 'off', 'FunctionTolerance', 1e-8, 'StepTolerance', 1e-8, 'MaxIterations', 40);
    [xs, resn, ~, flag, out] = lsqnonlin(@resid, x0, lb, ub, opts);
    p = p0; p.Caf = xs(1) * 1e5; p.Car = xs(2) * 1e5; delta0 = xs(3) * pi / 180;
    info = struct('exitflag', flag, 'resnorm', resn, 'iterations', out.iterations);
    function res = resid(x)
        q = p0; q.Caf = x(1) * 1e5; q.Car = x(2) * 1e5; dd0 = x(3) * pi / 180;
        res = zeros(2 * n, 1); k = 0;
        for ii = 1:numel(train)
            ss = train(ii); q.mu = ss.mu;
            [g, a] = sim_cum23(ss.delta - dd0, ss.v, dt, q, nsub);
            jj = (ss.warm:numel(ss.v))'; jj = jj(ss.ok(jj)); m = numel(jj);
            res(k+1:k+m) = (a(jj) - ss.ay(jj)) / ayr; res(k+m+1:k+2*m) = (g(jj) - ss.r(jj)) / rr; k = k + 2 * m;
        end
        res = res(1:k);
    end
end

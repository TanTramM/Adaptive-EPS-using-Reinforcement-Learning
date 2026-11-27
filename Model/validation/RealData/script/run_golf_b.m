%RUN_GOLF_B Golf VII verification, way B, inside the working range of the thesis (Documents/Thesis/Verification/HuongDan_ChayLaiGolf.md).
%   The time series is cut only below 20 km/h (segments of at least 10 s) and simulated without further breaks. NO LOW-PASS FILTER: every
%   signal is only block-averaged over 5 samples (100 Hz to 20 Hz). The SAME mask is used for the identification objective and for scoring:
%   after the first 2 s of a segment, yaw sample not lost, 20 <= v <= 100 km/h, |v*r| <= 0.4 g (v*r from the unfiltered signals).
%   Four train/test splits S0-S3; on the test files four models get the same inputs:
%     fit        Magic Formula + single track, C_alpha_f, C_alpha_r, delta0 identified on the training files
%     thesis     the same equations with the thesis parameters of params.json (delta0 of the split removed: sensor zero offset)
%     linear     linear bicycle model with the identified C_alpha
%     kinematic  a_y = v^2*delta/L
%   RK4 uses NSUB sub-steps per 50 ms sample (identification and scoring): below 8 m/s the tire/yaw dynamics are too fast for one step
%   over the whole C_alpha bounds. The step error against NSUB = 20 is printed in the summary.
%   Outputs in Result/Verification/RealData/GolfB/ (old results are not touched):
%     GolfB_ident.csv, GolfB_ident.mat, GolfB_<S0..S3>_metrics.csv, GolfB_compare.csv, GolfB_dataset.csv, GolfB_S0_sens.csv,
%     GolfB_summary.txt, GolfB_S0_time.png
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); run_golf_b

scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData', 'GolfB'); if ~isfolder(outDir), mkdir(outDir); end

DT = 0.05; NSUB = 4; G = 9.81;
VMIN = 20 / 3.6; VMAX = 100 / 3.6; AYMAX = 0.4 * G;
files = {'Dr001_2022-03-08_62A_M7A.mat', 'Dr002_2022-03-08_M6A.mat', 'Dr003_2022-05-09_M6A.mat', ...
         'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
short = {'Dr001 62A', 'Dr002 M6A', 'Dr003 M6A', 'Dr002 62A', 'Dr003 62A'};
splits = struct('name', {'S0', 'S1', 'S2', 'S3'}, 'train', {[1 2 3], [4 2 3], [5 2 3], 5}, 'test', {[4 5], [1 5], [1 4], [1 2 3 4]});
models = {'fit', 'thesis', 'linear', 'kinematic'};
bandName = {'<0.1 g', '0.1-0.2 g', '0.2-0.3 g', '0.3-0.4 g', '0.1-0.4 g', '0-0.4 g'};
bandSet = {1, 2, 3, 4, [2 3 4], [1 2 3 4]};
edges = (0:0.1:0.4) * G;

fid = fopen(fullfile(outDir, 'GolfB_summary.txt'), 'w', 'n', 'UTF-8');
say = @(varargin) [fprintf(varargin{:}), fprintf(fid, varargin{:})];
say('Golf VII, way B: cut below 20 km/h only; no low-pass filter (5-sample block average to 20 Hz); mask 20-100 km/h and |v r| <= 0.4 g (fit and scoring); RK4 sub-steps %d\n\n', NSUB);

% ---- data
data = cell(numel(files), 1);
for f = 1:numel(files)
    s = load_jkk(files{f}, [], 'vcut', VMIN, 'fc', 0);
    n = 0; nb = zeros(1, 4);
    for i = 1:numel(s)
        s(i).ok = s(i).ok & s(i).v >= VMIN & s(i).v <= VMAX & abs(s(i).vr) <= AYMAX;
        j = (s(i).warm:numel(s(i).v))'; j = j(s(i).ok(j));
        n = n + numel(j);
        for k = 1:4, nb(k) = nb(k) + nnz(discretize(abs(s(i).vr(j)), edges) == k); end
    end
    data{f} = s;
    say('%-10s %3d segments, %6.0f s simulated, %6.1f s scored; by band %6.1f / %5.1f / %5.1f / %4.1f s\n', short{f}, numel(s), ...
        sum(arrayfun(@(q) numel(q.v), s)) * DT, n * DT, nb * DT);
end

% ---- thesis parameters
raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
pt = struct('m', raw.cum2.m.value, 'lf', raw.cum2.l_f.value, 'lr', raw.cum2.l_r.value, 'Iz', raw.cum3.Iz.value, 'g', G, ...
    'Caf', raw.cum2.C_alpha_f.value, 'Car', raw.cum2.C_r.value, 'C', raw.cum2.C.value, 'E', raw.cum2.E.value, 'mu', 1);
pt.L = pt.lf + pt.lr;
kus = @(p) (p.m / p.L) * (p.lr / p.Caf - p.lf / p.Car) * G * 180 / pi;
say('\nThesis plant: m %.0f kg, l_f %.2f, l_r %.2f m, I_z %.0f, C_alpha %.0f / %.0f N/rad, K_us %.2f deg/g\n', pt.m, pt.lf, pt.lr, pt.Iz, pt.Caf, pt.Car, kus(pt));

% ---- splits
identRows = {}; cmpRows = {}; fits = struct([]); worstStep = [0 0];
for k = 1:numel(splits)
    sp = splits(k);
    train = [data{sp.train}]; test = [data{sp.test}];
    t0 = tic;
    p0 = golf_params();
    evalc('[p, d0, info] = identify_cum23(train, p0, NSUB);');
    trainSec = scored_seconds(train, DT); testSec = scored_seconds(test, DT);
    say('\n===== %s  fit: %s | test: %s\n', sp.name, strjoin(short(sp.train), ', '), strjoin(short(sp.test), ', '));
    say('C_alpha_f %.0f, C_alpha_r %.0f N/rad per axle, delta0 %.4f deg, K_us %.3f deg/g (resnorm %.5g, %d iterations, exitflag %d, %.0f s)\n', ...
        p.Caf, p.Car, d0 * 180 / pi, kus(p), info.resnorm, info.iterations, info.exitflag, toc(t0));
    say('scored seconds: fit %.0f, test %.0f\n', trainSec, testSec);
    identRows(end+1, :) = {sp.name, strjoin(short(sp.train), ' + '), strjoin(short(sp.test), ' + '), p.Caf, p.Car, d0 * 180 / pi, kus(p), ...
        trainSec, testSec, info.resnorm, info.iterations, info.exitflag}; %#ok<SAGROW>

    % sums per band: n, ssm_ay, ssm_r, sum (ay - vr)^2, sum (ay - vr), v samples; per model: sum e_ay, sum e_ay^2, sum e_r^2
    S = zeros(4, 5); E = zeros(4, 4, 3); vb = cell(4, 1); sim = cell(numel(test), 1);
    pl = p; pl.linear = true;
    for i = 1:numel(test)
        s = test(i); d = s.delta - d0;
        [gF, aF] = sim_cum23(d, s.v, DT, p, NSUB);
        [gT, aT] = sim_cum23(d, s.v, DT, pt, NSUB);
        [gL, aL] = sim_cum23(d, s.v, DT, pl, NSUB);
        aK = s.v.^2 .* d / p.L; gK = s.v .* d / p.L;
        A = [aF, aT, aL, aK]; R = [gF, gT, gL, gK];
        sim{i} = struct('aF', aF, 'gF', gF, 'aT', aT, 'gT', gT);
        j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), edges);
        for ib = 1:4
            q = j(b == ib);
            S(ib, :) = S(ib, :) + [numel(q), sum(s.ay(q).^2), sum(s.r(q).^2), sum((s.ay(q) - s.vr(q)).^2), sum(s.ay(q) - s.vr(q))];
            ea = A(q, :) - s.ay(q); er = R(q, :) - s.r(q);
            E(ib, :, 1) = E(ib, :, 1) + sum(ea, 1);
            E(ib, :, 2) = E(ib, :, 2) + sum(ea.^2, 1);
            E(ib, :, 3) = E(ib, :, 3) + sum(er.^2, 1);
            vb{ib} = [vb{ib}; s.v(q)];
        end
        % integration check: the same run with 20 sub-steps (fit and thesis parameters)
        if ~isempty(j)
            [~, a20] = sim_cum23(d, s.v, DT, p, 20); worstStep(1) = max(worstStep(1), max(abs(a20(j) - aF(j))));
            [~, a20] = sim_cum23(d, s.v, DT, pt, 20); worstStep(2) = max(worstStep(2), max(abs(a20(j) - aT(j))));
        end
    end

    rows = {};
    for ib = 1:numel(bandName)
        set_ = bandSet{ib}; T = sum(S(set_, :), 1); n = T(1); vv = vertcat(vb{set_});
        for m = 1:numel(models)
            e = reshape(sum(E(set_, m, :), 1), 1, 3);
            rows(end+1, :) = {sp.name, bandName{ib}, models{m}, n * DT, median(vv) * 3.6, sqrt(T(2) / n), sqrt(e(2) / n), sqrt(e(2) / n) / G, ...
                100 * sqrt(e(2) / T(2)), e(1) / n, sqrt(T(3) / n) * 180 / pi, sqrt(e(3) / n) * 180 / pi, 100 * sqrt(e(3) / T(3)), ...
                sqrt(T(4) / n), 100 * sqrt(T(4) / T(2)), T(5) / n}; %#ok<SAGROW>
        end
    end
    M = cell2table(rows, 'VariableNames', {'split', 'band', 'model', 'seconds', 'v_median_kmh', 'ay_meas_rms_ms2', 'ay_err_rms_ms2', ...
        'ay_err_rms_g', 'NRMSE_ay_pct', 'ay_bias_model_minus_meas_ms2', 'yaw_meas_rms_degs', 'yaw_err_rms_degs', 'NRMSE_yaw_pct', ...
        'sensors_ay_vs_vr_rms_ms2', 'sensors_ay_vs_vr_NRMSE_pct', 'sensors_ay_minus_vr_mean_ms2'});
    writetable(M, fullfile(outDir, sprintf('GolfB_%s_metrics.csv', sp.name)));

    say('band        sec     RMS_ay  | ay-vr  | model      e_ay m/s2  e_ay g   NRMSE_ay  bias_ay  e_yaw deg/s  NRMSE_yaw\n');
    for i = 1:height(M)
        say('%-10s %7.1f %7.3f | %6.3f | %-10s %8.3f %8.4f %8.1f %% %8.3f %10.3f %10.1f %%\n', M.band{i}, M.seconds(i), M.ay_meas_rms_ms2(i), ...
            M.sensors_ay_vs_vr_rms_ms2(i), M.model{i}, M.ay_err_rms_ms2(i), M.ay_err_rms_g(i), M.NRMSE_ay_pct(i), ...
            M.ay_bias_model_minus_meas_ms2(i), M.yaw_err_rms_degs(i), M.NRMSE_yaw_pct(i));
    end

    for m = 1:numel(models)
        a = M(strcmp(M.model, models{m}) & strcmp(M.band, '0.1-0.2 g'), :);
        c = M(strcmp(M.model, models{m}) & strcmp(M.band, '0.1-0.4 g'), :);
        cmpRows(end+1, :) = {sp.name, models{m}, a.seconds, a.NRMSE_ay_pct, a.NRMSE_yaw_pct, a.ay_err_rms_ms2, ...
            c.seconds, c.NRMSE_ay_pct, c.NRMSE_yaw_pct, c.ay_err_rms_ms2, c.ay_bias_model_minus_meas_ms2}; %#ok<SAGROW>
    end
    fits(k).name = sp.name; fits(k).p = p; fits(k).delta0 = d0; fits(k).info = info; fits(k).train = files(sp.train); fits(k).test = files(sp.test);
    if k == 1, test0 = test; sim0 = sim; end
end
say('\nRK4 check: largest |a_y(NSUB=%d) - a_y(NSUB=20)| on scored test samples: fit %.2e, thesis %.2e m/s2\n', NSUB, worstStep(1), worstStep(2));

I = cell2table(identRows, 'VariableNames', {'split', 'fit_files', 'test_files', 'C_alpha_f', 'C_alpha_r', 'delta0_deg', 'Kus_deg_per_g', ...
    'fit_seconds', 'test_seconds', 'resnorm', 'iterations', 'exitflag'});
writetable(I, fullfile(outDir, 'GolfB_ident.csv'));
save(fullfile(outDir, 'GolfB_ident.mat'), 'fits', 'pt', 'NSUB');
C = cell2table(cmpRows, 'VariableNames', {'split', 'model', 'sec_0p1_0p2g', 'NRMSE_ay_0p1_0p2g_pct', 'NRMSE_yaw_0p1_0p2g_pct', 'ay_err_rms_0p1_0p2g_ms2', ...
    'sec_0p1_0p4g', 'NRMSE_ay_0p1_0p4g_pct', 'NRMSE_yaw_0p1_0p4g_pct', 'ay_err_rms_0p1_0p4g_ms2', 'ay_bias_0p1_0p4g_ms2'});
writetable(C, fullfile(outDir, 'GolfB_compare.csv'));
say('\n===== comparison of the splits\n%s\n', regexprep(evalc('disp(C)'), '</?strong>', ''));

% ---- numbers for Table 6.1 (scored samples only; delta with the offset of the split removed)
setName = {'S0 fit', 'S0 test', 'all five files'}; setFiles = {splits(1).train, splits(1).test, 1:5}; rows = cell(3, 1);
for k = 1:3
    segs = [data{setFiles{k}}]; v = []; ay = []; vr = []; d = []; bt = [];
    for i = 1:numel(segs)
        s = segs(i); [~, ~, beta] = sim_cum23(s.delta - fits(1).delta0, s.v, DT, fits(1).p, NSUB);
        j = (s.warm:numel(s.v))'; j = j(s.ok(j));
        v = [v; s.v(j)]; ay = [ay; s.ay(j)]; vr = [vr; s.vr(j)]; d = [d; s.delta(j) - fits(1).delta0]; bt = [bt; beta(j)]; %#ok<AGROW>
    end
    ad = sort(abs(d)) * 180 / pi;
    rows{k} = {setName{k}, numel(v) * DT, min(v) * 3.6, max(v) * 3.6, max(abs(ay)), max(abs(ay)) / G, max(abs(vr)), max(abs(vr)) / G, ...
        ad(end), ad(ceil(0.99 * numel(ad))), max(abs(bt)) * 180 / pi, nnz(ad > 10) * DT, 100 * mean(ad <= 10 & abs(bt) * 180 / pi <= 10)};
end
D = cell2table(vertcat(rows{:}), 'VariableNames', {'set', 'seconds', 'v_min_kmh', 'v_max_kmh', 'ay_meas_max_ms2', 'ay_meas_max_g', 'vr_max_ms2', 'vr_max_g', ...
    'delta_max_deg', 'delta_p99_deg', 'beta_model_max_deg', 'seconds_delta_over_10deg', 'small_angle_share_pct'});
writetable(D, fullfile(outDir, 'GolfB_dataset.csv'));
say('===== Table 6.1 numbers\n');
for k = 1:3
    say('%-15s %6.0f s | v %.1f-%.1f km/h | |a_y| max %.2f m/s2 (%.3f g) | |v r| max %.3f g | |delta| max %.2f, p99 %.2f deg | model |beta| max %.2f deg | |delta|>10 deg %.1f s | small-angle %.2f %%\n', ...
        D.set{k}, D.seconds(k), D.v_min_kmh(k), D.v_max_kmh(k), D.ay_meas_max_ms2(k), D.ay_meas_max_g(k), D.vr_max_g(k), D.delta_max_deg(k), ...
        D.delta_p99_deg(k), D.beta_model_max_deg(k), D.seconds_delta_over_10deg(k), D.small_angle_share_pct(k));
end

% ---- figure: S0 test segment with the largest turn inside the mask
best = -1;
for i = 1:numel(test0)
    j = (test0(i).warm:numel(test0(i).v))'; j = j(test0(i).ok(j));
    if isempty(j), continue; end
    [mx, im] = max(abs(test0(i).vr(j)));
    if mx > best, best = mx; is = i; ipk = j(im); end
end
s = test0(is); z = sim0{is}; d0 = fits(1).delta0;
w = (max(s.warm, ipk - 400):min(numel(s.v), ipk + 400))'; tt = s.t(w) - s.t(w(1));
say('\nFigure: %s, window %.0f-%.0f s of the segment, peak |v r| %.3f g at %.1f km/h; v in the window %.1f-%.1f km/h, samples outside the mask %d\n', ...
    s.name, s.t(w(1)), s.t(w(end)), best / G, s.v(ipk) * 3.6, min(s.v(w)) * 3.6, max(s.v(w)) * 3.6, nnz(~s.ok(w)));
set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman', 'defaultAxesFontSize', 11);
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 15]);
subplot(3, 1, 1); plot(tt, (s.delta(w) - d0) * 180 / pi, 'k', 'LineWidth', 1); ylabel('Góc bánh trước (độ)'); grid on;
subplot(3, 1, 2); plot(tt, s.ay(w), 'k', tt, z.aF(w), 'r--', tt, z.aT(w), 'b-.', 'LineWidth', 1); ylabel('a_y (m/s^2)'); grid on;
legend('Đo', 'Độ cứng nhận dạng', 'Thông số luận văn', 'Location', 'northoutside', 'Orientation', 'horizontal', 'FontSize', 9);
subplot(3, 1, 3); plot(tt, s.r(w) * 180 / pi, 'k', tt, z.gF(w) * 180 / pi, 'r--', tt, z.gT(w) * 180 / pi, 'b-.', 'LineWidth', 1);
ylabel('Vận tốc góc yaw (độ/s)'); xlabel('Thời gian (s)'); grid on;
exportgraphics(f, fullfile(outDir, 'GolfB_S0_time.png'), 'Resolution', 200); close(f);

% ---- sensitivity of S0 to the assumed parameters (identification repeated for every variant)
V = {'baseline', {}; 'm_minus10', {'m', 1380 * 0.9}; 'm_plus10', {'m', 1380 * 1.1}; 'lfL_040', {'lfL', 0.40}; 'lfL_050', {'lfL', 0.50}; ...
     'Iz_x0p8', {'Iz_factor', 0.8}; 'Iz_x1p2', {'Iz_factor', 1.2}};
train = [data{splits(1).train}]; test = [data{splits(1).test}]; rows = cell(size(V, 1), 1);
say('\n===== S0 sensitivity to the assumed parameters (fitted model, test files)\n');
for iv = 1:size(V, 1)
    p0 = golf_params(V{iv, 2}{:});
    if iv == 1
        p = fits(1).p; d0 = fits(1).delta0;
    else
        evalc('[p, d0] = identify_cum23(train, p0, NSUB);');
    end
    S = zeros(2, 4);                        % rows: 0.1-0.2 g, 0.1-0.4 g; sse_ay, ssm_ay, sse_r, ssm_r
    for i = 1:numel(test)
        s = test(i); [g, a] = sim_cum23(s.delta - d0, s.v, DT, p, NSUB);
        j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), edges);
        for ir = 1:2
            if ir == 1, q = j(b == 2); else, q = j(b >= 2); end
            S(ir, :) = S(ir, :) + [sum((a(q) - s.ay(q)).^2), sum(s.ay(q).^2), sum((g(q) - s.r(q)).^2), sum(s.r(q).^2)];
        end
    end
    rows{iv} = {V{iv, 1}, p.m, p.lf / p.L, p.Iz, p.Caf, p.Car, d0 * 180 / pi, kus(p), 100 * sqrt(S(1,1) / S(1,2)), 100 * sqrt(S(1,3) / S(1,4)), ...
        100 * sqrt(S(2,1) / S(2,2)), 100 * sqrt(S(2,3) / S(2,4))};
    say('%-10s C_af %6.0f C_ar %6.0f K_us %.3f | 0.1-0.2 g: ay %.1f %%, yaw %.1f %% | 0.1-0.4 g: ay %.1f %%, yaw %.1f %%\n', ...
        rows{iv}{1}, p.Caf, p.Car, rows{iv}{8}, rows{iv}{9}, rows{iv}{10}, rows{iv}{11}, rows{iv}{12});
end
Q = cell2table(vertcat(rows{:}), 'VariableNames', {'variant', 'm', 'lf_over_L', 'Iz', 'C_alpha_f', 'C_alpha_r', 'delta0_deg', 'Kus_deg_per_g', ...
    'NRMSE_ay_0p1_0p2g_pct', 'NRMSE_yaw_0p1_0p2g_pct', 'NRMSE_ay_0p1_0p4g_pct', 'NRMSE_yaw_0p1_0p4g_pct'});
writetable(Q, fullfile(outDir, 'GolfB_S0_sens.csv'));
fclose(fid);
fprintf('GOLF_B DONE: %s\n', outDir);

function sec = scored_seconds(segs, dt)
    sec = 0;
    for i = 1:numel(segs)
        s = segs(i); j = (s.warm:numel(s.v))'; sec = sec + nnz(s.ok(j)) * dt;
    end
end

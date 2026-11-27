%MAKE_VERIFICATION_CH6 Numbers and figures of the rewritten section 6.1 (validation of the plant against measured vehicles), 2026-11-25.
%   One script for everything that is new in 6.1, so every number of the section can be regenerated:
%   KIT IONIQ 5 (dataset parameters A0, stiffness identified on the five trainB files B0, linear and kinematic baselines):
%     - regions: all / outside / inside the small-angle range of section 2.4 (|delta| <= 10 deg and |beta| <= 10 deg, both MEASURED,
%       beta = atan((v_y,sensor + 2.395*r)/v)), on all ten main files and on the five test files; segment bootstrap (500) for the NRMSE
%       of A0 and for the paired difference A0 - B0
%     - least-squares ratio measured/model a_y by speed, against the steady-state prediction derived from Rajamani (3.23):
%       a_y = v^2*delta/(L + K*v^2)  ->  ratio = (L + K_model*v^2)/(L + K_vehicle*v^2)
%     - figure: the test segment with the longest time inside the small-angle range, A0 and B0, with the speed; figure: ratio by speed
%   Golf (locked identified parameters): largest |beta| of the model on the two test files (beta is not measured on the Golf).
%   Outputs in Result/Verification/RealData/: KIT_ch6_regions.csv, KIT_ch6_ratio.csv, Hinh_KiemChung_KIT_NhanDang.png, Hinh_KiemChung_TiSo.png
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); make_verification_ch6

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman', 'defaultAxesFontSize', 11);
dt = 0.05; nsub = 10; lim = 10 * pi / 180; dS = 2.395; rng(2026); NB = 500;

run(fullfile(dataDir, 'parameter.m'));
pA = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', 9.81, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
L = params.vehicle.l;
id = readtable(fullfile(outDir, 'KIT_ident_kit.csv')); b = strcmp(id.variant, 'B0');
pB = pA; pB.Caf = id.C_alpha_f(b); pB.Car = id.C_alpha_r(b); d0B = id.delta0_deg(b) * pi / 180;
kus = @(p) p.m / L * (p.lr / p.Caf - p.lf / p.Car);                 % rad per m/s^2 (Rajamani K_V, per-axle stiffness)
KA = kus(pA); KB = kus(pB); g2d = 9.81 * 180 / pi;
fprintf('K_us: dataset %.2f deg/g, identified %.2f deg/g\n', KA * g2d, KB * g2d);

trainNames = arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), [1 3 5 7 9], 'UniformOutput', false);
files = [arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), 1:9, 'UniformOutput', false), {'dynamic_driving_cobble_1.mat'}];
names = {'A0', 'B0', 'linear', 'kinematic'};
X = []; seg = 0; fig1 = []; bestIn = 0;
for f = files
    s = load_kit_tr(f{1}, dataDir); mu = 1.1; if contains(f{1}, 'cobble'), mu = 0.7; end
    isTest = ~any(strcmp(f{1}, trainNames));
    for i = 1:numel(s)
        q = s(i); seg = seg + 1;
        pa = pA; pa.mu = mu; pb = pB; pb.mu = mu; pl = pa; pl.linear = true;
        [gA, aA] = sim_cum23(q.delta, q.v, dt, pa, nsub);
        [gB, aB] = sim_cum23(q.delta - d0B, q.v, dt, pb, nsub);
        [gL, aL] = sim_cum23(q.delta, q.v, dt, pl, nsub);
        gK = q.v .* q.delta / L; aK = q.v .* gK;
        beta = atan((q.vy + dS * q.r) ./ q.v);
        j = (q.warm:numel(q.v))';
        inside = abs(q.delta(j)) <= lim & abs(beta(j)) <= lim;
        X = [X; seg * ones(numel(j), 1), isTest * ones(numel(j), 1), inside, q.v(j), q.ay(j), q.r(j), ...
            aA(j), aB(j), aL(j), aK(j), gA(j), gB(j), gL(j), gK(j), q.v(j).^2 .* tan(q.delta(j)) / L]; %#ok<AGROW>
        if isTest && nnz(inside) > bestIn                     % illustration: test segment with the most small-angle time
            bestIn = nnz(inside);
            fig1 = struct('name', f{1}, 't', q.t(j) - q.t(j(1)), 'd', q.delta(j), 'v', q.v(j), 'ay', q.ay(j), 'r', q.r(j), 'aA', aA(j), 'aB', aB(j), 'gA', gA(j), 'gB', gB(j));
        end
    end
end
sg = X(:, 1); te = X(:, 2) == 1; in = X(:, 3) == 1; v = X(:, 4); ay = X(:, 5); r = X(:, 6); A = X(:, 7:10); G = X(:, 11:14); aKt = X(:, 15);   % exact kinematics v^2*tan(delta)/L (figure only)
fprintf('samples %d (%.0f s), segments %d; inside %.0f s, median v inside %.1f, outside %.1f m/s\n', numel(v), numel(v) * dt, seg, nnz(in) * dt, median(v(in)), median(v(~in)));

% ---- regions table
nr = @(e, y) 100 * sqrt(sum(e.^2) / sum(y.^2));
rows = {};
regs = {'all', true(size(v)); 'outside', ~in; 'inside', in};
sets = {'all files', true(size(v)); 'test files', te};
for si = 1:2
    for ri = 1:3
        sel = sets{si, 2} & regs{ri, 2}; us = unique(sg(sel));
        for m = 1:4
            e = A(sel, m) - ay(sel); eg = G(sel, m) - r(sel);
            bs = zeros(NB, 1);                                           % segment bootstrap of the a_y NRMSE
            for k = 1:NB
                pick = us(randi(numel(us), numel(us), 1)); w = zeros(size(v));
                for u = pick', w(sg == u) = w(sg == u) + 1; end
                w = w .* sel; bs(k) = 100 * sqrt(sum(w .* (A(:, m) - ay).^2) / sum(w .* ay.^2));
            end
            rows(end+1, :) = {sets{si, 1}, regs{ri, 1}, names{m}, nnz(sel) * dt, numel(us), sqrt(mean(ay(sel).^2)), sqrt(mean(e.^2)), nr(e, ay(sel)), ...
                prctile(bs, 2.5), prctile(bs, 97.5), sqrt(mean(eg.^2)) * 180 / pi, nr(eg, r(sel))}; %#ok<AGROW>
        end
    end
end
T = cell2table(rows, 'VariableNames', {'files', 'region', 'model', 'seconds', 'segments', 'ay_meas_rms', 'ay_err_rms', 'ay_nrmse', 'ay_nrmse_lo', 'ay_nrmse_hi', 'yaw_err_rms_degs', 'yaw_nrmse'});
writetable(T, fullfile(outDir, 'KIT_ch6_regions.csv'));
disp(T);

% ---- paired difference A0 - B0 on the test files, inside and outside (segment bootstrap)
for ri = 2:3
    sel = te & regs{ri, 2}; us = unique(sg(sel)); d = zeros(NB, 1);
    for k = 1:NB
        pick = us(randi(numel(us), numel(us), 1)); w = zeros(size(v));
        for u = pick', w(sg == u) = w(sg == u) + 1; end
        w = w .* sel; den = sum(w .* ay.^2);
        d(k) = 100 * (sqrt(sum(w .* (A(:, 1) - ay).^2) / den) - sqrt(sum(w .* (A(:, 2) - ay).^2) / den));
    end
    d0 = nr(A(sel, 1) - ay(sel), ay(sel)) - nr(A(sel, 2) - ay(sel), ay(sel));
    fprintf('test files, %s: NRMSE(A0) - NRMSE(B0) = %.1f points, 95%% CI [%.1f, %.1f], %d segments\n', regs{ri, 1}, d0, prctile(d, 2.5), prctile(d, 97.5), numel(us));
end

% ---- ratio measured/model by speed
edges = 4:2:16; ctr = edges(1:end-1) + 1; R = nan(numel(ctr), 6);
for k = 1:numel(ctr)
    sa = v >= edges(k) & v < edges(k+1); sb = sa & te;
    R(k, :) = [nnz(sa) * dt, (A(sa, 1)' * ay(sa)) / (A(sa, 1)' * A(sa, 1)), (A(sa, 4)' * ay(sa)) / (A(sa, 4)' * A(sa, 4)), ...
        nnz(sb) * dt, (A(sb, 2)' * ay(sb)) / (A(sb, 2)' * A(sb, 2)), (aKt(sa)' * ay(sa)) / (aKt(sa)' * aKt(sa))];
end
writetable(array2table([ctr', R], 'VariableNames', {'v_center', 'seconds_all', 'ratio_A0', 'ratio_kinematic', 'seconds_test', 'ratio_B0_test', 'ratio_kinematic_tan'}), fullfile(outDir, 'KIT_ch6_ratio.csv'));
disp(array2table([ctr', R], 'VariableNames', {'v_center', 'seconds_all', 'ratio_A0', 'ratio_kinematic', 'seconds_test', 'ratio_B0_test', 'ratio_kinematic_tan'}));
vv = linspace(4, 16, 100);
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 8.5]);
plot(ctr, R(:, 2), 'ro', ctr, R(:, 6), 'ks', ctr, R(:, 5), 'b^', 'MarkerSize', 7, 'LineWidth', 1.2); hold on;
plot(vv, (L + KA * vv.^2) ./ (L + KB * vv.^2), 'r--', vv, L ./ (L + KB * vv.^2), 'k:', vv, ones(size(vv)), 'b-', 'LineWidth', 1);
grid on; xlabel('Vận tốc (m/s)'); ylabel('Tỉ số a_y đo / a_y mô hình'); ylim([0.6 1.15]); xlim([4 16]);
legend('Thông số tác giả', 'Động học, v^2tan\delta/L', 'Độ cứng nhận dạng (tệp kiểm tra)', 'Lý thuyết, thông số tác giả', 'Lý thuyết, động học', ...
    'Location', 'southwest', 'FontSize', 9);
exportgraphics(f, fullfile(outDir, 'Hinh_KiemChung_TiSo.png'), 'Resolution', 200); close(f);

% ---- time figure, test segment with the most small-angle time
z = fig1; fprintf('time figure: %s, %.0f s inside the small-angle range\n', z.name, bestIn * dt);
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 19]);
subplot(4, 1, 1); plot(z.t, z.d * 180 / pi, 'k', 'LineWidth', 1); hold on; plot(z.t([1 end]), [10 10], 'k:', z.t([1 end]), [-10 -10], 'k:');
ylabel('Góc lái hiệu dụng (độ)'); grid on;
subplot(4, 1, 2); plot(z.t, z.v, 'k', 'LineWidth', 1); ylabel('Vận tốc (m/s)'); grid on;
subplot(4, 1, 3); plot(z.t, z.ay, 'k', z.t, z.aA, 'r--', z.t, z.aB, 'b-.', 'LineWidth', 1); ylabel('a_y (m/s^2)'); grid on;
legend('Đo', 'Thông số tác giả', 'Độ cứng nhận dạng', 'Location', 'northoutside', 'Orientation', 'horizontal', 'FontSize', 9);
subplot(4, 1, 4); plot(z.t, z.r * 180 / pi, 'k', z.t, z.gA * 180 / pi, 'r--', z.t, z.gB * 180 / pi, 'b-.', 'LineWidth', 1);
ylabel('Vận tốc góc yaw (độ/s)'); xlabel('Thời gian (s)'); grid on;
exportgraphics(f, fullfile(outDir, 'Hinh_KiemChung_KIT_NhanDang.png'), 'Resolution', 200); close(f);

% ---- Golf: largest model side-slip angle on the test files
I = load(fullfile(outDir, 'RealData_ident_golf.mat')); pG = I.p; dG = I.delta0;
bmax = 0; dmax = 0;
for fn = {'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'}
    gs = load_jkk(fn{1});
    for i = 1:numel(gs)
        [~, ~, bt] = sim_cum23(gs(i).delta - dG, gs(i).v, dt, pG);
        j = gs(i).warm:numel(gs(i).v); bmax = max(bmax, max(abs(bt(j)))); dmax = max(dmax, max(abs(gs(i).delta(j) - dG)));
    end
end
fprintf('Golf test files: largest |delta| %.2f deg, largest model |beta| %.2f deg\n', dmax * 180 / pi, bmax * 180 / pi);
fprintf('figures and tables written to %s\n', outDir);

% Figure of thesis section 5.1 (Golf VII), drawn in MATLAB from the fit of run_golf_b (split S0); nothing typed by hand.
%   Time window of a test file of S0: (a) front wheel angle, (b) a_y measured and model with the parameters of the car (identified tire
%   stiffness). The thesis-parameter model is simulated too, only for the window error and for the slopes.
%   Window rule (fixed in the code, written in the caption): 30 s, every sample scored (2 s warm-up passed, 20-100 km/h, |v*r| <= 0.4 g,
%   yaw sample not lost), the car nearly straight (|v*r| < WEND) during the first and the last second, and the most seconds with
%   |v*r| >= 0.2 g. If no window has straight ends at 0.05 g, the threshold is relaxed to 0.1 g.
%   The slopes of the text (fit through the origin, model against measurement, every scored sample of both S0 test files with |v*r| in
%   0.1-0.4 g) are computed here too and written to GolfB_S0_slopes.csv; they do not depend on the window.
%   Outputs: Documents/Thesis/figures/Hinh_XacThuc_Golf.png, Result/Verification/RealData/GolfB/GolfB_S0_slopes.csv
%   Vietnamese labels come from the UTF-8 file make_fig_thesis_5_1_labels.json so that this file stays ASCII.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_5_1.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
run(fullfile(repoDir, 'Model', 'shared', 'setup_paths.m'));
addpath(fullfile(repoDir, 'Model', 'validation', 'RealData', 'script'));
resDir = fullfile(repoDir, 'Result', 'Verification', 'RealData', 'GolfB');
outFile = fullfile(repoDir, 'Documents', 'Thesis', 'figures', 'Hinh_XacThuc_Golf.png');
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_5_1_labels.json'), 'Encoding', 'UTF-8'));

I = load(fullfile(resDir, 'GolfB_ident.mat'));              % fits, pt, NSUB
fit = I.fits(1); dt = 0.05; g = 9.81; vMin = 20 / 3.6; vMax = 100 / 3.6; ayMax = 0.4 * g;
WLEN = round(30 / dt); NEND = round(1 / dt);

% ---- simulate every segment of the S0 test files with both parameter sets
segs = []; sims = struct('gF', {}, 'aF', {}, 'gT', {}, 'aT', {});
for f = 1:numel(fit.test)
    s = load_jkk(fit.test{f}, [], 'vcut', vMin, 'fc', 0);
    for i = 1:numel(s)
        s(i).ok = s(i).ok & s(i).v >= vMin & s(i).v <= vMax & abs(s(i).vr) <= ayMax;
        s(i).ok(1:s(i).warm - 1) = false;
        d = s(i).delta - fit.delta0;
        [gF, aF] = sim_cum23(d, s(i).v, dt, fit.p, I.NSUB);
        [gT, aT] = sim_cum23(d, s(i).v, dt, I.pt, I.NSUB);
        sims(end + 1) = struct('gF', gF, 'aF', aF, 'gT', gT, 'aT', aT); %#ok<SAGROW>
    end
    segs = [segs, s]; %#ok<AGROW>
end

% ---- slopes on every scored sample (independent of the window)
meas = zeros(0, 3); car = zeros(0, 2); thesis = zeros(0, 2);
for i = 1:numel(segs)
    j = find(segs(i).ok);
    meas = [meas; segs(i).ay(j), segs(i).r(j), segs(i).vr(j)]; %#ok<AGROW>
    car = [car; sims(i).aF(j), sims(i).gF(j)]; thesis = [thesis; sims(i).aT(j), sims(i).gT(j)]; %#ok<AGROW>
end
hi = abs(meas(:, 3)) >= 0.1 * g;
fprintf('scored samples %d (%.0f s), of which 0.1-0.4 g %d (%.0f s)\n', size(meas, 1), size(meas, 1) * dt, nnz(hi), nnz(hi) * dt);
model = {car, thesis}; modelName = {'car', 'thesis'}; channel = {'ay', 'yaw'}; rows = cell(4, 4); n = 0;
for c = 1:2
    for m = 1:2
        n = n + 1; x = meas(hi, c); y = model{m}(hi, c);
        rows(n, :) = {channel{c}, modelName{m}, sum(x .* y) / sum(x.^2), nnz(hi) * dt};
        fprintf('%s %s: slope model/measured (0.1-0.4 g) %.3f\n', channel{c}, modelName{m}, rows{n, 3});
    end
end
writetable(cell2table(rows, 'VariableNames', {'channel', 'model', 'slope_model_over_measured_0p1_0p4g', 'seconds'}), ...
    fullfile(resDir, 'GolfB_S0_slopes.csv'));

% ---- window
best = -1;
for wEnd = [0.05, 0.1]
    for i = 1:numel(segs)
        s = segs(i); a = abs(s.vr); N = numel(a);
        for k = 1:5:N - WLEN + 1
            w = (k:k + WLEN - 1)';
            if ~all(s.ok(w)) || any(a(w(1:NEND)) >= wEnd * g) || any(a(w(end - NEND + 1:end)) >= wEnd * g), continue; end
            score = nnz(a(w) >= 0.2 * g);
            if score > best, best = score; iS = i; k0 = k; end
        end
    end
    if best > 0, break; end
end
s = segs(iS); w = (k0:k0 + WLEN - 1)'; t = (0:WLEN - 1)' * dt;
ayM = s.ay(w); Ay = {sims(iS).aF(w), sims(iS).aT(w)};
fprintf('window: %s, starts %.1f s after the segment start, straight-end threshold %.2f g, v %.0f-%.0f km/h, max |v r| %.2f g, %.1f s >= 0.2 g, %.1f s >= 0.3 g\n', ...
    s.name, (k0 - 1) * dt, wEnd, min(s.v(w)) * 3.6, max(s.v(w)) * 3.6, max(abs(s.vr(w))) / g, nnz(abs(s.vr(w)) >= 0.2 * g) * dt, nnz(abs(s.vr(w)) >= 0.3 * g) * dt);
for m = 1:2
    fprintf('window a_y rms error, %s: %.3f m/s2\n', modelName{m}, sqrt(mean((Ay{m} - ayM).^2)));
end

% ---- figure: front wheel angle and a_y with the parameters of the car (the thesis-parameter results stay in the table and in the slopes)
set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman', 'defaultAxesFontSize', 10);
ly = [floor(min([ayM; Ay{1}])) - 0.5, ceil(max([ayM; Ay{1}])) + 0.5];
fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 15 10]);
tl = tiledlayout(fig, 2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
ax = nexttile(tl); hold(ax, 'on'); grid(ax, 'on'); box(ax, 'on');
plot(ax, t, (s.delta(w) - fit.delta0) * 180 / pi, 'k', 'LineWidth', 1.1);
xlim(ax, [0 t(end)]); ylabel(ax, lab.delta); set(ax, 'XTickLabel', []);
title(ax, ['(a) ' lab.title_delta], 'FontWeight', 'normal', 'FontSize', 10);
ax = nexttile(tl); hold(ax, 'on'); grid(ax, 'on'); box(ax, 'on');
plot(ax, t, ayM, 'Color', [0.45 0.45 0.45], 'LineWidth', 1.6);
plot(ax, t, Ay{1}, 'Color', [0.80 0.10 0.10], 'LineWidth', 1.1);
xlim(ax, [0 t(end)]); ylim(ax, ly); ylabel(ax, lab.ay); xlabel(ax, lab.time);
title(ax, ['(b) ' lab.title_car], 'FontWeight', 'normal', 'FontSize', 10);
legend(ax, {lab.legend_meas, lab.legend_model}, 'Location', 'southwest', 'Box', 'off');
exportgraphics(fig, outFile, 'Resolution', 200); close(fig);
fprintf('written %s\n', outFile);

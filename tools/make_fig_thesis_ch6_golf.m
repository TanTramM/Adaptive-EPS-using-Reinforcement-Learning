% Figure of thesis section 6.1.2 (Golf VII), drawn in MATLAB from the way-B fit of run_golf_b (split S0); nothing typed by hand.
%   Panels: road-wheel angle; a_y (measured, measured v*yaw rate, identified stiffness, thesis parameters); yaw rate.
%   Window: 40 s around the largest turn inside the scoring mask on the S0 test files (same choice as run_golf_b); unscored samples are shaded.
%   Output: Documents/Thesis/draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/Hinh_6_1_Golf.png
%   Vietnamese labels come from the UTF-8 file make_fig_thesis_ch6_golf_labels.json so that this file stays ASCII.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_ch6_golf.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
run(fullfile(repoDir, 'Model', 'shared', 'setup_paths.m'));
addpath(fullfile(repoDir, 'Model', 'validation', 'RealData', 'script'));
resDir = fullfile(repoDir, 'Result', 'Verification', 'RealData', 'GolfB');
outFile = fullfile(repoDir, 'Documents', 'Thesis', 'draft', 'v2', 'cho_gop', '2026-11-25_ch6_bo_Tr', 'Hinh_6_1_Golf.png');
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_ch6_golf_labels.json'), 'Encoding', 'UTF-8'));

I = load(fullfile(resDir, 'GolfB_ident.mat'));              % fits, pt, NSUB
fit = I.fits(1); dt = 0.05; g = 9.81; vMin = 20 / 3.6; vMax = 100 / 3.6; ayMax = 0.4 * g;
test = [];
for f = 1:numel(fit.test)
    s = load_jkk(fit.test{f}, [], 'vcut', vMin, 'fc', 0);
    for i = 1:numel(s)
        s(i).ok = s(i).ok & s(i).v >= vMin & s(i).v <= vMax & abs(s(i).vr) <= ayMax;
    end
    test = [test, s]; %#ok<AGROW>
end
best = -1;
for i = 1:numel(test)
    j = (test(i).warm:numel(test(i).v))'; j = j(test(i).ok(j));
    if isempty(j), continue; end
    [mx, im] = max(abs(test(i).vr(j)));
    if mx > best, best = mx; iSeg = i; iPk = j(im); end
end
s = test(iSeg); d = s.delta - fit.delta0;
[gF, aF] = sim_cum23(d, s.v, dt, fit.p, I.NSUB);
[gT, aT] = sim_cum23(d, s.v, dt, I.pt, I.NSUB);
w = (max(s.warm, iPk - 400):min(numel(s.v), iPk + 400))'; t = s.t(w) - s.t(w(1));
skip = ~s.ok(w);
fprintf('%s: window %.0f-%.0f s, peak scored |v r| %.3f g at %.1f km/h, v %.1f-%.1f km/h\n', s.name, s.t(w(1)), s.t(w(end)), best / g, ...
    s.v(iPk) * 3.6, min(s.v(w)) * 3.6, max(s.v(w)) * 3.6);
fprintf('unscored samples %d (%.2f s), of which |v r| <= 0.4 g: %d; largest measured |a_y| %.2f, largest |v r| %.2f m/s2\n', nnz(skip), nnz(skip) * dt, ...
    nnz(skip & abs(s.vr(w)) <= ayMax), max(abs(s.ay(w))), max(abs(s.vr(w))));

set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman', 'defaultAxesFontSize', 11);
fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 17]);
tl = tiledlayout(fig, 3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
vrColor = [0 0.6 0.2];

ax1 = nexttile(tl); hold(ax1, 'on'); grid(ax1, 'on'); box(ax1, 'on');
plot(ax1, t, d(w) * 180 / pi, 'k', 'LineWidth', 1);
ylabel(ax1, lab.delta_ylabel); shade(ax1, t, skip, [-5 10]);

ax2 = nexttile(tl); hold(ax2, 'on'); grid(ax2, 'on'); box(ax2, 'on');
h1 = plot(ax2, t, s.ay(w), 'k', 'LineWidth', 1);
h2 = plot(ax2, t, s.vr(w), '-', 'Color', vrColor, 'LineWidth', 1);
h3 = plot(ax2, t, aF(w), 'r--', 'LineWidth', 1.1);
h4 = plot(ax2, t, aT(w), 'b-.', 'LineWidth', 1.1);
ylabel(ax2, lab.ay_ylabel); h5 = shade(ax2, t, skip, [-4.5 6.5]);

ax3 = nexttile(tl); hold(ax3, 'on'); grid(ax3, 'on'); box(ax3, 'on');
plot(ax3, t, s.r(w) * 180 / pi, 'k', t, gF(w) * 180 / pi, 'r--', t, gT(w) * 180 / pi, 'b-.', 'LineWidth', 1);
ylabel(ax3, lab.yaw_ylabel); xlabel(ax3, lab.t_xlabel); shade(ax3, t, skip, [-20 40]);

lg = legend(ax2, [h1 h2 h3 h4 h5], {lab.legend_meas, lab.legend_vr, lab.legend_fit, lab.legend_thesis, lab.legend_skip}, ...
    'Orientation', 'horizontal', 'FontSize', 9, 'NumColumns', 5);
lg.Layout.Tile = 'north';
exportgraphics(fig, outFile, 'Resolution', 200); close(fig);
fprintf('written %s\n', outFile);

function h = shade(ax, t, skip, yl)
    % grey background over every run of unscored samples, behind the curves
    ylim(ax, yl); xlim(ax, [t(1) t(end)]);
    d = diff([false; skip(:); false]); i0 = find(d == 1); i1 = find(d == -1) - 1; h = gobjects(1);
    for k = 1:numel(i0)
        x = [t(i0(k)), t(i1(k))];
        h = patch(ax, x([1 2 2 1]), yl([1 1 2 2]), [0.82 0.82 0.82], 'EdgeColor', 'none', 'FaceAlpha', 0.7);
        uistack(h, 'bottom');
    end
    set(ax, 'Layer', 'top');
end

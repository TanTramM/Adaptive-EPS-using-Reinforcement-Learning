% Physical illustration of Eq. (2.12), brush picture of the contact patch: (a) very small slip angle,
% (b) larger slip angle. Schematic, no numbers. The force position follows Eq. (2.12): t_p = t0 (1 - k),
% k = |tan(alpha)| / (3 mu Fz / C_alpha); the adhesion/sliding shape follows the brush model (parabolic pressure).
function make_fig_thesis_ch2_pt212()
here = fileparts(mfilename('fullpath')); root = fileparts(here);
L = jsondecode(fileread(fullfile(here, 'make_fig_thesis_ch2_pt212_labels.json')));
a = 75; b = 40; t0 = 25; Smu = 48;        % drawing units: half patch length, half width, t0, deflection scale
kk = [0.05 0.5];
W = 16; H = 10.6; pw = 7.75; ph = pw * 134 / 214;
fig = figure('Visible', 'off', 'Color', 'w', 'Units', 'centimeters', 'Position', [0.5 0.5 W H]);
bg = axes(fig, 'Units', 'centimeters', 'Position', [0 0 W H]); hold(bg, 'on'); axis(bg, 'off'); set(bg, 'XLim', [0 W], 'YLim', [0 H]);
plot(bg, [0.02 W - 0.02], [0.02 H - 0.02], '.', 'Color', 'w');
tex(bg, 8, H - 1.25, '$t_p = t_0 - \underbrace{\mathrm{sgn}(\alpha)\,\frac{t_0\,C_\alpha\tan\alpha}{3\mu F_z}}_{\Delta}$', 15, 'center');
tex(bg, 14.9, H - 1.05, '(2.12)', 12, 'center');
red = [0.62 0.02 0.04]; orange = [0.96 0.74 0.52]; blue = [0.82 0.88 0.97]; dark = [0.25 0.25 0.28];
y0 = 1.75;
plot(bg, [8 8], [y0 - 1.05, y0 + ph + 0.75], '-', 'Color', [0.75 0.75 0.75]);
for i = 1:2
    x0 = 0.15 + (i - 1) * 8.0;
    ax = axes(fig, 'Units', 'centimeters', 'Position', [x0 y0 pw ph]); hold(ax, 'on'); axis(ax, 'off');
    set(ax, 'XLim', [-108 106], 'YLim', [-79 55]);
    k = kk(i); slope = Smu * 1.5 * k / a; th = atan(slope);
    rr = roundrect(-a, a, -b, b, 16); fill(ax, rr(:, 1), rr(:, 2), [0.95 0.95 0.95], 'EdgeColor', [0.35 0.35 0.35]);
    x = linspace(-1, 1, 600); lim = Smu * 0.75 * (1 - x .^ 2); q = min(Smu * 1.5 * k * (1 - x), lim);
    xt = 2 * k - 1; s = x <= xt; h = x >= xt;
    fill(ax, [a * x(h) a * xt], [q(h) 0], blue, 'EdgeColor', 'none');
    fill(ax, [a * x(s) a * xt -a], [q(s) 0 0], orange, 'EdgeColor', 'none');
    for c = -170:7:90                                    % hatch the sliding part (readable in black and white)
        xx = linspace(-a, a * xt, 200); yy = xx - c; qq = Smu * min(1.5 * k * (1 - xx / a), 0.75 * (1 - (xx / a) .^ 2));
        yy(yy < 0 | yy > qq) = NaN; plot(ax, xx, yy, '-', 'Color', [0.55 0.30 0.08], 'LineWidth', 0.5);
    end
    plot(ax, a * x, lim, ':', 'Color', [0.35 0.35 0.35], 'LineWidth', 1.1);
    plot(ax, a * x, q, 'k-', 'LineWidth', 1.7);
    plot(ax, [-a - 8 a + 10], [0 0], '-.', 'Color', [0.35 0.35 0.35], 'LineWidth', 0.8);
    % velocity vector, parallel to the deflection line in the adhesion region
    u = [cos(th) -sin(th)]; arrowL(ax, [0 0], 70 * u, 1.4, 7, 3, 'k');
    tex(ax, 70 * u(1) + 7, 70 * u(2) - 2, '$v$', 12, 'left');
    if i == 2
        tt = linspace(0, -th, 30); plot(ax, 44 * cos(tt), 44 * sin(tt), 'k-', 'LineWidth', 0.8);
        tex(ax, 50 * cos(th / 2), -50 * sin(th / 2), '$\alpha$', 12, 'left');
    end
    % resultant force at distance t_p behind P
    if i == 1
        tp = t0; arrowL(ax, [-tp 0], [-tp 32], 1.7, 6, 3, red);
        tex(ax, -tp + 4, 22, '$F_y$', 12.5, 'left');
        txt(ax, 42, -17, L.adh, 'center', 10.5); plot(ax, [42 42], [-11 1], 'k-', 'LineWidth', 0.6);
    else
        tp = t0 * (1 - k); arrowL(ax, [-tp 0], [-tp 52], 3.6, 8, 4, red);
        tex(ax, -tp - 7, 47, '$F_y$', 13, 'right');
        txt(ax, -85, 44, L.sli, 'center', 10.5); plot(ax, [-76 -55], [38 14], 'k-', 'LineWidth', 0.6);
        txt(ax, 82, 29, L.adh, 'center', 10.5); plot(ax, [66 40], [25 9], 'k-', 'LineWidth', 0.6);
        txt(ax, 48, 50, L.limit, 'center', 10); plot(ax, [30 18], [46 34.8], 'k-', 'LineWidth', 0.6);
    end
    plot(ax, 0, 0, 'ko', 'MarkerFaceColor', 'k', 'MarkerSize', 5); tex(ax, 3, 9, '$P$', 12, 'left');
    % bar: t0 split into t_p and Delta
    yb = -57;
    plot(ax, [-tp -tp], [0 yb + 5], ':', 'Color', [0.15 0.15 0.15], 'LineWidth', 0.8);
    plot(ax, [0 0], [-3 yb + 5], '-', 'Color', [0.15 0.15 0.15], 'LineWidth', 0.7);
    plot(ax, [-t0 -t0], [yb + 5 yb - 16], '-', 'Color', [0.15 0.15 0.15], 'LineWidth', 0.7);
    plot(ax, [0 0], [yb - 5 yb - 16], '-', 'Color', [0.15 0.15 0.15], 'LineWidth', 0.7);
    fill(ax, [-tp 0 0 -tp], yb + [-5 -5 5 5], dark, 'EdgeColor', 'k');
    if t0 - tp > 0.5
        fill(ax, [-t0 -tp -tp -t0], yb + [-5 -5 5 5], 'w', 'EdgeColor', 'k');
        for c = -t0 - 10:4:-tp
            xx = [max(c, -t0) min(c + 10, -tp)]; if xx(2) > xx(1), plot(ax, xx, yb - 5 + (xx - c), 'k-', 'LineWidth', 0.6); end
        end
        tex(ax, -t0 - 4, yb, '$\Delta$', 13, 'right');
    end
    tex(ax, 4, yb, '$t_p$', 13, 'left');
    plot(ax, [-t0 0], (yb - 14) * [1 1], 'k-', 'LineWidth', 0.9);
    arrowL(ax, [-t0 / 2 yb - 14], [-t0 yb - 14], 0.9, 5, 2.2, 'k'); arrowL(ax, [-t0 / 2 yb - 14], [0 yb - 14], 0.9, 5, 2.2, 'k');
    tex(ax, 4, yb - 15, '$t_0$', 13, 'left');
    xc = 4 + (i - 1) * 8;
    txt(bg, xc, y0 + ph + 0.4, L.(sprintf('t%d', i)), 'center', 12, 'FontWeight', 'bold');
    txt(bg, xc, y0 - 0.3, L.(sprintf('d%d', i)), 'center', 10.5);
    txt(bg, xc, y0 - 0.85, L.(sprintf('e%d', i)), 'center', 11.5);
end
txt(bg, 8, 0.2, L.foot, 'center', 10.5);
file = fullfile(root, 'Documents', 'Thesis', 'figures', 'Hinh_2_PT212_vat_ly.png');
exportgraphics(fig, file, 'Resolution', 300, 'BackgroundColor', 'white'); close(fig); fprintf('wrote %s\n', file);
end

function txt(ax, x, y, s, ha, fs, varargin)
text(ax, x, y, s, 'FontName', 'Times New Roman', 'FontSize', fs, 'HorizontalAlignment', ha, 'Interpreter', 'tex', varargin{:});
end
function tex(ax, x, y, s, fs, ha)
text(ax, x, y, s, 'Interpreter', 'latex', 'FontSize', fs, 'HorizontalAlignment', ha);
end
function arrowL(ax, p0, p1, lw, hl, hw, col)
d = norm(p1 - p0); u = (p1 - p0) / d; n = [-u(2) u(1)]; hl = min(hl, 0.8 * d); base = p1 - hl * u;
plot(ax, [p0(1) base(1)], [p0(2) base(2)], '-', 'Color', col, 'LineWidth', lw);
t = [p1; base + hw * n; base - hw * n]; fill(ax, t(:, 1), t(:, 2), col, 'EdgeColor', col);
end
function q = roundrect(x0, x1, y0, y1, r)
c = [x1 - r y1 - r 0; x0 + r y1 - r 90; x0 + r y0 + r 180; x1 - r y0 + r 270]; q = [];
for i = 1:4
    t = deg2rad(c(i, 3) + linspace(0, 90, 20))'; q = [q; c(i, 1) + r * cos(t), c(i, 2) + r * sin(t)]; %#ok<AGROW>
end
end

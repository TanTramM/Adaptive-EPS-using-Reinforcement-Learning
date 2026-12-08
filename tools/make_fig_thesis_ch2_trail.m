% Realistic drawings for thesis Sections 2.3.3-2.3.4 -> Documents/Thesis/figures/.
%   Hinh_2_Caster_thuc.png    : front wheel seen from the side with the suspension strut; caster angle and mechanical trail e_c.
%   Hinh_2_VetKhiNen_thuc.png : tyre footprint seen from above through the tyre; bent tread and pneumatic trail t_p at a small and a large slip angle.
% Tread bending follows the brush tyre model with parabolic pressure, Pacejka (2006), Section 3.2, Eqs. (3.4)-(3.8).  Angles and lengths are
% exaggerated for legibility.  Vietnamese labels are read from make_fig_thesis_ch2_trail_labels.json so that this file stays ASCII.
% Draw.io versions of the same two figures: make_fig_thesis_ch2_trail_drawio.py.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_ch2_trail.m')"
% English labels (make_fig_thesis_ch2_trail_labels_eng.json), caster figure only, written to a chosen folder:
%      matlab -softwareopengl -batch "figLang='eng'; figOut='<folder>'; run('<repo>\tools\make_fig_thesis_ch2_trail.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
outDir = fullfile(repoDir, 'Documents', 'Thesis', 'figures');
if exist('figLang', 'var') && strcmp(figLang, 'eng')
    lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_ch2_trail_labels_eng.json'), 'Encoding', 'UTF-8'));
    drawCaster(lab, fullfile(figOut, 'Hinh_2_Caster_thuc.png'));
    return
end
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_ch2_trail_labels.json'), 'Encoding', 'UTF-8'));
drawCaster(lab, fullfile(outDir, 'Hinh_2_Caster_thuc.png'));
drawFootprint(lab, fullfile(outDir, 'Hinh_2_VetKhiNen_thuc.png'));

%% ---------------------------------------------------------------- figure 1: wheel and strut, orthographic side view
function drawCaster(lab, file)
el = deg2rad(8);                 % camera elevation: shows the road, keeps x and the angles in the side plane
h = 0.300; R = 0.316; nu = deg2rad(14);
xAx = @(z) -(z - h) * tan(nu);   % steering axis in the wheel mid plane
sw = @(z) z * cos(el);           % screen height of a point of the mid plane
fig = figure('Visible', 'off', 'Color', 'w', 'Position', [50 50 1150 1100]);
ax = axes(fig, 'Position', [0 0 1 1]); hold(ax, 'on'); axis(ax, 'equal'); axis(ax, 'off');
xlim(ax, [-0.72 0.78]); ylim(ax, [-0.27 1.165]);

% road
proj = @(x, y, z) [x(:), z(:) * cos(el) + y(:) * sin(el)];
g = proj([-0.66 0.66 0.66 -0.66], [-0.20 -0.20 0.34 0.34], [0 0 0 0]);
patch(ax, g(:, 1), g(:, 2), [0.80 0.80 0.79], 'EdgeColor', 'none');
rng(3);
n = 2600; xs = -0.66 + 1.32 * rand(n, 1); ys = -0.20 + 0.54 * rand(n, 1); s = proj(xs, ys, 0 * xs);
shade = 0.58 + 0.36 * rand(n, 1);
scatter(ax, s(:, 1), s(:, 2), 3 + 7 * rand(n, 1), [shade shade shade], 'filled');
t = linspace(0, 2 * pi, 80);
for k = 6:-1:1
    e = proj((0.075 + 0.017 * k) * cos(t), (0.08 + 0.012 * k) * sin(t), 0 * t);
    patch(ax, e(:, 1), e(:, 2), [0 0 0], 'EdgeColor', 'none', 'FaceAlpha', 0.07);
end

M = struct('V', {{}}, 'F', {{}}, 'C', {{}}, 'S', {{}});
zc = @(z, y) z - y * tan(el);    % put a point of depth y on the same screen height as the mid-plane height z
% --- suspension strut behind the wheel (inboard side, y > 0)
yS = 0.13;
P = @(z) [xAx(z), yS, zc(z, yS)];
M = tube(M, [P(0.34); P(0.64)], 0.036, [0.30 0.31 0.33], 0.35, 24);
M = tube(M, [P(0.64); P(0.93)], 0.014, [0.75 0.77 0.80], 0.6, 16);
u = linspace(0, 1, 700)'; turns = 5.0; zz = 0.625 + 0.275 * u; ph = 2 * pi * turns * u;
a1 = [cos(nu), 0, sin(nu)]; a2 = [0 1 0];
helix = zeros(numel(u), 3);
for i = 1:numel(u)
    helix(i, :) = P(zz(i)) + 0.064 * (cos(ph(i)) * a1 + sin(ph(i)) * a2);
end
M = tube(M, helix, 0.0105, [0.22 0.30 0.45], 0.45, 12);
M = tube(M, [P(0.598); P(0.622)], 0.082, [0.38 0.39 0.41], 0.3, 40);
M = tube(M, [P(0.897); P(0.918)], 0.078, [0.38 0.39 0.41], 0.3, 40);
M = tube(M, [P(0.918); P(0.958)], 0.088, [0.13 0.13 0.14], 0.15, 40);
M = tube(M, [P(0.958); P(0.972)], 0.070, [0.62 0.63 0.66], 0.5, 40);
M = tube(M, [P(0.30); P(0.36)], 0.050, [0.33 0.34 0.36], 0.3, 24);
% --- tyre (surface of revolution about the wheel axis y), flattened at the road
prof = [0.205 -0.082; 0.222 -0.097; 0.250 -0.106; 0.278 -0.104; 0.298 -0.099; 0.310 -0.090; 0.316 -0.078; 0.316 -0.056; 0.307 -0.054; 0.307 -0.047; ...
        0.316 -0.045; 0.316 -0.019; 0.307 -0.017; 0.307 -0.010; 0.316 -0.008; 0.316 0.022; 0.307 0.024; 0.307 0.031; 0.316 0.033; 0.316 0.078; ...
        0.310 0.090; 0.298 0.099; 0.278 0.104; 0.250 0.106; 0.222 0.097; 0.205 0.082];
col = repmat([0.135 0.135 0.14], size(prof, 1) - 1, 1);
col(prof(1:end-1, 1) < 0.3065 & prof(1:end-1, 1) > 0.2975, :) = repmat([0.12 0.12 0.125], nnz(prof(1:end-1, 1) < 0.3065 & prof(1:end-1, 1) > 0.2975), 1);
col([8 12 17], :) = repmat([0.03 0.03 0.03], 3, 1);
M = revolve(M, prof, col, h, 144, 0.12, true);
M = revolve(M, [0.262 -0.1068; 0.266 -0.1075], [0.24 0.24 0.25], h, 144, 0.1, true);
M = revolve(M, [0.228 -0.1012; 0.231 -0.1022], [0.22 0.22 0.23], h, 144, 0.1, true);
% --- rim, brake and hub
M = revolve(M, [0.190 0.150; 0.001 0.152], [0.16 0.16 0.17], h - 0.151 * tan(el), 90, 0.0, false);
M = revolve(M, [0.205 -0.082; 0.212 -0.094; 0.200 -0.096; 0.188 -0.086; 0.184 -0.060], repmat([0.74 0.75 0.78], 4, 1), h, 120, 0.55, false);
M = revolve(M, [0.184 -0.060; 0.182 0.075], [0.30 0.31 0.33], h, 120, 0.2, false);
M = revolve(M, [0.150 -0.012; 0.062 -0.012], [0.55 0.55 0.57], h, 120, 0.5, false);
M = revolve(M, [0.150 -0.012; 0.150 0.006], [0.35 0.35 0.36], h, 120, 0.2, false);
M = sector(M, 0.100, 0.168, deg2rad(150), deg2rad(215), -0.030, -0.006, h, [0.52 0.12 0.10]);
for k = 0:4
    c = pi / 2 + 2 * pi * k / 5 + pi / 5;
    for off = [-1 1]
        r = [0.055 0.188 0.188 0.055];
        th = [c + off * 0.30, c + off * 0.155, c + off * 0.055, c + off * 0.05];
        M = prism(M, r .* cos(th), h + r .* sin(th), -0.083, -0.062, [0.70 0.71 0.75]);
    end
end
M = revolve(M, [0.072 -0.062; 0.066 -0.086; 0.034 -0.090], repmat([0.66 0.67 0.71], 2, 1), h, 80, 0.5, false);
M = revolve(M, [0.034 -0.090; 0.030 -0.098; 0.001 -0.100], repmat([0.40 0.41 0.45], 2, 1), h, 60, 0.6, false);
for k = 0:4
    c = pi / 2 + 2 * pi * k / 5;
    M = tube(M, [0.049 * cos(c), -0.088, h + 0.049 * sin(c); 0.049 * cos(c), -0.099, h + 0.049 * sin(c)], 0.0085, [0.45 0.46 0.50], 0.6, 12);
end
render(ax, M, el);

% --- annotations
AXC = [0.55 0.02 0.02];
halo = @(x, y, w) plot(ax, x, y, '-', 'Color', 'w', 'LineWidth', w);
halo([0 0], [sw(-0.17) sw(1.08)], 3.6);
plot(ax, [0 0], [sw(-0.17) sw(1.08)], '--', 'Color', [0.15 0.15 0.15], 'LineWidth', 1.5);
zA = [-0.085 1.085];
halo(xAx(zA), sw(zA), 6);
plot(ax, xAx(zA), sw(zA), '-.', 'Color', AXC, 'LineWidth', 2.8);
% caster angle arc about the wheel centre
ra = 0.755; th = linspace(pi / 2, pi / 2 + nu, 60);
plot(ax, ra * cos(th), sw(h) + ra * sin(th) * cos(el), 'k-', 'LineWidth', 1.5);
arrowHead(ax, [ra * cos(th(end-4)), sw(h) + ra * sin(th(end-4)) * cos(el)], [ra * cos(th(end)), sw(h) + ra * sin(th(end)) * cos(el)], 0.030, 0.011, 'k');
arrowHead(ax, [ra * cos(th(5)), sw(h) + ra * sin(th(5)) * cos(el)], [ra * cos(th(1)), sw(h) + ra * sin(th(1)) * cos(el)], 0.030, 0.011, 'k');
T = @(x, y, s, ha, varargin) text(ax, x, y, s, 'FontName', 'Times New Roman', 'FontSize', 17, 'HorizontalAlignment', ha, 'Interpreter', 'tex', varargin{:});
T(-0.075, sw(1.125), lab.caster, 'center');
leader = @(x, y) plot(ax, x, y, '-', 'Color', [0.2 0.2 0.2], 'LineWidth', 0.9);
T(-0.40, sw(0.80), lab.axis, 'right', 'Color', AXC);
leader([-0.39 xAx(0.76)], [sw(0.80) sw(0.76)]);
T(0.30, sw(1.075), lab.vertical, 'left'); T(0.30, sw(1.027), lab.vertical2, 'left');
leader([0.29 0.003], [sw(1.055) sw(1.02)]);
% points that define the axis
mk = @(x, y) plot(ax, x, y, 'o', 'MarkerSize', 9, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', 'k', 'LineWidth', 1.6);
mk(xAx(0.965), sw(0.965));
T(0.14, sw(0.90), lab.topmount, 'left');
leader([0.13 xAx(0.962) + 0.012], [sw(0.90) sw(0.962)]);
mk(xAx(0.15), sw(0.15));
T(0.43, sw(0.215), lab.balljoint, 'left'); T(0.43, sw(0.165), lab.balljoint2, 'left');
halo([0.42 xAx(0.15) + 0.012], [sw(0.195) sw(0.152)], 4.5);
plot(ax, [0.42 xAx(0.15) + 0.012], [sw(0.195) sw(0.152)], '-', 'Color', [0.1 0.1 0.1], 'LineWidth', 1.6);
% direction of travel
fatArrow(ax, [0.40 sw(0.66)], [0.66 sw(0.66)], 0.010, 0.045, 0.032, [0.1 0.1 0.1]);
T(0.53, sw(0.71), lab.travel, 'center');
% ground points and e_c
xA = xAx(0);
plot(ax, 0, 0, 'o', 'MarkerSize', 10, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', 'k', 'LineWidth', 1.8);
plot(ax, xA, 0, 'o', 'MarkerSize', 10, 'MarkerFaceColor', AXC, 'MarkerEdgeColor', 'w', 'LineWidth', 1.2);
T(-0.030, -0.062, '{\itP}', 'right'); T(xA + 0.022, -0.062, '{\itA}', 'left');
leader([xA xA], [-0.020 -0.155]); leader([0 0], [-0.157 -0.140]);
yd = -0.140;
plot(ax, [-0.075 xA + 0.075], [yd yd], 'k-', 'LineWidth', 1.6);
arrowHead(ax, [-0.05 yd], [0 yd], 0.030, 0.012, 'k');
arrowHead(ax, [xA + 0.05 yd], [xA yd], 0.030, 0.012, 'k');
T(xA + 0.095, yd, lab.ec, 'left');
T(-0.64, -0.205, lab.keyA, 'left', 'FontSize', 15);
T(-0.64, -0.247, lab.keyP, 'left', 'FontSize', 15);
exportgraphics(ax, file, 'Resolution', 220, 'BackgroundColor', 'white');
close(fig);
fprintf('wrote %s (e_c drawn = %.0f mm, caster drawn = %.0f deg)\n', file, 1000 * xA, rad2deg(nu));
end

%% ---------------------------------------------------------------- figure 2: tyre footprint with bent tread
function drawFootprint(lab, file)
a = 75; b = 85; S = 45; ec = 1.55 * a;     % mm: half length, half width, deflection scale, drawn mechanical trail
fig = figure('Visible', 'off', 'Color', 'w', 'Position', [50 50 1000 1385]);
ax = axes(fig, 'Position', [0 0 1 1]); hold(ax, 'on'); axis(ax, 'equal'); axis(ax, 'off');
X = [-262 200]; Y = [-478 162];
xlim(ax, X); ylim(ax, Y);
panel(ax, lab, 0, 0.15, lab.titleA, a, b, S, ec, 150);
panel(ax, lab, -320, 0.55, lab.titleB, a, b, S, ec, 150);
exportgraphics(ax, file, 'Resolution', 220, 'BackgroundColor', 'white');
close(fig);
fprintf('wrote %s\n', file);
end

function panel(ax, lab, y0, k, ttl, a, b, S, ec, Fscale)
q = @(u) min(1.5 * k * (1 - u), 0.75 * max(0, 1 - u.^2));
d = @(x) S * q(max(-1, min(1, x / a)));
xt = max(-1, 2 * k - 1) * a;
force = 3 * k - 3 * k^2 + k^3;
tp = a * (1 - k)^3 / (1 - k + k^2 / 3) / 3;
alpha = atan(1.5 * k * S / a);
T = @(x, y, s, ha, varargin) text(ax, x, y0 + y, s, 'FontName', 'Times New Roman', 'FontSize', 16, 'HorizontalAlignment', ha, 'Interpreter', 'tex', varargin{:});
M_ = @(x, y, s, ha, fs, varargin) text(ax, x, y0 + y, s, 'FontSize', fs, 'HorizontalAlignment', ha, 'Interpreter', 'latex', 'BackgroundColor', mathBack(y), 'Margin', 1, varargin{:});
ln = @(x, y, varargin) plot(ax, x, y0 + y, varargin{:});
% road surface
rng(7);
patch(ax, [-170 165 165 -170], y0 + [-96 -96 104 104], [0.85 0.85 0.84], 'EdgeColor', 'none');
n = 3500; xs = -170 + 335 * rand(n, 1); ys = -96 + 200 * rand(n, 1); sh = 0.66 + 0.30 * rand(n, 1);
scatter(ax, xs, y0 + ys, 2 + 8 * rand(n, 1), [sh sh sh], 'filled');
% tyre body seen from above (transparent)
t = linspace(0, 2 * pi, 400);
se = @(p, q2) deal(p * sign(cos(t)) .* abs(cos(t)).^(0.22), q2 * sign(sin(t)) .* abs(sin(t)).^(0.30));
[tx, ty] = se(148, 92);
patch(ax, tx, y0 + ty, [0.15 0.15 0.18], 'FaceAlpha', 0.07, 'EdgeColor', [0.35 0.35 0.35], 'LineStyle', '--', 'LineWidth', 1.0);
% footprint: rubber ribs bent by the brush deflection d(x)
edges = [-83 -60; -52 -24; -16 16; 24 52; 60 83];
for i = 1:size(edges, 1)
    ylo = edges(i, 1); yhi = edges(i, 2);
    half = @(y) a * max(0, 1 - (abs(y) / (b + 3)).^6).^(0.25);
    m = 90; w = 5;
    s = linspace(-1, 1, m + 1);
    ya = linspace(ylo, yhi, w + 1);
    Gx = zeros(w + 1, m + 1); Gy = Gx;
    for j = 1:w + 1
        Gx(j, :) = s * half(ya(j));
        Gy(j, :) = ya(j) + d(Gx(j, :));
    end
    for j = 1:w
        for c = 1:m
            px = [Gx(j, c) Gx(j, c+1) Gx(j+1, c+1) Gx(j+1, c)];
            py = [Gy(j, c) Gy(j, c+1) Gy(j+1, c+1) Gy(j+1, c)];
            xm = mean(px);
            tone = 0.33 - 0.19 * max(0, 1 - (xm / a)^2) + 0.025 * (j == 1 || j == w);
            col = tone * [1 1 1.04];
            patch(ax, px, y0 + py, min(col, 1), 'EdgeColor', min(col, 1), 'LineWidth', 0.4);
        end
    end
    ox = [Gx(1, :) Gx(2:end, end)' fliplr(Gx(end, 1:end-1)) Gx(end-1:-1:1, 1)'];
    oy = [Gy(1, :) Gy(2:end, end)' fliplr(Gy(end, 1:end-1)) Gy(end-1:-1:1, 1)'];
    ln(ox, oy, '-', 'Color', [0.05 0.05 0.05], 'LineWidth', 0.9);
    for x0 = -a + 10 + 3 * mod(i, 2):13:a - 8
        yy = linspace(ylo + 3, yhi - 3, 8);
        xx = x0 + 0.22 * (yy - ylo);
        keep = abs(xx) < half(yy) - 3;
        if nnz(keep) > 2
            ln(xx(keep), yy(keep) + d(xx(keep)), '-', 'Color', [0.55 0.55 0.57], 'LineWidth', 1.1);
        end
    end
end
% centre line of the middle rib (bent) and wheel plane (straight)
x = linspace(-a, a, 300);
ln(x(x >= xt), d(x(x >= xt)), '-', 'Color', 'w', 'LineWidth', 3.2);
ln(x(x <= xt), d(x(x <= xt)), ':', 'Color', 'w', 'LineWidth', 3.6);
ln([-162 138], [0 0], '-', 'Color', 'w', 'LineWidth', 3.2);
ln([-162 138], [0 0], '-.', 'Color', [0.1 0.1 0.1], 'LineWidth', 1.4);
for xi = -56:22:56
    if d(xi) > 7
        arrowLine(ax, [xi, y0 + 0.5], [xi, y0 + d(xi) - 1.5], [1 0.86 0.25], 1.8, 5.5, 4.2);
    end
end
ln([xt xt], [-b - 6 b + 6], '--', 'Color', [0.1 0.1 0.1], 'LineWidth', 1.2);
% velocity and slip angle
L = 92;
fatArrow(ax, [0, y0], [L * cos(alpha), y0 - L * sin(alpha)], 1.4, 11, 6, [0.05 0.05 0.05]);
M_(L * cos(alpha) + 6, -L * sin(alpha) - 9, '$v$', 'left', 20);
th = linspace(0, -alpha, 40); r = 70;
ln(r * cos(th), r * sin(th), '-', 'Color', 'w', 'LineWidth', 3.4);
ln(r * cos(th), r * sin(th), '-', 'Color', 'k', 'LineWidth', 1.4);
if k < 0.3
    M_(58, -22, '$\alpha$', 'center', 19);
else
    M_(r * cos(alpha / 2) + 9, -r * sin(alpha / 2) + 1, '$\alpha$', 'left', 19);
end
% resultant lateral force
RED = [0.70 0.02 0.08];
fatArrow(ax, [-tp, y0], [-tp, y0 + Fscale * force], 3.0, 16, 10, RED);
M_(-tp - 9, Fscale * force - 9, '$F_y$', 'right', 20, 'Color', RED);
% wheel centre, steering axis point and aligning torque
ln(0, 0, 'o', 'MarkerSize', 10, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', 'k', 'LineWidth', 1.8);
M_(-9, -14, '$P$', 'right', 18);
AXC = [0.55 0.02 0.02];
ln(ec, 0, 'o', 'MarkerSize', 17, 'MarkerFaceColor', 'w', 'MarkerEdgeColor', AXC, 'LineWidth', 2.2);
ln(ec, 0, '+', 'MarkerSize', 15, 'Color', AXC, 'LineWidth', 1.8);
M_(ec, 19, '$A$', 'center', 19, 'Color', AXC);
tz = linspace(deg2rad(68), deg2rad(-52), 60); rz = 28;
ln(ec + rz * cos(tz), rz * sin(tz), '-', 'Color', 'w', 'LineWidth', 5);
ln(ec + rz * cos(tz), rz * sin(tz), '-', 'Color', AXC, 'LineWidth', 2.4);
arrowHead(ax, [ec + rz * cos(tz(end-7)), y0 + rz * sin(tz(end-7))], [ec + rz * cos(tz(end) - 0.12), y0 + rz * sin(tz(end) - 0.12)], 12, 5, AXC);
M_(ec + 23, 36, '$T_z$', 'left', 20, 'Color', AXC);
% dimensions
y1 = -117; y2 = -143;
ln([-tp -tp], [-3 y2 - 8], '--', 'Color', [0.1 0.1 0.1], 'LineWidth', 0.9);
ln([0 0], [-24 y1 - 8], '-', 'Color', [0.1 0.1 0.1], 'LineWidth', 0.9);
ln([ec ec], [-14 y2 - 8], '-', 'Color', [0.1 0.1 0.1], 'LineWidth', 0.9);
if tp > 30
    dimLine(ax, -tp, 0, y0 + y1);
else
    ln([-tp - 24 24], [y1 y1], 'k-', 'LineWidth', 1.4);
    arrowHead(ax, [-tp - 12, y0 + y1], [-tp, y0 + y1], 10, 4, 'k');
    arrowHead(ax, [12, y0 + y1], [0, y0 + y1], 10, 4, 'k');
end
M_(-tp - 29, y1, '$t_p$', 'right', 19);
dimLine(ax, 0, ec, y0 + y1); M_(ec / 2, y1 + 11, '$e_c$', 'center', 19);
dimLine(ax, -tp, ec, y0 + y2); M_((ec - tp) / 2, y2 + 11, '$e_c + t_p$', 'center', 19);
% titles and region labels
T(-245, 136 - 4 * (k > 0.3), ttl, 'left', 'FontSize', 18, 'FontWeight', 'bold');
xs = (-a + xt) / 2; xs = max(xs, -a + 16);
T(-180, 62, lab.sli, 'right');
ln([-177 xs - 4], [60 -28 + 0.4 * d(xs)], '-', 'Color', [0.05 0.05 0.05], 'LineWidth', 1.0);
ln(xs - 4, -28 + 0.4 * d(xs), '.', 'Color', 'w', 'MarkerSize', 14);
xa = (xt + a) / 2 + 8;
T(88, 79, lab.adh, 'left');
ln([86 xa], [75 38 + 0.3 * d(xa)], '-', 'Color', [0.05 0.05 0.05], 'LineWidth', 1.0);
ln(xa, 38 + 0.3 * d(xa), '.', 'Color', 'w', 'MarkerSize', 14);
if k < 0.3
    T(-180, 2, lab.plane, 'right', 'FontSize', 14);
    T(-180, -62, lab.tyre, 'right', 'FontSize', 14);
    ln([-177 -142], [-62 -74], '-', 'Color', [0.2 0.2 0.2], 'LineWidth', 0.9);
    fatArrow(ax, [112, y0 + 134], [178, y0 + 134], 2.6, 15, 10, [0.1 0.1 0.1]);
    T(145, 150, lab.travel, 'center', 'FontSize', 15);
end
end

%% ---------------------------------------------------------------- 2-D arrow helpers
function arrowHead(ax, pFrom, pTip, len, halfW, col)
u = (pTip - pFrom) / norm(pTip - pFrom); n = [-u(2) u(1)];
p = [pTip; pTip - len * u + halfW * n; pTip - len * u - halfW * n];
patch(ax, p(:, 1), p(:, 2), col, 'EdgeColor', col);
end

function c = mathBack(y)
% white box behind a symbol only where it sits on the road picture
if y > -100, c = 'w'; else, c = 'none'; end
end

function dimLine(ax, x1, x2, y)
plot(ax, [x1 x2], [y y], 'k-', 'LineWidth', 1.4);
arrowHead(ax, [x1 + 12, y], [x1, y], 10, 4, 'k');
arrowHead(ax, [x2 - 12, y], [x2, y], 10, 4, 'k');
end

function arrowLine(ax, p0, p1, col, lw, len, halfW)
u = (p1 - p0) / norm(p1 - p0);
plot(ax, [p0(1) p1(1) - 0.7 * len * u(1)], [p0(2) p1(2) - 0.7 * len * u(2)], '-', 'Color', col, 'LineWidth', lw);
arrowHead(ax, p0, p1, len, halfW / 2 + 0.6, col);
end

function fatArrow(ax, p0, p1, halfShaft, headLen, headHalf, col)
u = (p1 - p0) / norm(p1 - p0); n = [-u(2) u(1)];
q = p1 - headLen * u;
p = [p0 + halfShaft * n; q + halfShaft * n; q + headHalf * n; p1; q - headHalf * n; q - halfShaft * n; p0 - halfShaft * n];
patch(ax, p(:, 1), p(:, 2), col, 'EdgeColor', 'w', 'LineWidth', 1.6);
end

%% ---------------------------------------------------------------- small mesh renderer (orthographic, painter's order)
function M = addMesh(M, V, F, C, spec)
M.V{end+1} = V; M.F{end+1} = F; M.C{end+1} = C; M.S{end+1} = spec * ones(size(F, 1), 1);
end

function M = revolve(M, prof, col, h, nth, spec, flatten)
th = linspace(0, 2 * pi, nth + 1)'; np = size(prof, 1);
V = zeros((nth + 1) * np, 3);
for j = 1:np
    id = (j - 1) * (nth + 1) + (1:nth + 1);
    V(id, :) = [prof(j, 1) * cos(th), prof(j, 2) * ones(nth + 1, 1), h + prof(j, 1) * sin(th)];
end
if flatten, V(:, 3) = max(V(:, 3), 0); end
F = zeros(nth * (np - 1), 4); C = zeros(nth * (np - 1), 3); r = 0;
for j = 1:np - 1
    for i = 1:nth
        r = r + 1; o = (j - 1) * (nth + 1) + i;
        F(r, :) = [o, o + 1, o + nth + 2, o + nth + 1];
        C(r, :) = col(min(j, size(col, 1)), :);
    end
end
M = addMesh(M, V, F, C, spec);
end

function M = tube(M, path, rad, col, spec, ns)
n = size(path, 1);
if n == 2                       % straight cylinder: subdivide and close both ends
    s = linspace(0, 1, 12)'; path = (1 - s) * path(1, :) + s * path(2, :); n = 12; caps = true;
else
    caps = false;
end
ph = linspace(0, 2 * pi, ns + 1)';
V = zeros(n * (ns + 1), 3); ref = [0 1 0];
for i = 1:n
    t = path(min(i + 1, n), :) - path(max(i - 1, 1), :); t = t / norm(t);
    if abs(dot(t, ref)) > 0.9, ref = [1 0 0]; end
    e1 = cross(t, ref); e1 = e1 / norm(e1); e2 = cross(t, e1); ref = cross(e1, t);
    V((i - 1) * (ns + 1) + (1:ns + 1), :) = path(i, :) + rad * (cos(ph) * e1 + sin(ph) * e2);
end
F = zeros((n - 1) * ns, 4); r = 0;
for i = 1:n - 1
    for j = 1:ns
        r = r + 1; o = (i - 1) * (ns + 1) + j;
        F(r, :) = [o, o + 1, o + ns + 2, o + ns + 1];
    end
end
M = addMesh(M, V, F, repmat(col, size(F, 1), 1), spec);
if caps
    for i = [1 n]
        ids = (i - 1) * (ns + 1) + (1:ns);
        Vc = [V(ids, :); path(i, :)];
        Fc = [(1:ns)', [2:ns 1]', repmat(ns + 1, ns, 1), repmat(ns + 1, ns, 1)];
        M = addMesh(M, Vc, Fc, repmat(col, ns, 1), spec);
    end
end
end

function M = prism(M, x, z, y0, y1, col)
n = numel(x);
V = [x(:), y0 * ones(n, 1), z(:); x(:), y1 * ones(n, 1), z(:)];
for i = 1:n
    j = mod(i, n) + 1;
    M = addMesh(M, V, [i j j + n i + n], 0.8 * col, 0.3);
end
% front face, split into slices so that the depth sort stays local
m = 8; s = linspace(0, 1, m + 1);
A = [x(1) z(1)]; B = [x(2) z(2)]; C = [x(3) z(3)]; D = [x(4) z(4)];
for i = 1:m
    q = [A + s(i) * (B - A); A + s(i + 1) * (B - A); D + s(i + 1) * (C - D); D + s(i) * (C - D)];
    M = addMesh(M, [q(:, 1), y0 * ones(4, 1), q(:, 2)], [1 2 3 4], col, 0.55);
end
end

function M = sector(M, r1, r2, t1, t2, y0, y1, h, col)
t = linspace(t1, t2, 17);
for i = 1:16
    r = [r1 r2 r2 r1]; th = [t(i) t(i) t(i + 1) t(i + 1)];
    M = addMesh(M, [(r .* cos(th))', y0 * ones(4, 1), (h + r .* sin(th))'], [1 2 3 4], col, 0.35);
    M = addMesh(M, [r2 * cos(th([1 4])), r2 * cos(th([4 1])); y0 y0 y1 y1; h + r2 * sin(th([1 4])), h + r2 * sin(th([4 1]))]', [1 2 3 4], 0.75 * col, 0.2);
end
end

function render(ax, M, el)
view_ = [0, cos(el), -sin(el)];                       % from the camera into the scene
L = [-0.35, -0.75, 0.56]; L = L / norm(L);            % light from the upper left front
H = L - view_; H = H / norm(H);
P = []; C = []; D = [];
for m = 1:numel(M.V)
    V = M.V{m}; F = M.F{m};
    for i = 1:size(F, 1)
        q = V(F(i, :), :);
        nrm = cross(q(3, :) - q(1, :), q(4, :) - q(2, :));
        if norm(nrm) < 1e-12, nrm = cross(q(2, :) - q(1, :), q(3, :) - q(1, :)); end
        if norm(nrm) < 1e-12, continue; end
        nrm = nrm / norm(nrm);
        if dot(nrm, view_) > 0, nrm = -nrm; end
        c = M.C{m}(i, :) * (0.50 + 0.68 * max(0, dot(nrm, L))) + M.S{m}(i) * 0.55 * max(0, dot(nrm, H))^24 * [1 1 1];
        uv = [q(:, 1), q(:, 3) * cos(el) + q(:, 2) * sin(el)];
        d0 = uv - mean(uv, 1);                        % enlarge the face by about one pixel so that no seam shows
        uv = uv + 0.0007 * d0 ./ max(sqrt(sum(d0.^2, 2)), 1e-9);
        P(end+1, :) = reshape(uv', 1, []);            %#ok<AGROW>
        C(end+1, :) = min(c, 1);                      %#ok<AGROW>
        D(end+1, 1) = mean(q * view_');               %#ok<AGROW>
    end
end
[~, o] = sort(D, 'descend');
P = P(o, :); C = C(o, :);
n = size(P, 1);
Vx = reshape(P(:, 1:2:end)', [], 1); Vy = reshape(P(:, 2:2:end)', [], 1);
F = reshape(1:4 * n, 4, n)';
patch(ax, 'Faces', F, 'Vertices', [Vx Vy], 'FaceVertexCData', repelem(C, 4, 1), 'FaceColor', 'flat', 'EdgeColor', 'none');   % one colour per vertex
end

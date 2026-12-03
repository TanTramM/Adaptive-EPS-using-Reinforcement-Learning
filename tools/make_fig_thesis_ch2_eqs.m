% Figures for thesis sections 2.3.3 and 2.3.4: one figure per equation (2.11), (2.12), (2.13).
% Curves are computed from Eqs. (2.9)-(2.13) with the parameters in Model/shared/data/params.json.
function make_fig_thesis_ch2_eqs()
here = fileparts(mfilename('fullpath')); root = fileparts(here);
lab = jsondecode(fileread(fullfile(here, 'make_fig_thesis_ch2_eqs_labels.json')));
P = jsondecode(fileread(fullfile(root, 'Model', 'shared', 'data', 'params.json')));
out = fullfile(root, 'Documents', 'Thesis', 'figures');
p.m = P.cum2.m.value; p.g = P.cum2.g.value; p.lf = P.cum2.l_f.value; p.lr = P.cum2.l_r.value;
p.Ca = P.cum2.C_alpha_f.value; p.C = P.cum2.C.value; p.E = P.cum2.E.value;
p.nst = P.cum2.n_st.value; p.t0 = P.cum2.t_0.value; p.ec = P.cum2.e_p0.value - P.cum2.t_0.value;
p.Fz = p.m * p.g * p.lr / (p.lf + p.lr);
figGeometry(lab, fullfile(out, 'Hinh_2_PT211_canh_tay_don.png'));
figCurves(lab, p, fullfile(out, 'Hinh_2_PT212_duong_cong.png'));
figGear(lab, p, fullfile(out, 'Hinh_2_PT213_mo_men_phan_luc.png'));
end

%% ------------------------------------------------------------------ model equations
function [Fy, tp, Tz] = tyre(p, al, mu)
D = mu * p.Fz; B = p.Ca / (p.C * D);
Fy = D * sin(p.C * atan(B * al - p.E * (B * al - atan(B * al))));      % (2.9)
tp = max(0, p.t0 - sign(al) .* p.t0 * p.Ca .* tan(al) / (3 * mu * p.Fz)); % (2.12), clipped at 0
Tz = Fy .* (p.ec + tp);                                                % (2.11)
end

%% ------------------------------------------------------------------ figure: curves
function figCurves(lab, p, file)
H = 20.4;
[fig, bg] = canvas(16, H);
cols = [0.00 0.18 0.45; 0.80 0.33 0.00]; sty = {'-', '--'}; mus = [0.8 0.3];
ad = linspace(0, 10, 2001); a = deg2rad(ad); a0 = 2;
pos = {[1.75 14.75 12.1 4.45], [1.75 7.95 12.1 4.45], [1.75 1.25 12.1 4.45]};

ax = cell(1, 3);
for i = 1:3
    ax{i} = axes(fig, 'Units', 'centimeters', 'Position', pos{i}); hold(ax{i}, 'on');
    set(ax{i}, 'FontName', 'Times New Roman', 'FontSize', 10, 'Box', 'off', 'XLim', [0 10], 'XTick', 0:10, ...
        'XGrid', 'on', 'YGrid', 'on', 'GridAlpha', 0.12, 'TickDir', 'out', 'LineWidth', 0.8, 'Layer', 'top');
end
set(ax{1}, 'XTickLabel', []); set(ax{2}, 'XTickLabel', []);
set(ax{1}, 'YLim', [0 8.4]); set(ax{2}, 'YLim', [0 55], 'YTick', 0:10:50); set(ax{3}, 'YLim', [0 300], 'YTick', 0:50:300);
% caster part of the arm
fill(ax{2}, [0 10 10 0], 1000 * p.ec * [0 0 1 1], [0.86 0.86 0.86], 'EdgeColor', 'none');
for x = -2:0.45:10                                    % hatching, readable in black and white
    xs = [x, x + 1.3]; ys = [0, 1000 * p.ec];
    if xs(1) < 0, ys(1) = ys(1) + (0 - xs(1)) / 1.3 * 1000 * p.ec; xs(1) = 0; end
    if xs(2) > 10, ys(2) = ys(2) - (xs(2) - 10) / 1.3 * 1000 * p.ec; xs(2) = 10; end
    if xs(2) > xs(1), plot(ax{2}, xs, ys, '-', 'Color', [0.74 0.74 0.74], 'LineWidth', 0.5); end
end
txt(ax{2}, 5.2, 11.5, fmt(lab.ecband, 1000 * p.ec), 'center', 'BackgroundColor', [0.86 0.86 0.86], 'Margin', 2);
V = zeros(2, 3); pk = zeros(2, 2);
for k = 1:2
    mu = mus(k);
    [Fy, tp, Tz] = tyre(p, a, mu);
    asl = atand(3 * mu * p.Fz / p.Ca);
    plot(ax{1}, ad, Fy / 1000, sty{k}, 'Color', cols(k, :), 'LineWidth', 1.9);
    in = ad <= asl;
    plot(ax{2}, ad(in), 1000 * (p.ec + tp(in)), sty{k}, 'Color', cols(k, :), 'LineWidth', 1.9);
    plot(ax{2}, [asl 10], 1000 * p.ec * [1 1] + (k == 1) * 0, sty{k}, 'Color', cols(k, :), 'LineWidth', 1.9);
    plot(ax{3}, ad, Tz, sty{k}, 'Color', cols(k, :), 'LineWidth', 1.9);
    plot(ax{2}, asl, 1000 * p.ec, 'o', 'MarkerSize', 6, 'MarkerFaceColor', 'w', 'Color', cols(k, :), 'LineWidth', 1.4);
    txt(ax{2}, asl + 0.05, 28.3, fmt(lab.asl, asl), 'left', 'Color', cols(k, :));
    [fmax, iF] = max(Fy); [tmax, iT] = max(Tz); pk(k, :) = [ad(iF) ad(iT)];
    plot(ax{1}, ad(iF), fmax / 1000, 'v', 'MarkerSize', 6, 'MarkerFaceColor', cols(k, :), 'Color', cols(k, :));
    plot(ax{3}, ad(iT), tmax, 'v', 'MarkerSize', 6, 'MarkerFaceColor', cols(k, :), 'Color', cols(k, :));
    [f0, t0, z0] = tyre(p, deg2rad(a0), mu); V(k, :) = [f0 / 1000, 1000 * t0, z0];
    for i = 1:3
        yv = [f0 / 1000, 1000 * (p.ec + t0), z0];
        plot(ax{i}, a0, yv(i), 'o', 'MarkerSize', 6.5, 'MarkerFaceColor', cols(k, :), 'MarkerEdgeColor', 'w', 'LineWidth', 1);
    end
    fprintf('mu=%.1f  alpha_sl=%.2f deg  peak Fy %.2f deg  peak Tz %.2f deg | at %g deg: Fy=%.0f N tp=%.1f mm Tz=%.1f Tr=%.2f\n', ...
        mu, asl, ad(iF), ad(iT), a0, f0, 1000 * t0, z0, z0 / p.nst);
end
for i = 1:3, plot(ax{i}, [a0 a0], ax{i}.YLim .* [1 0.93], ':', 'Color', [0.2 0.2 0.2], 'LineWidth', 1); end
txt(ax{1}, a0 + 0.1, 7.95, fmt(lab.example, a0), 'left');
box = {'BackgroundColor', 'w', 'Margin', 1};
% values read at a0
txt(ax{1}, a0 + 0.14, 4.35, sprintf('%.2f kN', V(1, 1)), 'left', 'Color', cols(1, :), box{:});
txt(ax{1}, a0 + 0.14, 2.05, sprintf('%.2f kN', V(2, 1)), 'left', 'Color', cols(2, :), box{:});
txt(ax{2}, a0 + 0.12, 45.5, sprintf('%.1f mm  ({\\itt_p} = %.1f)', 1000 * p.ec + V(1, 2), V(1, 2)), 'left', 'Color', cols(1, :), box{:});
txt(ax{2}, a0 + 0.14, 18.4, sprintf('%.1f mm  ({\\itt_p} = %.1f)', 1000 * p.ec + V(2, 2), V(2, 2)), 'left', 'Color', cols(2, :), 'BackgroundColor', [0.86 0.86 0.86], 'Margin', 1);
txt(ax{3}, a0 - 0.14, 232, sprintf('%.0f', V(1, 3)), 'right', 'Color', cols(1, :), box{:});
txt(ax{3}, a0 + 0.14, 50, sprintf('%.0f', V(2, 3)), 'left', 'Color', cols(2, :), box{:});
% t0 bracket at alpha = 0
xb = 0.28; y1 = 1000 * p.ec; y2 = 1000 * (p.ec + p.t0);
plot(ax{2}, [xb xb], [y1 y2], 'k-', 'LineWidth', 0.9); plot(ax{2}, xb + [-0.1 0.1], [y1 y1], 'k-', xb + [-0.1 0.1], [y2 y2], 'k-', 'LineWidth', 0.9);
txt(ax{2}, xb + 0.14, 27.2, sprintf('{\\itt}_0 = %.0f mm', 1000 * p.t0), 'left', box{:});
% curve names
txt(ax{1}, 7.9, 6.65, '\mu = 0.8', 'center', 'Color', cols(1, :), 'FontSize', 11.5);
txt(ax{1}, 7.9, 3.35, '\mu = 0.3', 'center', 'Color', cols(2, :), 'FontSize', 11.5);
txt(ax{2}, 5.35, 35.5, '\mu = 0.8', 'left', 'Color', cols(1, :), 'FontSize', 11.5);
txt(ax{2}, 1.05, 24.8 + 3.4, '\mu = 0.3', 'center', 'Color', cols(2, :), 'FontSize', 11.5, 'Visible', 'off');
txt(ax{3}, 6.5, 252, '\mu = 0.8', 'center', 'Color', cols(1, :), 'FontSize', 11.5);
txt(ax{3}, 5.9, 90, '\mu = 0.3', 'center', 'Color', cols(2, :), 'FontSize', 11.5);
% peaks
txt(ax{1}, pk(1, 1), 7.9, lab.peakF, 'center'); txt(ax{1}, pk(2, 1) + 0.5, 3.35, lab.peakF, 'left');
txt(ax{3}, pk(1, 2) + 0.15, 268, lab.peakT, 'left'); txt(ax{3}, pk(2, 2) + 0.12, 62, lab.peakT, 'center');
txt(ax{2}, 7.95, 17.6, lab.clamp, 'left', 'BackgroundColor', [0.86 0.86 0.86], 'Margin', 1);
ylabel(ax{1}, lab.yF); ylabel(ax{2}, lab.yArm); xlabel(ax{3}, lab.xlab);
yyaxis(ax{3}, 'left'); ylabel(ax{3}, lab.yTz); ax{3}.YAxis(1).Color = 'k';
yyaxis(ax{3}, 'right'); ylim(ax{3}, [0 300] / p.nst); yticks(ax{3}, 0:3:18); ylabel(ax{3}, lab.yTr); ax{3}.YAxis(2).Color = 'k';
yyaxis(ax{3}, 'left');
% headings and equations
head(bg, 0.35, H - 0.45, ['(a)  ' lab.head1]);
head(bg, 0.35, 14.15, ['(b)  ' lab.head2]);
eqn(bg, 8, 13.05, '$t_p = t_0 - \mathrm{sgn}(\alpha)\,\displaystyle\frac{t_0\,C_\alpha \tan\alpha}{3\mu F_z}$', 13);
eqn(bg, 15.2, 13.05, '(2.12)', 12);
head(bg, 0.35, 7.25, ['(c)  ' lab.head3]);
eqn(bg, 4.6, 6.4, '$T_z = F_y\,(e_c + t_p)$\quad (2.11)', 13);
eqn(bg, 11.6, 6.4, '$T_r = T_z / n_{st}$\quad (2.13)', 13);
save300(fig, file);
end

%% ------------------------------------------------------------------ figure: contact patch, Eq. (2.11)
function figGeometry(lab, file)
W = 14; H = 9.9;
[fig, bg] = canvas(W, H);
ax = axes(fig, 'Units', 'centimeters', 'Position', [0.1 2.3 13.8 7.51]); hold(ax, 'on'); axis(ax, 'off');
set(ax, 'XLim', [-205 205], 'YLim', [-109 114]);
red = [0.62 0.02 0.04];
a = 78; b = 52; k = 0.32; alf = deg2rad(18); ec = 112; tp = 36;
S = tan(alf) * a / (1.5 * k);       % deflection line in the adhesion region is parallel to v
% footprint
rr = roundrect(-a, a, -b, b, 30); fill(ax, rr(:, 1), rr(:, 2), [0.95 0.95 0.95], 'EdgeColor', [0.3 0.3 0.3], 'LineWidth', 1);
xn = linspace(-1, 1, 400); q = min(1.5 * k * (1 - xn), 0.75 * (1 - xn .^ 2)); xt = 2 * k - 1;
sl = xn <= xt; ad = xn >= xt;
fill(ax, [a * xn(ad) a xt * a], [S * q(ad) 0 0], [0.82 0.88 0.97], 'EdgeColor', 'none');
fill(ax, [a * xn(sl) xt * a -a], [S * q(sl) 0 0], [0.96 0.78 0.60], 'EdgeColor', 'none');
for c = -140:6:60                                    % hatch the sliding part
    xx = linspace(-a, xt * a, 120); yy = xx - c; qq = S * min(1.5 * k * (1 - xx / a), 0.75 * (1 - (xx / a) .^ 2));
    yy(yy < 0 | yy > qq) = NaN; plot(ax, xx, yy, '-', 'Color', [0.55 0.30 0.08], 'LineWidth', 0.5);
end
plot(ax, a * xn, S * q, 'k-', 'LineWidth', 1.6);
plot(ax, [-122 146], [0 0], '-.', 'Color', [0.35 0.35 0.35], 'LineWidth', 0.8);
txt(ax, -125, 0, lab.plane, 'right', 'Color', [0.3 0.3 0.3]);
txt(ax, -90, 40, lab.sli, 'right'); line_(ax, [-88 -58], [39 11]);
txt(ax, 88, 46, lab.adh, 'left'); line_(ax, [86 40], [45 8]);
% lateral force
arrow_(ax, [-tp 0], [-tp 80], 5.0, 9, 4.6, red);
math_(ax, -tp + 8, 74, '$F_y$', 15, red, 'left');
% velocity and slip angle
arrow_(ax, [0 0], [94 * cos(alf), -94 * sin(alf)], 1.7, 8, 3.4, [0.05 0.05 0.05]);
th = linspace(0, -alf, 30); plot(ax, 62 * cos(th), 62 * sin(th), 'k-', 'LineWidth', 0.9);
math_(ax, 68, -9, '$\alpha$', 13, 'k', 'left'); math_(ax, 96, -30, '$v$', 13, 'k', 'left');
% steering axis point and aligning torque (clockwise)
plot(ax, ec, 0, 'o', 'MarkerSize', 13, 'MarkerFaceColor', 'w', 'Color', red, 'LineWidth', 1.5);
plot(ax, ec + [-5 5], [0 0], '-', ec * [1 1], [-5 5], '-', 'Color', red, 'LineWidth', 1.2);
plot(ax, 0, 0, 'o', 'MarkerSize', 7, 'MarkerFaceColor', 'k', 'Color', 'k');
math_(ax, ec - 4, 13, '$A$', 14, red, 'right'); math_(ax, 4, 10, '$P$', 14, 'k', 'left');
th = linspace(deg2rad(75), deg2rad(-62), 60); xa = ec + 26 * cos(th); ya = 26 * sin(th);
plot(ax, xa, ya, '-', 'Color', red, 'LineWidth', 2.2); arrow_(ax, [xa(end - 4) ya(end - 4)], [xa(end) - 3 ya(end) - 1.6], 0.1, 8, 3.6, red);
math_(ax, ec + 31, 18, '$T_z$', 15, red, 'left');
% travel direction
arrow_(ax, [130 86], [196 86], 2.6, 11, 5, [0.1 0.1 0.1]); txt(ax, 163, 101, lab.travel, 'center');
% dimensions
ext = @(x, y0, y1, s) plot(ax, [x x], [y0 y1], s, 'Color', [0.2 0.2 0.2], 'LineWidth', 0.7);
ext(-tp, -2, -103, ':'); ext(0, -8, -80, '-'); ext(ec, -9, -103, '-');
dim_(ax, -tp, 0, -73, true); math_(ax, -tp + 18, -64, '$t_p$', 14, 'k', 'center');
dim_(ax, 0, ec, -73, false); math_(ax, ec / 2, -64, '$e_c$', 14, 'k', 'center');
dim_(ax, -tp, ec, -98, false); math_(ax, (ec - tp) / 2, -89, '$e_c + t_p$', 14, 'k', 'center');
eqn(bg, 7.2, 1.55, '$T_z = F_y\,(e_c + t_p)$', 16); eqn(bg, 13.2, 1.55, '(2.11)', 12);
txt(bg, 0.25, 0.62, lab.keyA, 'left', 'FontSize', 10); txt(bg, 0.25, 0.18, lab.keyP, 'left', 'FontSize', 10);
save300(fig, file);
end

%% ------------------------------------------------------------------ figure: steering gear, Eq. (2.13)
function figGear(lab, p, file)
H = 12.0;
[fig, bg] = canvas(16, H);
ax = axes(fig, 'Units', 'centimeters', 'Position', [0 3.0 16 8.2]); hold(ax, 'on'); axis(ax, 'off');
set(ax, 'XLim', [0 160], 'YLim', [0 82]);
red = [0.62 0.02 0.04]; blk = [0.08 0.08 0.08];
% wheel seen from above, steered by delta
A = [44 51]; d = deg2rad(14); R = [cos(d) -sin(d); sin(d) cos(d)];
w = roundrect(-21, 15, -8.5, 8.5, 5); w = (R * w')' + A;
fill(ax, w(:, 1), w(:, 2), [0.27 0.27 0.29], 'EdgeColor', 'k', 'LineWidth', 1);
for s = -17:4:11
    g = (R * [s -8.2; s + 2 8.2]')' + A; plot(ax, g(:, 1), g(:, 2), '-', 'Color', [0.55 0.55 0.57], 'LineWidth', 0.8);
end
plot(ax, A(1) + [-30 28], A(2) * [1 1], '-.', 'Color', [0.4 0.4 0.4], 'LineWidth', 0.7);
h = (R * [-26 0; 24 0]')' + A; plot(ax, h(:, 1), h(:, 2), '--', 'Color', [0.25 0.25 0.25], 'LineWidth', 0.8);
% steering arm, tie rod, rack, pinion
E = (R * [-12; -19])' + A;
plot(ax, [A(1) E(1)], [A(2) E(2)], '-', 'Color', [0.45 0.46 0.50], 'LineWidth', 5);
xr = 66; plot(ax, [E(1) xr], [E(2) 22], '-', 'Color', [0.45 0.46 0.50], 'LineWidth', 3);
fill(ax, xr + [-3 3 3 -3], [2 2 25 25], [0.80 0.80 0.82], 'EdgeColor', 'k', 'LineWidth', 0.9);
for yy = 3.2:2.6:21
    fill(ax, xr + [3 5 5 3], yy + [0 0.5 1.4 1.9], [0.80 0.80 0.82], 'EdgeColor', 'k', 'LineWidth', 0.6);
end
C = [xr + 13.4, 12]; rp = 8.6; n = 16; th = [];  rr = [];
for i = 0:n - 1
    t = 2 * pi * (i + [0 0.18 0.5 0.68]) / n; th = [th t]; rr = [rr rp - 1.9, rp, rp, rp - 1.9]; %#ok<AGROW>
end
fill(ax, C(1) + rr .* cos(th), C(2) + rr .* sin(th), [0.88 0.88 0.90], 'EdgeColor', 'k', 'LineWidth', 0.9);
pin = @(q) plot(ax, q(1), q(2), 'o', 'MarkerSize', 7, 'MarkerFaceColor', 'w', 'Color', 'k', 'LineWidth', 1.2);
pin(E); pin([xr 22]);
plot(ax, A(1), A(2), 'o', 'MarkerSize', 11, 'MarkerFaceColor', 'w', 'Color', red, 'LineWidth', 1.5);
plot(ax, C(1), C(2), 'o', 'MarkerSize', 11, 'MarkerFaceColor', [0.35 0.35 0.38], 'Color', 'k', 'LineWidth', 1.2);
math_(ax, A(1) + 3.2, A(2) - 5, '$A$', 13, red, 'left'); set(findobj(ax, 'Type', 'text', 'String', '$A$'), 'BackgroundColor', 'w', 'Margin', 1);
% wheel side: delta_f (ccw) and T_z (cw)
th = linspace(0, d, 20); plot(ax, A(1) + 22 * cos(th), A(2) + 22 * sin(th), 'k-', 'LineWidth', 1);
arrow_(ax, A + 22 * [cos(d * 0.6) sin(d * 0.6)], A + 22 * [cos(d) sin(d)], 0.05, 2.4, 1.0, blk);
math_(ax, A(1) + 25, A(2) + 3.4, '$\delta_f$', 14, 'k', 'left');
th = linspace(deg2rad(128), deg2rad(52), 40); q = A + 17 * [cos(th') sin(th')];
plot(ax, q(:, 1), q(:, 2), '-', 'Color', red, 'LineWidth', 2.4); arrow_(ax, q(end - 3, :), q(end, :) + [1 -0.8], 0.05, 3.6, 1.7, red);
math_(ax, A(1) - 5, A(2) + 21, '$T_z = F_{yf}\,(e_c + t_p)$', 13.5, red, 'center');
% shaft side: theta2 (ccw) and T_r (cw)
th = linspace(deg2rad(-55), deg2rad(50), 40); q = C + 12.5 * [cos(th') sin(th')];
plot(ax, q(:, 1), q(:, 2), 'k-', 'LineWidth', 1.2); arrow_(ax, q(end - 3, :), q(end, :) + [-0.7 0.7], 0.05, 3.0, 1.3, blk);
math_(ax, C(1) + 14, C(2) + 8.5, '$\theta_2$', 14, 'k', 'left');
th = linspace(deg2rad(116), deg2rad(56), 40); q = C + 17 * [cos(th') sin(th')];
plot(ax, q(:, 1), q(:, 2), '-', 'Color', red, 'LineWidth', 2.4); arrow_(ax, q(end - 3, :), q(end, :) + [1 -0.45], 0.05, 3.6, 1.7, red);
math_(ax, C(1) + 1, C(2) + 22, '$T_r$', 15, red, 'center');
% names
txt(ax, 20, 78, lab.atWheel, 'left', 'FontWeight', 'bold', 'FontSize', 11.5);
txt(ax, 108, 78, lab.atShaft, 'left', 'FontWeight', 'bold', 'FontSize', 11.5);
txt(ax, 2, 66, lab.wheel1, 'left'); txt(ax, 2, 61.5, lab.wheel2, 'left'); line_(ax, [14 25], [58.5 51]);
txt(ax, 2, 31, lab.arm, 'left'); line_(ax, [19 38.5], [31.5 35]);
txt(ax, 2, 19, lab.rod, 'left'); line_(ax, [18 50], [19.5 26]);
txt(ax, 38, 6, lab.rack, 'left'); line_(ax, [55 63], [6.5 8]);
txt(ax, 102, 4, lab.pinion, 'left'); line_(ax, [101 85], [4.5 7]);
txt(ax, 102, 12.5, lab.shaft, 'left'); line_(ax, [101 82], [12.5 12.2]);
math_(ax, 122, 55, '$\delta_f = \theta_2 / n_{st}$\quad (2.4)', 13, 'k', 'center');
txt(ax, 122, 46, fmt(lab.ratio, p.nst), 'center', 'FontSize', 10);
arrow_(ax, [124 31], [150 31], 0.9, 4, 2, blk); txt(ax, 137, 35, lab.forward, 'center', 'FontSize', 10);
txt(bg, 8, 2.65, lab.power, 'center', 'FontSize', 11);
eqn(bg, 3.6, 1.25, '$T_r\,\dot\theta_2 = T_z\,\dot\delta_f$', 14);
eqn(bg, 6.35, 1.25, '$\Rightarrow$', 14);
eqn(bg, 10.9, 1.25, '$T_r = \displaystyle\frac{T_z}{n_{st}} = \frac{F_{yf}\,(e_c + t_p)}{n_{st}}$', 15);
eqn(bg, 15.2, 1.25, '(2.13)', 12);
save300(fig, file);
end

%% ------------------------------------------------------------------ drawing helpers
function s = fmt(f, varargin)
s = sprintf(strrep(f, '\', '\\'), varargin{:});
end
function [fig, bg] = canvas(W, H)
fig = figure('Visible', 'off', 'Color', 'w', 'Units', 'centimeters', 'Position', [0.5 0.5 W H]);
bg = axes(fig, 'Units', 'centimeters', 'Position', [0 0 W H]); hold(bg, 'on'); axis(bg, 'off');
set(bg, 'XLim', [0 W], 'YLim', [0 H]);
plot(bg, [0.02 W - 0.02], [0.02 H - 0.02], '.', 'Color', 'w', 'MarkerSize', 1);
end
function save300(fig, file)
exportgraphics(fig, file, 'Resolution', 300, 'BackgroundColor', 'white'); close(fig); fprintf('wrote %s\n', file);
end
function h = txt(ax, x, y, s, ha, varargin)
h = text(ax, x, y, s, 'FontName', 'Times New Roman', 'FontSize', 10.5, 'HorizontalAlignment', ha, 'Interpreter', 'tex', varargin{:});
end
function head(ax, x, y, s)
txt(ax, x, y, s, 'left', 'FontWeight', 'bold', 'FontSize', 12);
end
function eqn(ax, x, y, s, fs)
text(ax, x, y, s, 'Interpreter', 'latex', 'FontSize', fs, 'HorizontalAlignment', 'center');
end
function math_(ax, x, y, s, fs, col, ha)
text(ax, x, y, s, 'Interpreter', 'latex', 'FontSize', fs, 'Color', col, 'HorizontalAlignment', ha);
end
function line_(ax, x, y)
plot(ax, x, y, '-', 'Color', [0.15 0.15 0.15], 'LineWidth', 0.6);
end
function arrow_(ax, p0, p1, lw, hl, hw, col)
u = (p1 - p0) / norm(p1 - p0); n = [-u(2) u(1)]; base = p1 - hl * u;
if lw >= 1.5, plot(ax, [p0(1) base(1)], [p0(2) base(2)], '-', 'Color', col, 'LineWidth', lw);
else, plot(ax, [p0(1) base(1)], [p0(2) base(2)], '-', 'Color', col, 'LineWidth', max(lw, 0.8)); end
t = [p1; base + hw * n; base - hw * n]; fill(ax, t(:, 1), t(:, 2), col, 'EdgeColor', col, 'LineWidth', 0.3);
end
function dim_(ax, x0, x1, y, outside)
k = [0.08 0.08 0.08];
if outside
    plot(ax, [x0 x1], [y y], '-', 'Color', k, 'LineWidth', 0.9);
    arrow_(ax, [x0 - 16 y], [x0 y], 0.9, 6, 2.4, k); arrow_(ax, [x1 + 16 y], [x1 y], 0.9, 6, 2.4, k);
else
    m = (x0 + x1) / 2; arrow_(ax, [m y], [x0 y], 0.9, 6, 2.4, k); arrow_(ax, [m y], [x1 y], 0.9, 6, 2.4, k);
end
end
function q = roundrect(x0, x1, y0, y1, r)
c = [x1 - r y1 - r 0; x0 + r y1 - r 90; x0 + r y0 + r 180; x1 - r y0 + r 270]; q = [];
for i = 1:4
    t = deg2rad(c(i, 3) + linspace(0, 90, 20))'; q = [q; c(i, 1) + r * cos(t), c(i, 2) + r * sin(t)]; %#ok<AGROW>
end
end

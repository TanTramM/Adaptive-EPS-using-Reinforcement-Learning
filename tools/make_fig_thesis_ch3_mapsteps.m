% Figure 3.3 of thesis chapter 3 (ch3_mix): how the assist map of the Map controller is built at 60 km/h.
%   Hinh_3_3_Map_60.png : dry-road calibration points (T_ref, T_r - T_ref) as dots, the map after the dead zone,
%                         the slope limit K_max and the hold above the last point as a solid line, and the
%                         shortfall between the points and the map shaded.
% Everything is computed with the functions of the Map controller (calibrate_map, map_table, map_eval) from
% Model/shared/data/*.json. Vietnamese labels are read from make_fig_thesis_ch3_labels.json (this file stays ASCII).
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_ch3_mapsteps.m')"

repoDir  = fileparts(fileparts(mfilename('fullpath')));
modelDir = fullfile(repoDir, 'Model');
dataDir  = fullfile(modelDir, 'shared', 'data');
outDir   = fullfile(repoDir, 'Documents', 'Thesis', 'figures');
addpath(fullfile(modelDir, 'shared')); setup_paths;
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_ch3_labels.json'), 'Encoding', 'UTF-8'));

J   = jsondecode(fileread(fullfile(dataDir, 'map.json'), 'Encoding', 'UTF-8'));
d   = J.design;
Cal = calibrate_map(false);
vA  = 60;
iv  = find(Cal.v_kmh == vA);
M   = map_table(Cal, iv, d.Kmax, d.Ts0);
tsC = Cal.Ts{iv}(:); taC = Cal.Ta{iv}(:);
tsG = linspace(0, 3.4, 3401)';
mG  = map_eval(M, tsG);

set(groot, 'defaultAxesFontSize', 12, 'defaultLegendFontSize', 10);
fig = figure('Visible', 'off', 'Position', [100 100 640 470]);
ax = axes(fig); hold(ax, 'on'); grid(ax, 'on'); box(ax, 'on');
yTop = 8;
patch(ax, [0 d.Ts0 d.Ts0 0], [0 0 yTop yTop], [0.88 0.88 0.88], 'EdgeColor', 'none', 'HandleVisibility', 'off');
mC = map_eval(M, tsC);
hS = fill(ax, [tsC; flipud(tsC)], [taC; flipud(mC)], [1.00 0.80 0.60], 'EdgeColor', 'none', 'DisplayName', lab.shortfall);
hC = plot(ax, tsC(1:4:end), taC(1:4:end), 'o', 'Color', [0.10 0.10 0.10], 'MarkerSize', 4, 'MarkerFaceColor', [0.10 0.10 0.10], 'DisplayName', lab.legend_cal_pts);
hM = plot(ax, tsG, mG, '-', 'Color', [0.00 0.30 0.70], 'LineWidth', 2.0, 'DisplayName', lab.legend_map_line);
text(ax, d.Ts0 / 2, 5.6, lab.dead_zone, 'Rotation', 90, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle', 'FontSize', 10, 'Color', [0.35 0.35 0.35]);
% label the slope-limited segment at its middle
lim = abs(gradient(mG, tsG) - d.Kmax) < 1e-3 & tsG > d.Ts0;
xs = tsG(lim); xm = xs(round(numel(xs) / 2)); ym = map_eval(M, xm);
text(ax, xm + 0.06, ym - 0.15, sprintf('%s%.2f', lab.slope_label, d.Kmax), 'HorizontalAlignment', 'left', 'VerticalAlignment', 'top', 'FontSize', 10.5, 'Color', [0.00 0.30 0.70]);
xlabel(ax, lab.ts_xlabel_abs); ylabel(ax, lab.ta_ylabel);
xlim(ax, [0 3.4]); ylim(ax, [0 yTop]);
legend(ax, [hC hM hS], 'Location', 'northwest');
exportgraphics(fig, fullfile(outDir, 'Hinh_3_3_Map_60.png'), 'Resolution', 200);
close(fig);
fprintf('v = %d km/h: last point T_s = %.3f, T_a,cal = %.3f, map = %.3f; slope-limited T_s %.3f-%.3f\n', vA, tsC(end), taC(end), map_eval(M, tsC(end)), min(xs), max(xs));

% Thesis Figure 2.5: what the lead and the lag stage do to a command, shown in the time domain for a reader without control background.
% Time constants are those of the selected Map design (Model/shared/data/map.json); both stages use Tustin at the controller period, as in
% the closed-loop models. The inputs (a ramp that is then held, a 10 Hz sine, added noise) are illustrative, not a vehicle simulation.
% Vietnamese labels are read from make_fig_thesis_ch2_leadlag_labels.json so that this file stays ASCII.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_ch2_leadlag.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_ch2_leadlag_labels.json'), 'Encoding', 'UTF-8'));
map = jsondecode(fileread(fullfile(repoDir, 'Model', 'shared', 'data', 'map.json'), 'Encoding', 'UTF-8'));
d = map.design;
Ts = d.Ts_ctrl;
lead = [1 / d.lead.z, 1 / d.lead.p];          % [tau_in, tau_out]
lag = [1 / d.lag.z1, 1 / d.lag.p1];

t = (0:Ts:0.7)';
u = min(max((t - 0.1) / 0.2, 0), 1);          % rises between 0.1 s and 0.3 s, then holds
rng(1);
un = u + 0.004 * randn(size(u));

stage = @(x, tau) filter([2 * tau(1) / Ts + 1, 1 - 2 * tau(1) / Ts], [2 * tau(2) / Ts + 1, 1 - 2 * tau(2) / Ts], x);
yLead = stage(u, lead);
yLag = stage(u, lag);
yBoth = stage(yLead, lag);
nLead = stage(un, lead);
nBoth = stage(nLead, lag);

% fast case: 10 Hz sine, the last 0.25 s of a 1 s run (start-up transient over)
ts = (0:Ts:1)';
us = sin(2 * pi * 10 * ts);
ys = stage(stage(us, lead), lag);
keep = ts >= 0.75;

cIn = [0 0 0]; cLead = [0.85 0.33 0.10]; cLag = [0.00 0.45 0.74]; cBoth = [0.20 0.55 0.15];
fig = figure('Visible', 'off', 'Color', 'w', 'Units', 'centimeters', 'Position', [2 2 14 17.5]);
tl = tiledlayout(fig, 3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');

ax = nexttile(tl); hold(ax, 'on'); box(ax, 'on'); grid(ax, 'on');
plot(ax, t, u, '-', 'Color', cIn, 'LineWidth', 1.6);
plot(ax, t, yLead, '--', 'Color', cLead, 'LineWidth', 1.6);
plot(ax, t, yLag, '-.', 'Color', cLag, 'LineWidth', 1.6);
plot(ax, t, yBoth, '-', 'Color', cBoth, 'LineWidth', 1.6);
title(ax, lab.title_a, 'FontWeight', 'normal');
ylabel(ax, lab.ylab); xlim(ax, [0 0.7]); ylim(ax, [-0.08 1.28]);
legend(ax, {lab.in, lab.lead, lab.lag, lab.both}, 'Location', 'southeast', 'Box', 'on');
set(ax, 'FontName', 'Times New Roman', 'FontSize', 11);

ax = nexttile(tl); hold(ax, 'on'); box(ax, 'on'); grid(ax, 'on');
plot(ax, ts(keep) - 0.75, us(keep), '-', 'Color', cIn, 'LineWidth', 1.6);
plot(ax, ts(keep) - 0.75, ys(keep), '-', 'Color', cBoth, 'LineWidth', 1.6);
title(ax, lab.title_b, 'FontWeight', 'normal');
ylabel(ax, lab.ylab_b); xlim(ax, [0 0.25]); ylim(ax, [-1.5 2.4]);
legend(ax, {lab.in, lab.both}, 'Location', 'northeast', 'Box', 'on', 'NumColumns', 2);
set(ax, 'FontName', 'Times New Roman', 'FontSize', 11);

ax = nexttile(tl); hold(ax, 'on'); box(ax, 'on'); grid(ax, 'on');
h1 = plot(ax, t, nLead, '-', 'Color', cLead, 'LineWidth', 0.8);
h2 = plot(ax, t, nBoth, '-', 'Color', cBoth, 'LineWidth', 1.0);
h3 = plot(ax, t, un, '-', 'Color', cIn, 'LineWidth', 0.9);
title(ax, lab.title_c, 'FontWeight', 'normal');
ylabel(ax, lab.ylab); xlabel(ax, lab.xlab); xlim(ax, [0 0.7]); ylim(ax, [-0.08 1.28]);
legend(ax, [h3 h1 h2], {lab.in, lab.lead, lab.both}, 'Location', 'southeast', 'Box', 'on');
set(ax, 'FontName', 'Times New Roman', 'FontSize', 11);

outFile = fullfile(repoDir, 'Documents', 'Thesis', 'viet', 'draft', 'ch2', 'Hinh_2_5_LeadLag.png');
exportgraphics(fig, outFile, 'Resolution', 300);

% numbers quoted in the text of Section 2.6.2
G = @(tau, f) (1 + 1i * 2 * pi * f * tau(1)) ./ (1 + 1i * 2 * pi * f * tau(2));
for f = [0.5 1 2 10]
    H = G(lead, f) * G(lag, f);
    fprintf('f = %5.1f Hz : gain %.3f, phase %.1f deg\n', f, abs(H), rad2deg(angle(H)));
end
fprintf('slow-signal delay %.1f ms\n', 1000 * ((lag(2) - lag(1)) - (lead(1) - lead(2))));
fprintf('fast-change gain: lead %.1f, lag %.2f, both %.1f\n', lead(1) / lead(2), lag(1) / lag(2), lead(1) / lead(2) * lag(1) / lag(2));
fprintf('noise std: in %.4f, lead %.4f, both %.4f\n', std(un - u), std(nLead - yLead), std(nBoth - yBoth));
fprintf('saved %s\n', outFile);

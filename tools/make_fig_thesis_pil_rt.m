% Figures of the real-time part of thesis section 5.2 (controller on the STM32F411 with its own 1 kHz timer).
%   Hinh_PIL_NhipThoiGianThuc.png : one exchange between the PC (1 ms steps) and the chip (1 kHz timer): where the delay comes from
%                                   (schematic; the phase between the two clocks differs from run to run)
%   Hinh_PIL_TreVong.png          : MIL, MapPID, STEADY: assist torque T_a for a loop delay of 0, 3 and 10 ms
% Signals of the second figure: run_pil_sweep (tags base, dact3, dact10) in <workDir>/sweep_sig; the part that is drawn is kept in
% PIL/results/sweep/PIL_sweep_zoom_MapPID_STEADY_s99999.csv, which is read when the signals are not there.
% Vietnamese labels come from the UTF-8 file make_fig_thesis_pil_rt_labels.json so that this file stays ASCII.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_pil_rt.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
outDir  = fullfile(repoDir, 'Documents', 'Thesis', 'figures');
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_pil_rt_labels.json'), 'Encoding', 'UTF-8'));

drawTiming(lab, fullfile(outDir, 'Hinh_PIL_NhipThoiGianThuc.png'));
drawDelay(lab, repoDir, 'D:\tmp\pil_rt\sweep_sig', fullfile(outDir, 'Hinh_PIL_TreVong.png'));
disp('make_fig_thesis_pil_rt: done');

%% ------------------------------------------------------------------------------------------------ timing of one exchange
function drawTiming(lab, outFile)
    H = 5.8; W = 16;
    fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 W H], 'Color', 'w');
    ax = axes(fig, 'Units', 'normalized', 'Position', [0 0 1 1]);
    hold(ax, 'on'); xlim(ax, [0 W]); ylim(ax, [0 H]); axis(ax, 'off');
    fn = 'Times New Roman'; fs = 10;
    x0 = 3.3; u = 2.80;                  % position of PC step k, centimetres per millisecond
    yp = 4.15; yc = 1.45; phase = 0.45;  % chip ticks are 0.45 ms after the PC steps in this drawing
    X = @(ms) x0 + u * ms;

    t_ = @(x, y, s, h, v) text(ax, x, y, s, 'HorizontalAlignment', h, 'VerticalAlignment', v, 'FontName', fn, 'FontSize', fs, 'Interpreter', 'tex');
    % the two time lines
    arrow(ax, [X(-0.35) yp; X(4.35) yp]); arrow(ax, [X(-0.35) yc; X(4.35) yc]);
    t_(0.15, yp + 0.18, lab.pc, 'left', 'middle'); t_(0.15, yp - 0.25, lab.pc_sub, 'left', 'middle');
    t_(0.15, yc + 0.18, lab.chip, 'left', 'middle'); t_(0.15, yc - 0.25, lab.chip_sub, 'left', 'middle');
    names = {'k', 'k+1', 'k+2', 'k+3', 'k+4'};
    for i = 0:4
        plot(ax, X(i) * [1 1], yp + [-0.14 0.14], 'k-', 'LineWidth', 1.1);
        t_(X(i), yp + 0.22, names{i + 1}, 'center', 'bottom');
    end
    cn = {'j', 'j+1', 'j+2', 'j+3'};
    for i = 0:3
        plot(ax, X(i + phase) * [1 1], yc + [-0.14 0.14], 'k-', 'LineWidth', 1.1);
        t_(X(i + phase), yc - 0.22, cn{i + 1}, 'center', 'top');
    end
    tArr = 1.0; tTick = 1 + phase; tBack = 2.55; tUse = 3;
    % input to the chip, wait for the next tick, computation, command back, wait for the next PC step
    arrow(ax, [X(0) yp - 0.14; X(tArr) yc]);
    t_(X(0.47) - 0.15, 2.70, lab.down, 'right', 'middle');
    plot(ax, X([tArr tTick]), [yc yc] + 0.14, 'k:', 'LineWidth', 1.4);
    t_(X((tArr + tTick) / 2), yc + 0.24, lab.wait_tick, 'center', 'bottom');
    rectangle(ax, 'Position', [X(tTick) - 0.07, yc - 0.14, 0.14, 0.28], 'FaceColor', 'k', 'EdgeColor', 'k');
    t_(X(tTick) + 0.12, yc - 0.62, lab.compute, 'left', 'top');
    arrow(ax, [X(tTick) yc + 0.14; X(tBack) yp]);
    t_(X((tTick + tBack) / 2) + 0.18, 2.70, lab.up, 'left', 'middle');
    plot(ax, X([tBack tUse]), [yp yp] - 0.14, 'k:', 'LineWidth', 1.4);
    t_(X((tBack + tUse) / 2) + 0.05, yp - 0.24, lab.wait_step, 'center', 'top');
    % effective delay
    yb = 5.12;
    arrow(ax, [X(0) yb; X(tUse) yb]); arrow(ax, [X(tUse) yb; X(0) yb]);
    plot(ax, X(0) * [1 1], [yp + 0.65 yb + 0.12], 'k-', 'LineWidth', 0.6); plot(ax, X(tUse) * [1 1], [yp + 0.65 yb + 0.12], 'k-', 'LineWidth', 0.6);
    t_(X(tUse / 2), yb + 0.10, lab.delay, 'center', 'bottom');
    t_(X(4.35), 0.30, lab.time, 'right', 'middle');
    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

function arrow(ax, p)
    plot(ax, p(:, 1), p(:, 2), 'k-', 'LineWidth', 0.9);
    d = (p(end, :) - p(end - 1, :)) / norm(p(end, :) - p(end - 1, :)); n = [-d(2) d(1)];
    L = 0.22; Wd = 0.075;
    q = [p(end, :); p(end, :) - L * d + Wd * n; p(end, :) - L * d - Wd * n];
    patch(ax, q(:, 1), q(:, 2), 'k', 'EdgeColor', 'none');
end

%% ------------------------------------------------------------------------------------------------ effect of the loop delay
function drawDelay(lab, repoDir, sigDir, outFile)
    t0 = 36; t1 = 44;
    csv = fullfile(repoDir, 'PIL', 'results', 'sweep', 'PIL_sweep_zoom_MapPID_STEADY_s99999.csv');
    if isfile(fullfile(sigDir, 'MapPID_STEADY_dact10.mat'))
        t = (0:0.001:100).';
        w = t >= t0 - 1e-9 & t <= t1 + 1e-9;
        T = table(t(w), 'VariableNames', {'t'});
        tags = {'base', 'dact3', 'dact10'}; cols = {'T_a_delay0', 'T_a_delay3ms', 'T_a_delay10ms'};
        for i = 1:3
            S = load(fullfile(sigDir, ['MapPID_STEADY_' tags{i} '.mat']));
            T.(cols{i}) = double(S.T_a(w));
        end
        writetable(T, csv);
    else
        T = readtable(csv);
    end
    fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 10], 'Color', 'w');
    tl = tiledlayout(fig, 3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
    Y = [T.T_a_delay0 T.T_a_delay3ms T.T_a_delay10ms];
    pad = 0.05 * (max(Y(:)) - min(Y(:))); yl = [min(Y(:)) - pad, max(Y(:)) + pad];
    names = {lab.d0, lab.d3, lab.d10};
    for i = 1:3
        ax = nexttile(tl); plot(ax, T.t, Y(:, i), 'k-', 'LineWidth', 0.6); grid(ax, 'on'); box(ax, 'on');
        set(ax, 'FontName', 'Helvetica', 'FontSize', 9);           % same look as the result figures of chapter 4
        xlim(ax, [t0 t1]); ylim(ax, yl);
        title(ax, names{i}, 'FontName', 'Helvetica', 'FontSize', 9, 'FontWeight', 'normal');
        ylabel(ax, lab.ta, 'FontName', 'Helvetica', 'FontSize', 9);
        if i < 3, set(ax, 'XTickLabel', []); else, xlabel(ax, lab.t, 'FontName', 'Helvetica', 'FontSize', 9); end
    end
    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

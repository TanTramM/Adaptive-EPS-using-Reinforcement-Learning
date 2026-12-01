% Figures of thesis section 5.2 for the real-time loop in which the chip runs the whole ECU software.
%   Hinh_PIL_CauTrucECU.png    : what runs on the PC and on the chip, and the two sensor streams
%   Hinh_PIL_HaiLuong.png      : timing of one command (schematic; the phase between the two clocks differs from run to run)
%   Hinh_PIL_SaiLechVongKin.png: MapPID, WEAVE, main run: applied torque of the real-time loop minus that of MIL without delay and
%                                minus that of MIL with the delays measured in that run (signals of analyze_pil_ecu)
% Vietnamese labels come from the UTF-8 file make_fig_thesis_pil_ecu_labels.json so that this file stays ASCII.
% The delay figure Hinh_PIL_TreVong.png stays with make_fig_thesis_pil_rt.m.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_pil_ecu.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
outDir  = fullfile(repoDir, 'Documents', 'Thesis', 'figures');
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_pil_ecu_labels.json'), 'Encoding', 'UTF-8'));
set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman');

drawArchitecture(lab, fullfile(outDir, 'Hinh_PIL_CauTrucECU.png'));
drawTiming(lab, fullfile(outDir, 'Hinh_PIL_HaiLuong.png'));
drawDiff(lab, repoDir, 'D:\tmp\pil_rt\mil_ecu_sig', fullfile(outDir, 'Hinh_PIL_SaiLechVongKin.png'));
disp('make_fig_thesis_pil_ecu: done');

%% ------------------------------------------------------------------------------------------------ architecture
function drawArchitecture(lab, outFile)
    H = 6.6; [fig, ax] = canvas(H);
    fs = 10; fsS = 9; grey = [0.94 0.94 0.94];

    % personal computer: the physical part of the loop
    frame(ax, 0.15, 0.20, 5.20, 6.20);
    label(ax, 2.75, 6.12, lab.pc_title, fs, 'center', 'bold');
    drawBox(ax, 0.35, 4.05, 2.30, 1.30, lab.sensors, fs, 'w');
    drawBox(ax, 0.35, 2.25, 2.30, 1.20, lab.plant, fs, 'w');
    drawBox(ax, 0.35, 0.50, 2.30, 1.20, lab.motor, fs, 'w');
    drawBox(ax, 3.65, 0.50, 1.50, 4.85, lab.serial, fs, grey);
    arrow(ax, [1.50 3.45; 1.50 4.05]);                       % plant -> sensors
    arrow(ax, [1.50 1.70; 1.50 2.25]);                       % motor -> plant
    arrow(ax, [2.65 4.95; 3.65 4.95]);
    arrow(ax, [2.65 4.45; 3.65 4.45]);
    arrow(ax, [3.65 1.10; 2.65 1.10]);

    % USB-UART bridge
    drawBox(ax, 6.05, 2.35, 1.65, 1.20, lab.bridge, 9, grey);
    arrow2(ax, [5.15 2.95; 6.05 2.95]); label(ax, 5.62, 3.17, lab.usb, 8, 'center', 'normal');

    % board and microcontroller: the software of the ECU
    frame(ax, 8.45, 0.20, 7.40, 6.20);
    label(ax, 12.15, 6.12, lab.board_title, fs, 'center', 'bold');
    label(ax, 12.15, 5.74, lab.chip_title, fs, 'center', 'normal');
    drawBox(ax, 8.65, 1.35, 1.55, 3.45, lab.latest, 9, grey);
    drawBox(ax, 11.20, 3.60, 1.85, 1.20, lab.ref, 9, grey);
    drawBox(ax, 13.50, 3.60, 2.20, 1.20, lab.ctrl, 9, grey);
    drawBox(ax, 13.50, 1.35, 2.20, 1.20, lab.limit, 9, grey);
    arrow(ax, [10.20 4.20; 11.20 4.20]); label(ax, 10.68, 4.45, lab.va, fsS, 'center', 'normal');
    arrow(ax, [13.05 4.20; 13.50 4.20]);                     % reference -> controller
    arrow(ax, [10.20 3.10; 13.80 3.10; 13.80 3.60]); label(ax, 11.85, 3.30, lab.tsv, fsS, 'center', 'normal');
    arrow(ax, [10.20 1.95; 13.50 1.95]); label(ax, 11.85, 2.15, lab.v, fsS, 'center', 'normal');
    arrow(ax, [14.20 3.60; 14.20 2.55]);                     % command -> limit
    arrow(ax, [15.50 2.55; 15.50 3.60]); label(ax, 14.85, 3.07, lab.aw, 8, 'center', 'normal');
    % streams to the chip and command back
    arrow(ax, [7.70 3.25; 8.65 3.25]);
    label(ax, 6.90, 4.50, lab.s1, fsS, 'center', 'normal');
    label(ax, 6.90, 4.05, lab.s2, fsS, 'center', 'normal');
    arrow(ax, [14.55 1.35; 14.55 0.62; 8.05 0.62; 8.05 2.60; 7.70 2.60]);
    label(ax, 11.30, 0.88, lab.cmd, fsS, 'center', 'normal');
    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

%% ------------------------------------------------------------------------------------------------ timing of one command
function drawTiming(lab, outFile)
    H = 6.2; [fig, ax] = canvas(H);
    fs = 10;
    x0 = 3.3; u = 2.80;                  % position of PC step k, centimetres per millisecond
    yp = 4.55; yc = 1.85; phase = 0.45;  % chip ticks are 0.45 ms after the PC steps in this drawing
    X = @(ms) x0 + u * ms;
    t_ = @(x, y, s, h, v) text(ax, x, y, s, 'HorizontalAlignment', h, 'VerticalAlignment', v, 'FontSize', fs, 'Interpreter', 'tex');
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
    % T_s of every step (thin lines), v and a_y of step k only (dashed); explained by the key at the bottom
    for i = 1:3
        plot(ax, X([i i + 0.85]), [yp - 0.14, yc], '-', 'Color', [0.65 0.65 0.65], 'LineWidth', 0.8);
    end
    tArr = 0.85; tTick = 1 + phase; tBack = 2.55; tUse = 3;
    arrow(ax, [X(0) yp - 0.14; X(tArr) yc]);
    plot(ax, X([0.08 0.55]), [yp - 0.14, yc], 'k--', 'LineWidth', 0.9);
    plot(ax, [0.20 0.95], [0.35 0.35], 'k-', 'LineWidth', 0.9); t_(1.10, 0.35, lab.down, 'left', 'middle');
    plot(ax, [4.40 5.15], [0.35 0.35], 'k--', 'LineWidth', 0.9); t_(5.30, 0.35, lab.esc, 'left', 'middle');
    plot(ax, X([tArr tTick]), [yc yc] + 0.14, 'k:', 'LineWidth', 1.4);
    t_(X((tArr + tTick) / 2), yc + 0.22, lab.wait_tick, 'center', 'bottom');
    rectangle(ax, 'Position', [X(tTick) - 0.07, yc - 0.14, 0.14, 0.28], 'FaceColor', 'k', 'EdgeColor', 'k');
    t_(X(tTick) + 0.12, yc - 0.62, lab.compute, 'left', 'top');
    arrow(ax, [X(tTick) yc + 0.14; X(tBack) yp]);
    t_(X(2.12), yc + 1.90, lab.up, 'right', 'middle');
    plot(ax, X([tBack tUse]), [yp yp] - 0.14, 'k:', 'LineWidth', 1.4);
    t_(X((tBack + tUse) / 2) + 0.05, yp - 0.24, lab.wait_step, 'center', 'top');
    yb = 5.52;
    arrow(ax, [X(0) yb; X(tUse) yb]); arrow(ax, [X(tUse) yb; X(0) yb]);
    plot(ax, X(0) * [1 1], [yp + 0.65 yb + 0.12], 'k-', 'LineWidth', 0.6); plot(ax, X(tUse) * [1 1], [yp + 0.65 yb + 0.12], 'k-', 'LineWidth', 0.6);
    t_(X(tUse / 2), yb + 0.10, lab.delay, 'center', 'bottom');
    t_(X(4.35), 0.30, lab.time, 'right', 'middle');
    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

%% ------------------------------------------------------------------------------------------------ real time minus MIL
function drawDiff(lab, repoDir, milDir, outFile)
    rt = load(fullfile(repoDir, 'PIL', 'results', 'rt_ecu', 'PIL_RT_MapPID_WEAVE_main_s99999.mat'));
    a = load(fullfile(milDir, 'MapPID_WEAVE_mil.mat'));
    b = load(fullfile(milDir, 'MapPID_WEAVE_main_delay.mat'));
    t = a.t;
    d = [double(rt.sig.T_a) - double(a.T_a), double(rt.sig.T_a) - double(b.T_a)];
    w = t >= 2;
    for i = 1:2
        fprintf('diff %d: rms %.4f max %.4f N.m\n', i, sqrt(mean(d(w, i).^2)), max(abs(d(w, i))));
    end
    fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 8], 'Color', 'w');
    tl = tiledlayout(fig, 2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
    yl = 1.08 * max(abs(d(w, :)), [], 'all') * [-1 1];
    names = {lab.d1, lab.d2};
    for i = 1:2
        ax = nexttile(tl); plot(ax, t(w), d(w, i), 'k-', 'LineWidth', 0.5); grid(ax, 'on'); box(ax, 'on');
        set(ax, 'FontName', 'Helvetica', 'FontSize', 9);       % same look as the result figures of chapter 4
        xlim(ax, [0 100]); ylim(ax, yl);
        title(ax, names{i}, 'FontName', 'Helvetica', 'FontSize', 9, 'FontWeight', 'normal');
        ylabel(ax, lab.dTa, 'FontName', 'Helvetica', 'FontSize', 9);
        if i < 2, set(ax, 'XTickLabel', []); else, xlabel(ax, lab.t, 'FontName', 'Helvetica', 'FontSize', 9); end
    end
    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

%% ------------------------------------------------------------------------------------------------ drawing helpers (1 data unit = 1 cm)
function [fig, ax] = canvas(H)
    fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 H], 'Color', 'w');
    ax = axes(fig, 'Units', 'normalized', 'Position', [0 0 1 1]);
    hold(ax, 'on'); xlim(ax, [0 16]); ylim(ax, [0 H]); axis(ax, 'off');
end

function frame(ax, x, y, w, h)
    rectangle(ax, 'Position', [x y w h], 'LineWidth', 1.0, 'EdgeColor', [0.35 0.35 0.35]);
end

function drawBox(ax, x, y, w, h, txt, fs, fc)
    rectangle(ax, 'Position', [x y w h], 'LineWidth', 0.9, 'EdgeColor', 'k', 'FaceColor', fc);
    text(ax, x + w / 2, y + h / 2, txt, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle', 'FontSize', fs, 'Interpreter', 'tex');
end

function label(ax, x, y, txt, fs, align, weight)
    text(ax, x, y, txt, 'HorizontalAlignment', align, 'VerticalAlignment', 'middle', 'FontSize', fs, 'FontWeight', weight, 'Interpreter', 'tex');
end

function arrow(ax, p)
    plot(ax, p(:, 1), p(:, 2), 'k-', 'LineWidth', 0.9);
    d = (p(end, :) - p(end - 1, :)) / norm(p(end, :) - p(end - 1, :)); n = [-d(2) d(1)];
    L = 0.22; W = 0.075;
    q = [p(end, :); p(end, :) - L * d + W * n; p(end, :) - L * d - W * n];
    patch(ax, q(:, 1), q(:, 2), 'k', 'EdgeColor', 'none');
end

function arrow2(ax, p)
    arrow(ax, p);
    arrow(ax, flipud(p));
end

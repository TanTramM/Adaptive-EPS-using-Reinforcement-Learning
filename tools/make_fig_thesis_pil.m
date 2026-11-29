% Figures and derived numbers of thesis section 5.2 (controllers run on the STM32F411, PIL compared with MIL), drawn in MATLAB.
%   Hinh_PIL_CauTruc.png     : architecture of the test set-up (what runs on the PC, what runs on the chip, how they are wired)
%                              (not Hinh_PIL_KienTruc.png: that name belongs to the one-step figure of make_fig_thesis_ch6_pil_arch.py)
%   Hinh_PIL_VongDuLieu.png  : data exchange in one 1 ms step
%   Hinh_PIL_SLIP.png        : SLIP, seed 99999, MapPID: assist torque T_a of PIL minus that of MIL
%   pil_5_2_numbers.csv      : numbers of the text that are not in PIL/results/*.csv (lead-lag coefficients, quantizer-flip size, spikes)
% Vietnamese labels come from the UTF-8 file make_fig_thesis_pil_labels.json so that this file stays ASCII.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_pil.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
res     = fullfile(repoDir, 'PIL', 'results');
outDir  = fullfile(repoDir, 'Documents', 'Thesis', 'figures');
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_pil_labels.json'), 'Encoding', 'UTF-8'));
set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman', ...
    'defaultAxesFontSize', 9, 'defaultLegendFontSize', 9);

drawArchitecture(lab, fullfile(outDir, 'Hinh_PIL_CauTruc.png'));
drawDataLoop(lab, fullfile(outDir, 'Hinh_PIL_VongDuLieu.png'));
drawCompare(lab, res, fullfile(outDir, 'Hinh_PIL_SLIP.png'));
writeNumbers(repoDir, res, fullfile(outDir, 'pil_5_2_numbers.csv'));
disp('make_fig_thesis_pil: done');

%% ------------------------------------------------------------------------------------------------ architecture
function drawArchitecture(lab, outFile)
    H = 7.5; [fig, ax] = canvas(H);
    fs = 10; fsSig = 9.5; grey = [0.94 0.94 0.94];

    % personal computer with the simulated part of the loop
    frame(ax, 0.15, 0.30, 6.80, 7.05);
    label(ax, 3.55, 7.08, lab.arch_pc_title, fs, 'center', 'bold');
    drawBox(ax, 0.35, 4.65, 2.70, 1.60, lab.arch_sensors, fs, 'w');
    drawBox(ax, 0.35, 2.90, 2.70, 1.25, lab.arch_plant, fs, 'w');
    drawBox(ax, 0.35, 0.85, 2.70, 1.55, lab.arch_limit, fs, 'w');
    drawBox(ax, 5.10, 0.85, 1.65, 5.40, lab.arch_serial, fs, grey);

    % one wire, one signal
    arrow(ax, [1.05 4.15; 1.05 4.65]); label(ax, 0.96, 4.40, '{\itT}_s', fsSig, 'right', 'normal');
    arrow(ax, [2.35 4.15; 2.35 4.65]); label(ax, 2.44, 4.40, '{\ita}_y', fsSig, 'left', 'normal');
    arrow(ax, [1.70 6.75; 1.70 6.25]); label(ax, 1.80, 6.53, '{\itv}', fsSig, 'left', 'normal');
    ys = [5.95 5.45 4.95]; names = {'{\itT}_{s,m}', '{\itv}_m', '{\ita}_{y,m}'};
    for i = 1:3
        arrow(ax, [3.05 ys(i); 5.10 ys(i)]); label(ax, 4.05, ys(i) + 0.24, names{i}, fsSig, 'center', 'normal');
    end
    arrow(ax, [5.10 1.95; 3.05 1.95]); label(ax, 4.05, 2.24, '{\itT}_{a,cmd}', fsSig, 'center', 'normal');
    arrow(ax, [3.05 1.25; 5.10 1.25]); label(ax, 4.05, 1.54, '{\itT}_{a,lim}', fsSig, 'center', 'normal');
    arrow(ax, [1.70 2.40; 1.70 2.90]); label(ax, 1.80, 2.65, '{\itT}_a', fsSig, 'left', 'normal');

    % USB-UART bridge
    drawBox(ax, 7.55, 3.20, 2.10, 1.40, lab.arch_bridge, fs, grey);
    arrow2(ax, [6.75 3.90; 7.55 3.90]); label(ax, 7.24, 4.14, lab.arch_usb, 8.5, 'center', 'normal');

    % board and microcontroller
    frame(ax, 11.45, 0.30, 4.45, 7.05);
    label(ax, 13.67, 7.08, lab.arch_board_title, fs, 'center', 'bold');
    frame(ax, 11.60, 2.30, 4.15, 4.35);
    label(ax, 13.67, 6.10, lab.arch_chip_title, fs, 'center', 'normal');
    drawBox(ax, 11.75, 3.05, 1.40, 1.70, lab.arch_uart, 9, grey);
    drawBox(ax, 13.65, 2.75, 1.95, 2.35, lab.arch_ctrl, fs, grey);
    arrow2(ax, [13.15 3.90; 13.65 3.90]);
    arrow(ax, [9.65 4.30; 11.75 4.30]); label(ax, 10.55, 4.53, lab.arch_tx, 8.5, 'center', 'normal');
    arrow(ax, [11.75 3.50; 9.65 3.50]); label(ax, 10.55, 3.24, lab.arch_rx, 8.5, 'center', 'normal');
    drawBox(ax, 12.50, 0.60, 2.30, 0.90, lab.arch_stlink, fs, 'w');
    arrow2(ax, [6.95 1.05; 12.50 1.05]); label(ax, 9.20, 1.31, lab.arch_power, 9, 'center', 'normal');

    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

%% ------------------------------------------------------------------------------------------------ data loop
function drawDataLoop(lab, outFile)
    H = 7.4; [fig, ax] = canvas(H);
    fs = 10; grey = [0.94 0.94 0.94]; yLink = 2.65;
    plot(ax, [0.15 15.85], [yLink yLink], '--', 'Color', [0.45 0.45 0.45], 'LineWidth', 0.8);
    text(ax, 8.0, yLink, lab.loop_link, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle', 'FontSize', 9, ...
        'FontAngle', 'italic', 'BackgroundColor', 'w', 'Margin', 3);
    label(ax, 0.30, 7.10, lab.loop_pc, fs, 'left', 'bold');
    label(ax, 8.00, 2.13, lab.loop_chip, fs, 'center', 'bold');

    drawBox(ax, 0.30, 4.65, 5.20, 2.10, lab.loop_1, fs, 'w');
    drawBox(ax, 10.50, 4.65, 5.20, 2.10, lab.loop_5, fs, 'w');
    drawBox(ax, 3.90, 0.15, 8.20, 1.65, lab.loop_3, fs, grey);

    arrow(ax, [1.20 4.65; 1.20 0.98; 3.90 0.98]);          % PC -> chip
    label(ax, 1.40, 4.43, lab.loop_2, 9.5, 'left', 'normal', 'top');
    arrow(ax, [12.10 0.98; 14.80 0.98; 14.80 4.65]);       % chip -> PC
    label(ax, 14.60, 4.43, lab.loop_4, 9.5, 'right', 'normal', 'top');
    arrow(ax, [10.50 5.70; 5.50 5.70]);                    % next step
    label(ax, 8.00, 6.18, lab.loop_next, 9.5, 'center', 'normal');

    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

%% ------------------------------------------------------------------------------------------------ PIL minus MIL in SLIP
function drawCompare(lab, res, outFile)
    shade = [0.85 0.85 0.85];
    a = readtable(fullfile(res, 'ssw_mil', 'MapPID_SLIP_sig_s99999.csv'));
    b = readtable(fullfile(res, 'ssw_pil', 'MapPID_PIL_SLIP_sig_s99999.csv'));
    d = b.T_a - a.T_a;
    fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 6], 'Color', 'w');
    ax = axes(fig); hold(ax, 'on'); grid(ax, 'on'); box(ax, 'on');
    set(ax, 'FontName', 'Helvetica', 'FontSize', 9);       % same look as the result figures of chapter 4
    yl = 1.1 * max(abs(d)) * [-1 1];
    shadeMu(ax, a, yl, shade);
    plot(ax, a.t, d, 'k-', 'LineWidth', 0.6);
    xlim(ax, [0 100]); ylim(ax, yl); set(ax, 'Layer', 'top');
    ylabel(ax, lab.dTa_ylabel, 'FontName', 'Helvetica', 'FontSize', 9);
    xlabel(ax, lab.t_xlabel, 'FontName', 'Helvetica', 'FontSize', 9);
    exportgraphics(fig, outFile, 'Resolution', 300); close(fig);
end

%% ------------------------------------------------------------------------------------------------ numbers quoted in the text
function writeNumbers(repoDir, res, outFile)
    ctrls = {'Map', 'PID', 'MapPID'};
    hdr = fileread(fullfile(repoDir, 'PIL', 'c', 'ctrl_params.h'));
    num = parseArr(hdr, 'MAP_H_NUM'); den = parseArr(hdr, 'MAP_H_DEN');
    N = {'leadlag_b0', num(1); 'leadlag_b1', num(2); 'leadlag_b2', num(3); 'leadlag_bsum', sum(num); ...
         'leadlag_tau_slow_ms', -1 / log(max(abs(roots(den))))};
    tauM = 1.592e-3; Ts = 1e-3; dq = 0.01;     % motor time constant (3.9), control period, quantization step of T_s (Table 3.1)
    fm = 1 - exp(-Ts / tauM);
    kx = parseArr(hdr, 'MAP_KX'); ky = parseArr(hdr, 'MAP_KY'); rs = parseArr(hdr, 'MAP_ROW_START');
    kmax = 0;
    for i = 1:numel(rs) - 1
        j = rs(i) + 1:rs(i + 1); kmax = max(kmax, max(diff(ky(j)) ./ diff(kx(j))));
    end
    g0 = [num(1) * kmax, parseDef(hdr, 'PID_KP') + parseDef(hdr, 'PID_C3'), ...
          num(1) * kmax + parseDef(hdr, 'MAPPID_KP') + parseDef(hdr, 'MAPPID_C3')];
    jump = dq * g0 * fm;
    for q = 1:3
        N(end + 1, :) = {['flip_jump_' ctrls{q}], jump(q)}; %#ok<AGROW>
        a = readtable(fullfile(res, 'ssw_mil', sprintf('%s_SLIP_sig_s99999.csv', ctrls{q})));
        b = readtable(fullfile(res, 'ssw_pil', sprintf('%s_PIL_SLIP_sig_s99999.csv', ctrls{q})));
        d = abs(b.T_a - a.T_a);
        pk = findpeaks(d, 'MinPeakHeight', 0.05);
        N(end + 1, :) = {['slip_spike_n_' ctrls{q}], numel(pk)}; %#ok<AGROW>
        N(end + 1, :) = {['slip_spike_median_' ctrls{q}], median(pk)}; %#ok<AGROW>
        N(end + 1, :) = {['slip_spike_max_' ctrls{q}], max(pk)}; %#ok<AGROW>
        if strcmp(ctrls{q}, 'MapPID')
            N(end + 1, :) = {'slip_pct_below_0p01_MapPID', 100 * mean(d(a.t >= 2) < 0.01)}; %#ok<AGROW>
            big = findpeaks(d, 'MinPeakHeight', 0.15);
            N(end + 1, :) = {'slip_peaks_over_0p15_MapPID', numel(big)}; %#ok<AGROW>
            N(end + 1, :) = {'slip_peaks_near_jump_MapPID', sum(big > 0.24 & big < 0.32)}; %#ok<AGROW>
        end
    end
    T = cell2table(N, 'VariableNames', {'Name', 'Value'});
    writetable(T, outFile);
    disp(T);
end

%% ------------------------------------------------------------------------------------------------ drawing helpers (1 data unit = 1 cm)
function [fig, ax] = canvas(H)
    fig = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 H], 'Color', 'w');
    ax = axes(fig, 'Units', 'normalized', 'Position', [0 0 1 1]);
    hold(ax, 'on'); xlim(ax, [0 16]); ylim(ax, [0 H]); axis(ax, 'off');
end

function frame(ax, x, y, w, h)
    rectangle(ax, 'Position', [x y w h], 'LineWidth', 1.0, 'LineStyle', '-', 'EdgeColor', [0.35 0.35 0.35]);
end

function drawBox(ax, x, y, w, h, txt, fs, fc)
    rectangle(ax, 'Position', [x y w h], 'LineWidth', 0.9, 'EdgeColor', 'k', 'FaceColor', fc);
    text(ax, x + w / 2, y + h / 2, txt, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle', 'FontSize', fs, 'Interpreter', 'tex');
end

function label(ax, x, y, txt, fs, align, weight, valign)
    if nargin < 8, valign = 'middle'; end
    text(ax, x, y, txt, 'HorizontalAlignment', align, 'VerticalAlignment', valign, 'FontSize', fs, 'FontWeight', weight, 'Interpreter', 'tex');
end

function arrow(ax, p)
    plot(ax, p(:, 1), p(:, 2), 'k-', 'LineWidth', 0.9);
    head(ax, p(end - 1, :), p(end, :));
end

function arrow2(ax, p)
    arrow(ax, p);
    head(ax, p(2, :), p(1, :));
end

function head(ax, from, to)
    d = (to - from) / norm(to - from); n = [-d(2) d(1)];
    L = 0.22; W = 0.075;
    q = [to; to - L * d + W * n; to - L * d - W * n];
    patch(ax, q(:, 1), q(:, 2), 'k', 'EdgeColor', 'none');
end

function shadeMu(ax, S, yl, shade)
    lowMu = S.mu < 0.79;
    if ~any(lowMu), return; end
    d = diff([0; lowMu(:); 0]); i0 = find(d == 1); i1 = find(d == -1) - 1;
    for j = 1:numel(i0)
        patch(ax, [S.t(i0(j)) S.t(i1(j)) S.t(i1(j)) S.t(i0(j))], [yl(1) yl(1) yl(2) yl(2)], shade, 'EdgeColor', 'none');
    end
end

function v = parseArr(txt, name)
    t = regexp(txt, [name '\[\d+\]\s*=\s*\{([^}]*)\}'], 'tokens', 'once');
    v = str2double(strsplit(strtrim(t{1}), ','));
end

function v = parseDef(txt, name)
    t = regexp(txt, ['#define\s+' name '\s+\(\(real_t\)([^)]+)\)'], 'tokens', 'once');
    v = str2double(t{1});
end

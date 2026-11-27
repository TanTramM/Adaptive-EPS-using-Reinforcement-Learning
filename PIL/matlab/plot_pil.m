function plot_pil()
%PLOT_PIL Figures of the PIL experiment (set SSW, seed 99999), drawn from PIL/results/.
%
%   plot_pil
%
%   PIL_<CA>_cmp_s99999.png     closed loop: T_a of MIL and PIL (left), PIL minus MIL (right), one row per controller
%   PIL_exectime_s99999.png     distribution of the execution time of ctrl_step on the chip (open-loop replay, 3 x 100 001 steps)
%   PIL_bars_s99999.png         closed loop: E_RMS and S, MIL and PIL
% Plan: PIL/docs/KeHoach_PIL.md section 5.4, step 5.

pilDir = fileparts(fileparts(mfilename('fullpath'))); res = fullfile(pilDir, 'results');
ctrls = {'Map', 'PID', 'MapPID'}; cases = {'STEADY', 'SLIP', 'WEAVE'}; sens = 's99999';

for ik = 1:3
    f = figure('Visible', 'off', 'Position', [50 50 1500 900], 'Color', 'w');
    tiledlayout(f, 3, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
    for ic = 1:3
        a = readtable(fullfile(res, 'ssw_mil', sprintf('%s_%s_sig_%s.csv', ctrls{ic}, cases{ik}, sens)));
        b = readtable(fullfile(res, 'ssw_pil', sprintf('%s_PIL_%s_sig_%s.csv', ctrls{ic}, cases{ik}, sens)));
        nexttile; plot(a.t, a.T_a, 'k-', 'LineWidth', 1.2); hold on; plot(b.t, b.T_a, 'r--', 'LineWidth', 0.8); grid on;
        ylabel('T_a (N.m)'); title(sprintf('%s, ca %s: T_a', ctrls{ic}, cases{ik})); legend('MIL', 'PIL', 'Location', 'best');
        if ic == 3, xlabel('t (s)'); end
        nexttile; plot(a.t, b.T_a - a.T_a, 'b-'); grid on; ylabel('\DeltaT_a (N.m)');
        title(sprintf('%s: PIL - MIL', ctrls{ic})); if ic == 3, xlabel('t (s)'); end
    end
    exportgraphics(f, fullfile(res, sprintf('PIL_%s_cmp_%s.png', cases{ik}, sens)), 'Resolution', 150); close(f);
end

f = figure('Visible', 'off', 'Position', [50 50 1200 420], 'Color', 'w');
tiledlayout(f, 1, 3, 'TileSpacing', 'compact', 'Padding', 'compact');
for ic = 1:3
    t = [];
    for ik = 1:3
        R = load(fullfile(res, sprintf('PIL_replay_%s_%s_%s.mat', ctrls{ic}, cases{ik}, sens)), 'cycles');
        t = [t; double(R.cycles(:)) / 100]; %#ok<AGROW>   % 100 MHz core clock
    end
    nexttile; histogram(t, 'BinWidth', 0.05); set(gca, 'YScale', 'log'); grid on;
    xlabel('thời gian tính một bước (\mus)'); ylabel('số bước (thang log)');
    title(sprintf('%s: trung bình %.2f, lớn nhất %.2f \\mus', ctrls{ic}, mean(t), max(t)));
end
exportgraphics(f, fullfile(res, ['PIL_exectime_' sens '.png']), 'Resolution', 150); close(f);

T = readtable(fullfile(res, ['PIL_closedloop_' sens '.csv']));
f = figure('Visible', 'off', 'Position', [50 50 1100 420], 'Color', 'w');
tiledlayout(f, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
met = {'E_RMS_Nm', 'S_Nm'}; lab = {'E_{RMS} (N.m)', 'S (N.m)'};
for im = 1:2
    Y = zeros(3, 6);
    for ik = 1:3
        for ic = 1:3
            for md = 1:2
                mode = {'mil', 'pil'};
                k = strcmp(T.Case, cases{ik}) & strcmp(T.Ctrl, ctrls{ic}) & strcmp(T.Mode, mode{md});
                Y(ik, 2 * (ic - 1) + md) = T.(met{im})(k);
            end
        end
    end
    nexttile; h = bar(Y); grid on; set(gca, 'XTickLabel', cases); ylabel(lab{im});
    col = [0 0.45 0.74; 0.85 0.33 0.10; 0.47 0.67 0.19];
    for ic = 1:3
        h(2*ic-1).FaceColor = col(ic, :); h(2*ic).FaceColor = 1 - 0.45 * (1 - col(ic, :));
    end
    if im == 1
        legend({'Map MIL', 'Map PIL', 'PID MIL', 'PID PIL', 'MapPID MIL', 'MapPID PIL'}, 'Location', 'northoutside', 'NumColumns', 3);
    end
end
exportgraphics(f, fullfile(res, ['PIL_bars_' sens '.png']), 'Resolution', 150); close(f);
disp('[PilPlot] DONE');
end

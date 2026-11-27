% Figures and numbers of thesis section 6.2 (controllers run on the STM32F411, PIL), drawn in MATLAB from PIL/results/; nothing typed by hand.
%   Hinh_6_5_PIL_SLIP.png  : SLIP, seed 99999: assist torque T_a of MIL and PIL for Map, PID, MapPID (left) and PIL minus MIL (right)
%   Hinh_6_6_PIL_Delta.png : relative change of E_RMS and S with respect to MIL, for PIL and for MIL with an added 1 ms delay
%   The numbers quoted in section 6.2 (tables 6.6, 6.7 and the text) are printed to the console.
% Vietnamese labels come from the UTF-8 file make_fig_thesis_ch6_pil_labels.json so that this file stays ASCII.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_ch6_pil.m')"

repoDir = fileparts(fileparts(mfilename('fullpath')));
res     = fullfile(repoDir, 'PIL', 'results');
outDir  = fullfile(repoDir, 'Documents', 'Thesis', 'figures');
lab = jsondecode(fileread(fullfile(repoDir, 'tools', 'make_fig_thesis_ch6_pil_labels.json'), 'Encoding', 'UTF-8'));
set(groot, 'defaultAxesFontSize', 10, 'defaultLegendFontSize', 9);
co = get(groot, 'defaultAxesColorOrder');
ctrls = {'Map', 'PID', 'MapPID'};
colr  = {co(1, :), co(2, :), co(5, :)};          % same controller colours as chapter 5
cases = {'STEADY', 'SLIP', 'WEAVE'};
shade = [0.85 0.85 0.85];
tieTol = 5;                                       % tie threshold of Table 5.5 (%)

%% numbers: open-loop replay and execution time (Table 6.6)
R  = readtable(fullfile(res, 'PIL_replay_summary_s99999.csv'));
E0 = readtable(fullfile(res, 'PIL_ctrl_sil_error.csv'));
fprintf('\n=== Table 6.6: open-loop replay, max over the three sequences ===\n');
fprintf('Ctrl | SILd-MIL | SILs-MIL | chip-MIL | chip-SILs | max|T_a| MIL | t mean / p99.9 / max (us) | max %% of 1 ms | max rel (chip-SILs)/max|T_a|\n');
tmaxAll = 0;
for q = 1:3
    r = R(strcmp(R.Ctrl, ctrls{q}), :); e = E0(strcmp(E0.Ctrl, ctrls{q}), :);
    relq = max(r.Max_chip_SILs_Nm ./ r.MaxAbs_Ta_MIL_Nm);
    fprintf('%s | %.1e | %.1e | %.1e | %.1e | %.1f-%.1f | %.1f / %.1f / %.1f | %.2f | %.1e (case means %.2f..%.2f us)\n', ctrls{q}, ...
        max(e.MaxErr_SILd_Nm), max(e.MaxErr_SILs_Nm), max(r.Max_chip_MIL_Nm), max(r.Max_chip_SILs_Nm), ...
        min(r.MaxAbs_Ta_MIL_Nm), max(r.MaxAbs_Ta_MIL_Nm), mean(r.Time_mean_us), max(r.Time_p999_us), max(r.Time_max_us), ...
        max(r.Time_max_pct_of_1ms), relq, min(r.Time_mean_us), max(r.Time_mean_us));
    tmaxAll = max(tmaxAll, max(r.Time_max_us));
end
fprintf('steps per controller: %d; 1 ms / max time = %.1f; round trip mean %.2f..%.2f ms\n', sum(R.N(strcmp(R.Ctrl, 'Map'))), 1000 / tmaxAll, ...
    min(R.Roundtrip_mean_ms), max(R.Roundtrip_mean_ms));

%% lead-lag compensator of Map (Disc_H), coefficients as generated from the controller data
hdr = fileread(fullfile(repoDir, 'PIL', 'c', 'ctrl_params.h'));
num = parseArr(hdr, 'MAP_H_NUM'); den = parseArr(hdr, 'MAP_H_DEN');
p = roots(den); pSlow = max(abs(p));
fprintf('\n=== lead-lag Disc_H ===\nnum = [%s], sum = %.4f; den = [%s], sum = %.4f; poles %s; slow time constant %.1f ms\n', ...
    num2str(num, '%.4f '), sum(num), num2str(den, '%.4f '), sum(den), num2str(abs(p).', '%.4f '), -1 / log(pSlow));
fprintf('float32 unit roundoff 2^-24 = %.2e\n', 2^-24);

%% numbers: closed loop (Table 6.7) and rankings
C = readtable(fullfile(res, 'PIL_closedloop_s99999.csv'));
fprintf('\n=== Table 6.7: closed loop, E_RMS and S (N.m), PIL vs MIL ===\n');
for k = 1:3
    for q = 1:3
        m = getRow(C, cases{k}, ctrls{q}, 'mil'); pl = getRow(C, cases{k}, ctrls{q}, 'pil');
        fprintf('%s | %s | %.4f | %.4f | %+.3f | %.4f | %.4f | %+.3f\n', cases{k}, ctrls{q}, m.E_RMS_Nm, pl.E_RMS_Nm, pl.dE_RMS_pct, m.S_Nm, pl.S_Nm, pl.dS_pct);
    end
end
modes = {'sil_d', 'sil_s', 'pil', 'mil_delay1ms'};
for i = 1:numel(modes)
    s = C(strcmp(C.Mode, modes{i}), :);
    fprintf('%s vs MIL: dE %+.3f .. %+.3f %%, max|dE| %.3f; dS %+.3f .. %+.3f %%, max|dS| %.3f\n', modes{i}, min(s.dE_RMS_pct), max(s.dE_RMS_pct), ...
        max(abs(s.dE_RMS_pct)), min(s.dS_pct), max(s.dS_pct), max(abs(s.dS_pct)));
end
s = C(strcmp(C.Mode, 'mil_delay1ms'), :);
[~, i1] = max(s.dE_RMS_pct); [~, i2] = max(s.dS_pct);
fprintf('delay: largest dE in %s %s, largest dS in %s %s; E ratio max %.4f\n', s.Case{i1}, s.Ctrl{i1}, s.Case{i2}, s.Ctrl{i2}, 1 + max(s.dE_RMS_pct) / 100);
fprintf('\n=== rankings with the 5 %% tie rule of Table 5.5 ===\n');
for k = 1:3
    for met = {'E_RMS_Nm', 'S_Nm'}
        line = sprintf('%s %s:', cases{k}, met{1});
        for i = [0 3 4]
            if i == 0, md = 'mil'; else, md = modes{i}; end
            v = zeros(1, 3);
            for q = 1:3, v(q) = getRow(C, cases{k}, ctrls{q}, md).(met{1}); end
            line = [line sprintf('  [%s] %s', md, rankStr(v, ctrls, tieTol))]; %#ok<AGROW>
        end
        fprintf('%s\n', line);
    end
end
fprintf('MapPID vs PID (MIL, PIL, delay) in %%:\n');
for k = 1:3
    for md = {'mil', 'pil', 'mil_delay1ms'}
        a = getRow(C, cases{k}, 'MapPID', md{1}); b = getRow(C, cases{k}, 'PID', md{1});
        fprintf('  %s %s: E %+.1f, S %+.1f\n', cases{k}, md{1}, 100 * (a.E_RMS_Nm - b.E_RMS_Nm) / b.E_RMS_Nm, 100 * (a.S_Nm - b.S_Nm) / b.S_Nm);
    end
end

%% numbers: per-sample closed-loop T_a (10 ms samples) and the size of one quantizer flip
T = readtable(fullfile(res, 'PIL_tasample_s99999.csv'));
for md = {'pil', 'sil_d', 'sil_s'}
    s = T(strcmp(T.Mode, md{1}), :);
    fprintf('per-sample %s vs MIL: max RMS %.3f N.m, max peak %.2f N.m\n', md{1}, max(s.RMS_dTa_Nm), max(s.MaxAbs_dTa_Nm));
end
tauM = 1.592e-3; Ts = 1e-3; dq = 0.01;            % motor time constant (2.24), control period, quantization step of T_s (Table 2.2)
fm = 1 - exp(-Ts / tauM);
kx = parseArr(hdr, 'MAP_KX'); ky = parseArr(hdr, 'MAP_KY'); rs = parseArr(hdr, 'MAP_ROW_START');
slope = [];
for i = 1:numel(rs) - 1
    j = rs(i) + 1:rs(i + 1); sl = diff(ky(j)) ./ diff(kx(j)); slope = [slope; sl(:)]; %#ok<AGROW>
end
kmax = max(slope);
g0 = [num(1) * kmax, parseDef(hdr, 'PID_KP') + parseDef(hdr, 'PID_C3'), num(1) * kmax + parseDef(hdr, 'MAPPID_KP') + parseDef(hdr, 'MAPPID_C3')];
fprintf('largest map slope %.3f; motor fraction in one period %.4f; instantaneous gains %s\n', kmax, fm, num2str(g0, '%.2f '));
fprintf('one quantizer step -> T_a jump (N.m): %s\n', num2str(dq * g0 * fm, '%.3f '));
for q = 1:3
    a = readtable(fullfile(res, 'ssw_mil', sprintf('%s_SLIP_sig_s99999.csv', ctrls{q})));
    b = readtable(fullfile(res, 'ssw_pil', sprintf('%s_PIL_SLIP_sig_s99999.csv', ctrls{q})));
    d = abs(b.T_a - a.T_a);
    [pk, ~] = findpeaks(d, 'MinPeakHeight', 0.05);
    fprintf('SLIP %s: %d spikes above 0.05 N.m, median height %.3f, max %.3f N.m\n', ctrls{q}, numel(pk), median(pk), max(pk));
end

%% Figure 6.5: SLIP, T_a of MIL and PIL
fig = figure('Visible', 'off', 'Position', [100 100 1100 700]);
tl = tiledlayout(fig, 3, 3, 'TileSpacing', 'compact', 'Padding', 'compact');
D = cell(3, 2); dmax = 0;
for q = 1:3
    D{q, 1} = readtable(fullfile(res, 'ssw_mil', sprintf('%s_SLIP_sig_s99999.csv', ctrls{q})));
    D{q, 2} = readtable(fullfile(res, 'ssw_pil', sprintf('%s_PIL_SLIP_sig_s99999.csv', ctrls{q})));
    dmax = max(dmax, max(abs(D{q, 2}.T_a - D{q, 1}.T_a)));
end
dl = 1.1 * dmax * [-1 1];
for q = 1:3
    a = D{q, 1}; b = D{q, 2};
    ax = nexttile(tl, (q - 1) * 3 + 1, [1 2]); hold(ax, 'on'); grid(ax, 'on'); box(ax, 'on');
    yl = [min([a.T_a; b.T_a]) max([a.T_a; b.T_a])]; yl = yl + 0.06 * diff(yl) * [-1 1];
    shadeMu(ax, a, yl, shade);
    hm = plot(ax, a.t, a.T_a, '-', 'Color', colr{q}, 'LineWidth', 1.4, 'DisplayName', lab.legend_mil);
    hp = plot(ax, b.t, b.T_a, '--', 'Color', 'k', 'LineWidth', 0.8, 'DisplayName', lab.legend_pil);
    xlim(ax, [0 100]); ylim(ax, yl);
    text(ax, 0.008, 0.90, ctrls{q}, 'Units', 'normalized', 'FontWeight', 'bold', 'BackgroundColor', 'w', 'Margin', 1);
    if q == 1, title(ax, lab.panel_Ta, 'FontWeight', 'normal'); axFirst = ax; hFirst = [hm hp]; end
    if q < 3, set(ax, 'XTickLabel', []); end
    ylabel(ax, lab.Ta_ylabel);
    ax2 = nexttile(tl, (q - 1) * 3 + 3); hold(ax2, 'on'); grid(ax2, 'on'); box(ax2, 'on');
    shadeMu(ax2, a, dl, shade);
    plot(ax2, a.t, b.T_a - a.T_a, '-', 'Color', colr{q}, 'LineWidth', 0.8);
    xlim(ax2, [0 100]); ylim(ax2, dl);
    if q == 1, title(ax2, lab.panel_dTa, 'FontWeight', 'normal'); end
    if q < 3, set(ax2, 'XTickLabel', []); end
end
hMu = patch(axFirst, NaN, NaN, shade, 'EdgeColor', 'none', 'DisplayName', lab.legend_mu);
lgd = legend(axFirst, [hFirst hMu], 'Orientation', 'horizontal'); lgd.Layout.Tile = 'north';
tl.XLabel.String = lab.t_xlabel;
exportgraphics(fig, fullfile(outDir, 'Hinh_6_5_PIL_SLIP.png'), 'Resolution', 200);
close(fig);

%% Figure 6.6: relative change of E_RMS and S, PIL and MIL with a 1 ms delay
fig = figure('Visible', 'off', 'Position', [100 100 1100 560]);
tl = tiledlayout(fig, 2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
xpos = [1 2 3 5 6 7 9 10 11];
mets = {'dE_RMS_pct', 'dS_pct'}; ylab = {lab.dE_ylabel, lab.dS_ylabel};
for im = 1:2
    Y = zeros(9, 2); i = 0;
    for k = 1:3
        for q = 1:3
            i = i + 1;
            Y(i, 1) = getRow(C, cases{k}, ctrls{q}, 'pil').(mets{im});
            Y(i, 2) = getRow(C, cases{k}, ctrls{q}, 'mil_delay1ms').(mets{im});
        end
    end
    ax = nexttile(tl); hold(ax, 'on'); grid(ax, 'on'); box(ax, 'on');
    hb = bar(ax, xpos, Y, 'grouped', 'BarWidth', 0.85);
    hb(1).FaceColor = [0.15 0.15 0.15]; hb(2).FaceColor = [0.70 0.70 0.70];
    hb(1).DisplayName = lab.legend_pil_bar; hb(2).DisplayName = lab.legend_delay;
    yline(ax, 0, 'k-', 'HandleVisibility', 'off');
    xlim(ax, [0 12]); ylabel(ax, ylab{im});
    set(ax, 'XTick', xpos, 'XTickLabel', repmat(ctrls, 1, 3));
    yl = ylim(ax);
    for k = 1:3
        text(ax, xpos(3 * k - 1), yl(2), cases{k}, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', 'FontWeight', 'bold');
    end
    xline(ax, 4, ':', 'Color', [0.4 0.4 0.4], 'HandleVisibility', 'off'); xline(ax, 8, ':', 'Color', [0.4 0.4 0.4], 'HandleVisibility', 'off');
    if im == 1, lgd = legend(ax, 'Orientation', 'horizontal'); lgd.Layout.Tile = 'north'; end
    ylim(ax, [yl(1), yl(2) + 0.12 * diff(yl)]);
end
exportgraphics(fig, fullfile(outDir, 'Hinh_6_6_PIL_Delta.png'), 'Resolution', 200);
close(fig);
disp('make_fig_thesis_ch6_pil: done');

%% local functions
function r = getRow(C, cs, ctrl, md)
    r = C(strcmp(C.Case, cs) & strcmp(C.Ctrl, ctrl) & strcmp(C.Mode, md), :);
end

function s = rankStr(v, names, tol)
    % order from small to large; '=' when two neighbours differ by less than tol % (relative to the smaller one), as in Table 5.5
    [vs, ix] = sort(v); s = names{ix(1)};
    for j = 2:numel(vs)
        if 100 * (vs(j) - vs(j - 1)) / vs(j - 1) < tol, op = ' = '; else, op = ' < '; end
        s = [s op names{ix(j)}]; %#ok<AGROW>
    end
end

function shadeMu(ax, S, yl, shade)
    lowMu = S.mu < 0.79;
    if ~any(lowMu), return; end
    d = diff([0; lowMu(:); 0]); i0 = find(d == 1); i1 = find(d == -1) - 1;
    for j = 1:numel(i0)
        patch(ax, [S.t(i0(j)) S.t(i1(j)) S.t(i1(j)) S.t(i0(j))], [yl(1) yl(1) yl(2) yl(2)], shade, 'EdgeColor', 'none', 'HandleVisibility', 'off');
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

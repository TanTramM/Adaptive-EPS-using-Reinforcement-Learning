function robust2_summarize_sweep(seeds)
%ROBUST2_SUMMARIZE_SWEEP K3b-4: tables and one figure for the trail sweep (KeHoach_DoNhay_K2K3.md, section 7).
%
%   robust2_summarize_sweep()      seeds 99995-99999; reads Result/Compare/Robust_v2/<variant>/ (robust2_run) and writes there:
%     Robust2_sweep.csv          per controller, variant, case, seed: E_RMS, S, Sat_pct, Peak_Ta_pct and the change against nom
%     Robust2_sweep_hold.csv     per controller, variant, hold window, seed: |T_ref| mean, eps_w (4.11), change against nom, class of the
%                                change against the JND band of [26], peak of the fast part of T_s (first-order high-pass 5 Hz)
%     Robust2_sweep_bound.csv    per controller, quantity, level: largest |eps_w| over the window group (mean, min, max over seeds)
%     Robust2_sweep_pairs.csv    per variant and pair of controllers: Delta (4.12) of E_RMS and S per case with rule 5.1, ranking, and
%                                the largest difference of eps_w at the hold windows
%     Robust2_sweep_summary.txt  the numbers used in the text, all from the tables above
%     Robust2_sweep.png          columns t_0, e_c; (a) largest |eps_w| against the level; (b) E_RMS per case relative to nom
%   Window groups: 'band' = the STEADY hold windows with |a_y| <= 0.25 g (dry road, inside the 0.1-0.3 g range on which e_rel is defined);
%   'other' = the remaining hold windows (STEADY 0.35-0.38 g and the SLIP hold windows). The boundary is read on 'band' only.
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
addpath(fullfile(modelDir, 'shared')); setup_paths;
if nargin < 1 || isempty(seeds), seeds = 99995:99999; end
root = fullfile(repoDir, 'Result', 'Compare', 'Robust_v2');
ctrls = {'Map', 'PID', 'MapPID'}; cases = {'STEADY', 'SLIP', 'WEAVE'};
sweep = robust2_variants('sweep'); vars = [{'nom'}, sweep, {'load_full'}];
slipHold = {'ramp_hi', 'ramp_lo', 'stair_ref', 'stair_m0p5', 'stair_m0p33', 'stair_m0p24', 'pud_ref'};
TC = make_cases('SSW');
jnd = @(T) [interp1([1 5], [14.8 10.2], T), interp1([1 5], [18 12.7], T)];   % NaN outside 1-5 N.m (no extrapolation)

rc = {}; rh = {};
for iv = 1:numel(vars)
    for ic = 1:3
        for s = seeds
            sens = sensor_tag(s);
            M = readtable(fullfile(root, vars{iv}, sprintf('%s_metrics_%s.csv', ctrls{ic}, sens)));
            for k = 1:3
                r = M(strcmp(M.Case, cases{k}) & strcmp(M.Window, 'whole case'), :);
                rc(end+1, :) = {ctrls{ic}, vars{iv}, cases{k}, s, r.RMS_eT_Nm, r.S_Nm, r.Sat_pct, r.Peak_Ta_pct_of_Tamax}; %#ok<AGROW>
                S = TC(strcmp({TC.tag}, cases{k}));
                if k == 1, hw = {S.win.label}; elseif k == 2, hw = slipHold; else, hw = {}; end
                if isempty(hw), continue; end
                G = readtable(fullfile(root, vars{iv}, 'sig1ms', sprintf('%s_%s_sig1ms_%s.csv', ctrls{ic}, cases{k}, sens)));
                dt = G.t(2) - G.t(1); a = dt / (1 / (2 * pi * 5) + dt);
                hp = G.T_s - filter(a, [1 -(1 - a)], G.T_s);
                for j = 1:numel(hw)
                    wj = S.win(strcmp({S.win.label}, hw{j}));
                    in = G.t >= wj.t0 & G.t <= wj.t1;
                    q = M(strcmp(M.Case, cases{k}) & strcmp(M.Window, hw{j}), :);
                    grp = 'other';
                    tok = regexp(hw{j}, '^v\d+a(\d)p(\d+)[lr]$', 'tokens', 'once');
                    if k == 1 && ~isempty(tok) && str2double([tok{1} '.' tok{2}]) <= 0.25, grp = 'band'; end
                    rh(end+1, :) = {ctrls{ic}, vars{iv}, cases{k}, hw{j}, grp, s, mean(abs(G.T_d_ref(in))), q.Mean_eT_signed_pct_of_Tdref, max(abs(hp(in)))}; %#ok<AGROW>
                end
            end
        end
    end
end
C = cell2table(rc, 'VariableNames', {'Ctrl', 'Variant', 'Case', 'Seed', 'E_RMS_Nm', 'S_Nm', 'Sat_pct', 'PeakTa_pct'});
H = cell2table(rh, 'VariableNames', {'Ctrl', 'Variant', 'Case', 'Window', 'Group', 'Seed', 'Tref_Nm', 'eps_pct', 'fastTs_peak_Nm'});
assert(sum(strcmp(H.Group, 'band')) == 8 * numel(vars) * 3 * numel(seeds), 'expected 8 band windows');

% change against nom (same controller, case, window, seed)
C.dE_pct = zeros(height(C), 1); C.dS_pct = C.dE_pct;
N = C(strcmp(C.Variant, 'nom'), :);
[~, i] = ismember(strcat(C.Ctrl, C.Case, string(C.Seed)), strcat(N.Ctrl, N.Case, string(N.Seed)));
C.dE_pct = 100 * (C.E_RMS_Nm - N.E_RMS_Nm(i)) ./ N.E_RMS_Nm(i);
C.dS_pct = 100 * (C.S_Nm - N.S_Nm(i)) ./ N.S_Nm(i);
N = H(strcmp(H.Variant, 'nom'), :);
[~, i] = ismember(strcat(H.Ctrl, H.Case, H.Window, string(H.Seed)), strcat(N.Ctrl, N.Case, N.Window, string(N.Seed)));
H.deps_pts = H.eps_pct - N.eps_pct(i);
H.deps_class = cell(height(H), 1);
for r = 1:height(H), H.deps_class{r} = cls(abs(H.deps_pts(r)), jnd(N.Tref_Nm(i(r)))); end
writetable(C, fullfile(root, 'Robust2_sweep.csv'));
writetable(H, fullfile(root, 'Robust2_sweep_hold.csv'));

% largest |eps_w| against the level
q2 = {'t0', 'ec'}; lev = [-50 -25 0 25 50]; rb = {};
for ic = 1:3, for iq = 1:2, for il = 1:5
    vn = varName(q2{iq}, lev(il));
    for g = {'band', 'other'}
        z = H(strcmp(H.Ctrl, ctrls{ic}) & strcmp(H.Variant, vn) & strcmp(H.Group, g{1}), :);
        m = arrayfun(@(s) max(abs(z.eps_pct(z.Seed == s))), seeds);
        [~, w] = max(abs(z.eps_pct));
        rb(end+1, :) = {ctrls{ic}, q2{iq}, lev(il), g{1}, mean(m), min(m), max(m), [z.Case{w} ':' z.Window{w}], max(m) > 10, ...
            max(abs(z.deps_pts)), sum(strcmp(z.deps_class(z.Seed == max(seeds)), 'above')), sum(strcmp(z.deps_class(z.Seed == max(seeds)), 'within')), ...
            max(z.fastTs_peak_Nm)}; %#ok<AGROW>
    end
end, end, end
B = cell2table(rb, 'VariableNames', {'Ctrl', 'Quantity', 'Level_pct', 'Group', 'eps_absmax_mean_pct', 'eps_absmax_min_pct', 'eps_absmax_max_pct', ...
    'worst_window', 'above10', 'deps_absmax_pts', 'n_deps_above_JND', 'n_deps_within_JND', 'fastTs_peak_max_Nm'});
writetable(B, fullfile(root, 'Robust2_sweep_bound.csv'));

% pairs of controllers per variant
pairs = {'MapPID', 'PID'; 'MapPID', 'Map'; 'PID', 'Map'}; rp = {};
for iv = 1:numel(vars)
    for k = 1:3
        E = zeros(numel(seeds), 3); X = E;
        for ic = 1:3
            z = C(strcmp(C.Ctrl, ctrls{ic}) & strcmp(C.Variant, vars{iv}) & strcmp(C.Case, cases{k}), :);
            E(:, ic) = z.E_RMS_Nm; X(:, ic) = z.S_Nm;
        end
        [~, o] = sort(mean(E, 1)); rank = strjoin(ctrls(o), ' < ');
        for p = 1:3
            a = strcmp(ctrls, pairs{p, 1}); b = strcmp(ctrls, pairs{p, 2});
            d = 100 * (E(:, a) - E(:, b)) ./ E(:, b); ds = 100 * (X(:, a) - X(:, b)) ./ X(:, b);
            za = H(strcmp(H.Ctrl, pairs{p, 1}) & strcmp(H.Variant, vars{iv}) & strcmp(H.Case, cases{k}), :);
            zb = H(strcmp(H.Ctrl, pairs{p, 2}) & strcmp(H.Variant, vars{iv}) & strcmp(H.Case, cases{k}), :);
            he = NaN; if ~isempty(za), assert(isequal(za.Window, zb.Window) && isequal(za.Seed, zb.Seed)); he = max(abs(za.eps_pct - zb.eps_pct)); end
            rp(end+1, :) = {vars{iv}, cases{k}, [pairs{p, 1} '_vs_' pairs{p, 2}], mean(d), min(d), max(d), signRule(d), ...
                mean(ds), min(ds), max(ds), signRule(ds), he, rank}; %#ok<AGROW>
        end
    end
end
P = cell2table(rp, 'VariableNames', {'Variant', 'Case', 'Pair', 'DeltaE_mean_pct', 'DeltaE_min_pct', 'DeltaE_max_pct', 'DeltaE_rule', ...
    'DeltaS_mean_pct', 'DeltaS_min_pct', 'DeltaS_max_pct', 'DeltaS_rule', 'hold_eps_diff_max_pts', 'Rank_E_mean'});
writetable(P, fullfile(root, 'Robust2_sweep_pairs.csv'));

% pneumatic trail of the loaded vehicle relative to nominal, brush model t = a/3 (Pacejka Eq. (3.13), p. 98, small slip) with the contact
% half length a = (qa1 sqrt(Fz/Fz0) + qa2 Fz/Fz0) r0 (Eq. (9.207), Table 9.3, pp. 461-462, 205/60R15, flat plate), static front wheel load
p = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
PL = robust2_variants('payload');
m = p.cum3.m.value; lf = p.cum3.l_f.value; lr = p.cum3.l_r.value; g = p.cum2.g.value; L = lf + lr;
m2 = m + sum(PL.items(:, 1)); lf2 = (m * lf + sum(PL.items(:, 1) .* PL.items(:, 2))) / m2;
a = @(F) (0.140 * sqrt(F / 4000) + 0.053 * F / 4000) * 0.312;
F0 = m * g * lr / L / 2; F1 = m2 * g * (L - lf2) / L / 2;
t0load = 100 * (a(F1) / a(F0) - 1);

% ---------- text ----------
T = {sprintf('Robust2 trail sweep (K3b), %s, seeds %d-%d; sources: Robust2_sweep*.csv', datestr(now, 'yyyy-mm-dd HH:MM'), min(seeds), max(seeds))};
T{end+1} = sprintf('Brush-model check: front wheel load %.0f -> %.0f N (load_full), a %.4f -> %.4f m, a/3 %.4f -> %.4f m (params t_0 %.3f m), change %+.1f %%', ...
    F0, F1, a(F0), a(F1), a(F0) / 3, a(F1) / 3, p.cum2.t_0.value, t0load);
T{end+1} = 'Largest |eps_w| (%) over seeds: mean [min, max], worst window, change max pts, changes above/within JND (last seed), fast T_s peak';
for i = 1:height(B)
    T{end+1} = sprintf('  %-7s %s %+4d %-6s %6.2f [%6.2f, %6.2f] %-22s d %6.2f pts, %2d/%2d, fast %.4f N.m', B.Ctrl{i}, B.Quantity{i}, B.Level_pct(i), B.Group{i}, ...
        B.eps_absmax_mean_pct(i), B.eps_absmax_min_pct(i), B.eps_absmax_max_pct(i), B.worst_window{i}, B.deps_absmax_pts(i), B.n_deps_above_JND(i), ...
        B.n_deps_within_JND(i), B.fastTs_peak_max_Nm(i)); %#ok<AGROW>
end
T{end+1} = 'Boundary on the band windows (first level with largest |eps_w| > 10 % in at least one seed):';
for ic = 1:3, for iq = 1:2, for sg = [-1 1]
    txt = 'not exceeded up to 50 %';
    for l = [25 50]
        z = B(strcmp(B.Ctrl, ctrls{ic}) & strcmp(B.Quantity, q2{iq}) & B.Level_pct == sg * l & strcmp(B.Group, 'band'), :);
        if z.above10, txt = sprintf('exceeded at %+d %% (%.2f %%, %s)', sg * l, z.eps_absmax_max_pct, z.worst_window{1}); break; end
    end
    T{end+1} = sprintf('  %-7s %s %s side: %s', ctrls{ic}, q2{iq}, char(44 - sg), txt); %#ok<AGROW>
end, end, end
T{end+1} = 'Whole case against nom: mean over seeds of dE_RMS % [min, max], rule | dS % | time share at T_a,max (Sat_pct), peak T_a % of T_a,max';
for ic = 1:3, for iv = 2:numel(vars), for k = 1:3
    z = C(strcmp(C.Ctrl, ctrls{ic}) & strcmp(C.Variant, vars{iv}) & strcmp(C.Case, cases{k}), :);
    T{end+1} = sprintf('  %-7s %-9s %-6s E %.4f N.m, %+.2f [%+.2f, %+.2f] %s | S %+.2f %s | sat %.3f %%, peak %.1f %%', ctrls{ic}, vars{iv}, cases{k}, mean(z.E_RMS_Nm), ...
        mean(z.dE_pct), min(z.dE_pct), max(z.dE_pct), signRule(z.dE_pct), mean(z.dS_pct), signRule(z.dS_pct), mean(z.Sat_pct), max(z.PeakTa_pct)); %#ok<AGROW>
end, end, end
T{end+1} = 'Pairs per variant: DeltaE mean [min, max] rule | DeltaS mean rule | largest eps_w difference at hold windows | ranking by mean E_RMS';
for i = 1:height(P)
    T{end+1} = sprintf('  %-9s %-6s %-14s E %+7.2f [%+7.2f, %+7.2f] %-6s | S %+7.2f %-6s | %6.2f pts | %s', P.Variant{i}, P.Case{i}, P.Pair{i}, P.DeltaE_mean_pct(i), ...
        P.DeltaE_min_pct(i), P.DeltaE_max_pct(i), P.DeltaE_rule{i}, P.DeltaS_mean_pct(i), P.DeltaS_rule{i}, P.hold_eps_diff_max_pts(i), P.Rank_E_mean{i}); %#ok<AGROW>
end
fid = fopen(fullfile(root, 'Robust2_sweep_summary.txt'), 'w'); fprintf(fid, '%s\n', T{:}); fclose(fid);
fprintf('%s\n', T{:});

% ---------- figure (labels in Vietnamese for the thesis) ----------
f = figure('Visible', 'off', 'Position', [50 50 1100 780]);
tl = tiledlayout(2, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
col = [0.85 0.33 0.10; 0 0.45 0.74; 0.47 0.67 0.19]; mk = {'o', 's', 'd'};
qname = {'trail khí nén t_0', 'trail caster e_c'};
for iq = 1:2
    ax = nexttile(iq); hold on; grid on;
    for ic = 1:3
        z = B(strcmp(B.Ctrl, ctrls{ic}) & strcmp(B.Quantity, q2{iq}) & strcmp(B.Group, 'band'), :);
        errorbar(lev + (ic - 2) * 0.8, z.eps_absmax_mean_pct, z.eps_absmax_mean_pct - z.eps_absmax_min_pct, z.eps_absmax_max_pct - z.eps_absmax_mean_pct, ...
            ['-' mk{ic}], 'Color', col(ic, :), 'LineWidth', 1.3, 'MarkerFaceColor', col(ic, :), 'DisplayName', [ctrls{ic} ', cua giữ \leq 0.25 g']);
        z = B(strcmp(B.Ctrl, ctrls{ic}) & strcmp(B.Quantity, q2{iq}) & strcmp(B.Group, 'other'), :);
        plot(lev, z.eps_absmax_mean_pct, ['--' mk{ic}], 'Color', col(ic, :), 'DisplayName', [ctrls{ic} ', cửa sổ giữ còn lại']);
    end
    yline(10, 'k:', 'LineWidth', 1.2, 'DisplayName', '10 %');
    if iq == 1, xline(t0load, '-.', 'Color', [0.4 0.4 0.4], 'HandleVisibility', 'off'); end
    set(ax, 'YScale', 'log', 'XTick', lev, 'XLim', [-56 56]);
    if iq == 1, ylabel('|\epsilon_w| lớn nhất (%)'); end
    title(sprintf('(a%d) %s', iq, qname{iq}), 'FontWeight', 'normal');
end
lg = legend('Orientation', 'horizontal', 'NumColumns', 4); lg.Layout.Tile = 'north';
ls = {'-', '--', ':'};
yl = [inf -inf]; axb = gobjects(1, 2);
for iq = 1:2
    axb(iq) = nexttile(2 + iq); hold on; grid on;
    h = gobjects(0);
    for ic = 1:3
        for k = 1:3
            y = zeros(1, 5);
            for il = 1:5
                z = C(strcmp(C.Ctrl, ctrls{ic}) & strcmp(C.Variant, varName(q2{iq}, lev(il))) & strcmp(C.Case, cases{k}), :);
                y(il) = mean(z.dE_pct);
            end
            h(end+1) = plot(lev, y, [ls{k} mk{ic}], 'Color', col(ic, :), 'LineWidth', 1.2, 'DisplayName', [ctrls{ic} ' ' cases{k}]); %#ok<AGROW>
            yl = [min(yl(1), min(y)), max(yl(2), max(y))];
        end
    end
    if iq == 1, xline(t0load, '-.', 'Color', [0.4 0.4 0.4], 'HandleVisibility', 'off'); end
    set(axb(iq), 'XTick', lev, 'XLim', [-56 56]);
    xlabel('mức lệch so với danh định (%)');
    if iq == 1, ylabel('thay đổi E_{RMS} so với danh định (%)'); end
    title(sprintf('(b%d) E_{RMS} toàn kịch bản', iq), 'FontWeight', 'normal');
end
set(axb, 'YLim', yl + [-0.05 0.05] * diff(yl));
legend(axb(2), h, 'Location', 'eastoutside');
exportgraphics(f, fullfile(root, 'Robust2_sweep.png'), 'Resolution', 150); close(f);
end

function v = varName(q, l)
    if l == 0, v = 'nom'; elseif l < 0, v = sprintf('%s_m%d', q, -l); else, v = sprintf('%s_p%d', q, l); end
end
function r = signRule(d)
    if all(d < 0), r = 'lower'; elseif all(d > 0), r = 'higher'; else, r = 'tie'; end
end
function c = cls(v, J)
    if any(isnan(J)), c = 'outside'; elseif v < J(1), c = 'below'; elseif v <= J(2), c = 'within'; else, c = 'above'; end
end

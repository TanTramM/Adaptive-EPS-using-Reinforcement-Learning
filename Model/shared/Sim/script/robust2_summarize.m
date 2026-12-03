function robust2_summarize(seeds)
%ROBUST2_SUMMARIZE K3-6: tables and one figure for the vehicle-parameter variants (KeHoach_DoNhay_K2K3.md, sections 2.1-2.3, 3.4, 5.1, 5.7).
%
%   robust2_summarize()            seeds 99995-99999; reads Result/Compare/Robust_v2/<variant>/ (robust2_run) and writes there:
%     Robust2_case.csv       per controller, case, seed: E_RMS, S, Sat_pct, Peak_Ta_pct of nom and load_full and their differences
%     Robust2_case_sum.csv   per controller, case: mean and sample sd over seeds, min/max of the difference, sign rule 5.1
%     Robust2_rank.csv       per variant, case, pair of controllers: Delta (4.12) per seed (mean, min, max), sign rule 5.1, ranking
%     Robust2_hold.csv       per controller, hold window, seed: |T_ref| mean, eps_w (4.11) nom and load_full, change in % points and N.m,
%                            JND band of [26] at that |T_ref| (14.8-18 % at 1 N.m, 10.2-12.7 % at 5 N.m, linear, not extrapolated),
%                            fast part of T_s (first-order high-pass 5 Hz, as S in run_cases) RMS and peak, class against 0.2 / 0.3 N.m [7], [2]
%     Robust2_hold_sum.csv   per controller, variant: classes counted over hold windows (seed 99999 and worst seed), largest |eps_w|, largest change
%     Robust2_fast_case.csv  per controller, case, variant, seed: fast part of T_s over 2-100 s (RMS, peak), report only (no class);
%                            and E_RMS from the 1 ms signal split by the samples at T_a,max (|T_a| >= 0.98 T_a,max(v), as Sat_pct) or within 1 s after

%     Robust2_summary.txt    the numbers used in the text, all from the csv above
%     Robust2_load_full.png  one figure: (a) eps_w at the hold windows, nom vs load_full, with the JND band; (b) E_RMS per case, total and without the samples at T_a,max or within 1 s after
%   Hold windows (constant steering, one sign of T_ref): every window of STEADY; ramp_hi, ramp_lo, stair_ref, stair_m0p5, stair_m0p33,
%   stair_m0p24, pud_ref of SLIP. WEAVE has no hold window.
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
addpath(fullfile(modelDir, 'shared')); setup_paths;
if nargin < 1 || isempty(seeds), seeds = 99995:99999; end
root = fullfile(repoDir, 'Result', 'Compare', 'Robust_v2');
ctrls = {'Map', 'PID', 'MapPID'}; vars = {'nom', 'load_full'}; cases = {'STEADY', 'SLIP', 'WEAVE'};
slipHold = {'ramp_hi', 'ramp_lo', 'stair_ref', 'stair_m0p5', 'stair_m0p33', 'stair_m0p24', 'pud_ref'};
TC = make_cases('SSW');
TaMaxJ = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'ref.json')));   % nominal T_a,max(v), kept for every variant
jnd = @(T) [interp1([1 5], [14.8 10.2], T), interp1([1 5], [18 12.7], T)];   % NaN outside 1-5 N.m (no extrapolation)

% ---------- per case ----------
rc = {};
for ic = 1:3, for k = 1:3, for s = seeds
    sens = sensor_tag(s); v = struct();
    for iv = 1:2
        M = readtable(fullfile(root, vars{iv}, sprintf('%s_metrics_%s.csv', ctrls{ic}, sens)));
        r = M(strcmp(M.Case, cases{k}) & strcmp(M.Window, 'whole case'), :);
        v(iv).E = r.RMS_eT_Nm; v(iv).S = r.S_Nm; v(iv).Sat = r.Sat_pct; v(iv).Pk = r.Peak_Ta_pct_of_Tamax;
    end
    rc(end+1, :) = {ctrls{ic}, cases{k}, s, v(1).E, v(2).E, v(2).E - v(1).E, 100 * (v(2).E - v(1).E) / v(1).E, ...
        v(1).S, v(2).S, v(2).S - v(1).S, 100 * (v(2).S - v(1).S) / v(1).S, v(1).Sat, v(2).Sat, v(1).Pk, v(2).Pk}; %#ok<AGROW>
end, end, end
C = cell2table(rc, 'VariableNames', {'Ctrl', 'Case', 'Seed', 'E_nom', 'E_load', 'dE_Nm', 'dE_pct', 'S_nom', 'S_load', 'dS_Nm', 'dS_pct', ...
    'Sat_nom_pct', 'Sat_load_pct', 'PeakTa_nom_pct', 'PeakTa_load_pct'});
writetable(C, fullfile(root, 'Robust2_case.csv'));
rs = {};
for ic = 1:3, for k = 1:3
    q = C(strcmp(C.Ctrl, ctrls{ic}) & strcmp(C.Case, cases{k}), :);
    rs(end+1, :) = {ctrls{ic}, cases{k}, mean(q.E_nom), std(q.E_nom), mean(q.E_load), std(q.E_load), mean(q.dE_Nm), min(q.dE_Nm), max(q.dE_Nm), ...
        mean(q.dE_pct), min(q.dE_pct), max(q.dE_pct), signRule(q.dE_Nm), mean(q.S_nom), mean(q.S_load), mean(q.dS_pct), min(q.dS_pct), max(q.dS_pct), ...
        signRule(q.dS_Nm), mean(q.Sat_nom_pct), mean(q.Sat_load_pct), max(q.PeakTa_nom_pct), max(q.PeakTa_load_pct)}; %#ok<AGROW>
end, end
CS = cell2table(rs, 'VariableNames', {'Ctrl', 'Case', 'E_nom_mean', 'E_nom_sd', 'E_load_mean', 'E_load_sd', 'dE_Nm_mean', 'dE_Nm_min', 'dE_Nm_max', ...
    'dE_pct_mean', 'dE_pct_min', 'dE_pct_max', 'dE_rule', 'S_nom_mean', 'S_load_mean', 'dS_pct_mean', 'dS_pct_min', 'dS_pct_max', 'dS_rule', ...
    'Sat_nom_mean_pct', 'Sat_load_mean_pct', 'PeakTa_nom_max_pct', 'PeakTa_load_max_pct'});
writetable(CS, fullfile(root, 'Robust2_case_sum.csv'));

% ---------- ranking and pairs (4.12), per variant ----------
pairs = {'MapPID', 'PID'; 'MapPID', 'Map'; 'PID', 'Map'}; rr = {};
for iv = 1:2, for k = 1:3
    E = zeros(numel(seeds), 3); Sx = E;
    for ic = 1:3
        q = C(strcmp(C.Ctrl, ctrls{ic}) & strcmp(C.Case, cases{k}), :);
        if iv == 1, E(:, ic) = q.E_nom; Sx(:, ic) = q.S_nom; else, E(:, ic) = q.E_load; Sx(:, ic) = q.S_load; end
    end
    [~, o] = sort(mean(E, 1)); rank = strjoin(ctrls(o), ' < ');
    for p = 1:3
        a = strcmp(ctrls, pairs{p, 1}); b = strcmp(ctrls, pairs{p, 2});
        d = 100 * (E(:, a) - E(:, b)) ./ E(:, b); ds = 100 * (Sx(:, a) - Sx(:, b)) ./ Sx(:, b);
        rr(end+1, :) = {vars{iv}, cases{k}, [pairs{p, 1} '_vs_' pairs{p, 2}], mean(d), min(d), max(d), signRule(d), ...
            mean(ds), min(ds), max(ds), signRule(ds), rank}; %#ok<AGROW>
    end
end, end
RK = cell2table(rr, 'VariableNames', {'Variant', 'Case', 'Pair', 'DeltaE_mean_pct', 'DeltaE_min_pct', 'DeltaE_max_pct', 'DeltaE_rule', ...
    'DeltaS_mean_pct', 'DeltaS_min_pct', 'DeltaS_max_pct', 'DeltaS_rule', 'Rank_E_mean'});
writetable(RK, fullfile(root, 'Robust2_rank.csv'));

% ---------- hold windows and fast part of T_s (1 ms signals) ----------
rh = {}; rf = {};
for ic = 1:3, for k = 1:3
    S = TC(strcmp({TC.tag}, cases{k}));
    if k == 1, hw = {S.win.label}; elseif k == 2, hw = slipHold; else, hw = {}; end
    for s = seeds
        sens = sensor_tag(s); w = struct();
        for iv = 1:2
            M = readtable(fullfile(root, vars{iv}, sprintf('%s_metrics_%s.csv', ctrls{ic}, sens)));
            G = readtable(fullfile(root, vars{iv}, 'sig1ms', sprintf('%s_%s_sig1ms_%s.csv', ctrls{ic}, cases{k}, sens)));
            dt = G.t(2) - G.t(1); a = dt / (1 / (2 * pi * 5) + dt);
            hp = G.T_s - filter(a, [1 -(1 - a)], G.T_s);
            in = G.t >= 2;
            TaMax = interp1(TaMaxJ.Ta_max.v_kmh(:), TaMaxJ.Ta_max.Ta_max_Nm(:), G.v_mps * 3.6, 'linear', 'extrap');
            sat = abs(G.T_a) >= 0.98 * TaMax;                                % same test as Sat_pct of run_cases
            after = movmax(double(sat), [round(1 / dt) 0]) > 0;              % at the limit or within 1 s after it
            e2 = G.e_T.^2;
            rf(end+1, :) = {ctrls{ic}, cases{k}, vars{iv}, s, sqrt(mean(hp(in).^2)), max(abs(hp(in))), sqrt(mean(e2(in))), ...
                100 * sum(e2(in & after)) / sum(e2(in)), sqrt(mean(e2(in & ~after))), 100 * mean(after(in))}; %#ok<AGROW>
            for j = 1:numel(hw)
                wj = S.win(strcmp({S.win.label}, hw{j}));
                in = G.t >= wj.t0 & G.t <= wj.t1;
                r = M(strcmp(M.Case, cases{k}) & strcmp(M.Window, hw{j}), :);
                w(iv, j).eps = r.Mean_eT_signed_pct_of_Tdref; w(iv, j).e = r.Mean_eT_Nm * sign(mean(G.T_d_ref(in)));
                w(iv, j).T = mean(abs(G.T_d_ref(in))); w(iv, j).fr = sqrt(mean(hp(in).^2)); w(iv, j).fp = max(abs(hp(in)));
            end
        end
        for j = 1:numel(hw)
            J = jnd(w(1, j).T); de = w(2, j).eps - w(1, j).eps;
            rh(end+1, :) = {ctrls{ic}, cases{k}, hw{j}, s, w(1, j).T, w(2, j).T, w(1, j).eps, w(2, j).eps, de, w(2, j).e - w(1, j).e, J(1), J(2), ...
                cls(abs(w(1, j).eps), J), cls(abs(w(2, j).eps), J), cls(abs(de), J), w(1, j).fr, w(1, j).fp, w(2, j).fr, w(2, j).fp, ...
                clsFast(w(1, j).fp), clsFast(w(2, j).fp)}; %#ok<AGROW>
        end
    end
end, end
H = cell2table(rh, 'VariableNames', {'Ctrl', 'Case', 'Window', 'Seed', 'Tref_nom_Nm', 'Tref_load_Nm', 'eps_nom_pct', 'eps_load_pct', 'deps_pts', 'de_Nm', ...
    'JND_lo_pct', 'JND_hi_pct', 'eps_nom_class', 'eps_load_class', 'deps_class', 'fastTs_rms_nom', 'fastTs_peak_nom', 'fastTs_rms_load', 'fastTs_peak_load', ...
    'fast_nom_class', 'fast_load_class'});
writetable(H, fullfile(root, 'Robust2_hold.csv'));
F = cell2table(rf, 'VariableNames', {'Ctrl', 'Case', 'Variant', 'Seed', 'fastTs_rms_Nm', 'fastTs_peak_Nm', 'E_1ms_Nm', 'E2_share_sat1s_pct', ...
    'E_excl_sat1s_Nm', 'time_sat1s_pct'});
writetable(F, fullfile(root, 'Robust2_fast_case.csv'));
rhs = {};
for ic = 1:3
    q = H(strcmp(H.Ctrl, ctrls{ic}), :);
    for iv = 1:2
        if iv == 1, ec = q.eps_nom_class; fc = q.fast_nom_class; ep = q.eps_nom_pct; fp = q.fastTs_peak_nom;
        else, ec = q.eps_load_class; fc = q.fast_load_class; ep = q.eps_load_pct; fp = q.fastTs_peak_load; end
        s9 = q.Seed == max(seeds);
        rhs(end+1, :) = {ctrls{ic}, vars{iv}, sum(s9), sum(strcmp(ec(s9), 'below')), sum(strcmp(ec(s9), 'within')), sum(strcmp(ec(s9), 'above')), ...
            sum(strcmp(ec(s9), 'outside')), max(abs(ep)), sum(strcmp(fc(s9), 'below')), sum(strcmp(fc(s9), 'within')), sum(strcmp(fc(s9), 'above')), max(fp), ...
            max(abs(q.deps_pts)), max(abs(q.de_Nm)), sum(strcmp(q.deps_class(s9), 'below')), sum(strcmp(q.deps_class(s9), 'within')), ...
            sum(strcmp(q.deps_class(s9), 'above')), sum(strcmp(q.deps_class(s9), 'outside'))}; %#ok<AGROW>
    end
end
HS = cell2table(rhs, 'VariableNames', {'Ctrl', 'Variant', 'n_windows', 'eps_below', 'eps_within', 'eps_above', 'eps_outside', 'eps_absmax_allseeds_pct', ...
    'fast_below', 'fast_within', 'fast_above', 'fast_peak_max_allseeds_Nm', 'deps_absmax_allseeds_pts', 'de_absmax_allseeds_Nm', ...
    'deps_below', 'deps_within', 'deps_above', 'deps_outside'});
writetable(HS, fullfile(root, 'Robust2_hold_sum.csv'));

% ---------- text ----------
L = {sprintf('Robust2 summary (K3), %s, seeds %d-%d; classes counted at seed %d; sources: Robust2_*.csv', datestr(now, 'yyyy-mm-dd HH:MM'), min(seeds), max(seeds), max(seeds))};
L{end+1} = 'Per case: E_RMS nom -> load_full (mean of seeds), change N.m [min, max], change % [min, max], rule; S change % [min, max], rule; Sat % nom -> load';
for i = 1:height(CS)
    L{end+1} = sprintf('%-7s %-7s E %.4f -> %.4f N.m, d %+.4f [%+.4f, %+.4f] N.m, %+.2f %% [%+.2f, %+.2f] %s; S %+.2f %% [%+.2f, %+.2f] %s; Sat %.3f -> %.3f %%; peak T_a %.1f -> %.1f %% of T_a,max', ...
        CS.Ctrl{i}, CS.Case{i}, CS.E_nom_mean(i), CS.E_load_mean(i), CS.dE_Nm_mean(i), CS.dE_Nm_min(i), CS.dE_Nm_max(i), CS.dE_pct_mean(i), CS.dE_pct_min(i), ...
        CS.dE_pct_max(i), CS.dE_rule{i}, CS.dS_pct_mean(i), CS.dS_pct_min(i), CS.dS_pct_max(i), CS.dS_rule{i}, CS.Sat_nom_mean_pct(i), CS.Sat_load_mean_pct(i), ...
        CS.PeakTa_nom_max_pct(i), CS.PeakTa_load_max_pct(i)); %#ok<AGROW>
end
L{end+1} = 'Pairs (4.12) per variant: DeltaE mean [min, max] rule | DeltaS mean [min, max] rule | ranking by mean E_RMS';
for i = 1:height(RK)
    L{end+1} = sprintf('%-9s %-7s %-16s E %+.2f [%+.2f, %+.2f] %s | S %+.2f [%+.2f, %+.2f] %s | %s', RK.Variant{i}, RK.Case{i}, RK.Pair{i}, RK.DeltaE_mean_pct(i), ...
        RK.DeltaE_min_pct(i), RK.DeltaE_max_pct(i), RK.DeltaE_rule{i}, RK.DeltaS_mean_pct(i), RK.DeltaS_min_pct(i), RK.DeltaS_max_pct(i), RK.DeltaS_rule{i}, RK.Rank_E_mean{i}); %#ok<AGROW>
end
L{end+1} = 'Hold windows (seed 99999 counts): eps classes below/within/above/outside 1-5 N.m, max |eps| all seeds; fast T_s peak classes below/within/above, max peak; max |change| pts and N.m; change classes';
for i = 1:height(HS)
    L{end+1} = sprintf('%-7s %-9s n=%d eps %d/%d/%d/%d max %.2f %% | fast %d/%d/%d max %.3f N.m | change max %.2f pts %.4f N.m, classes %d/%d/%d/%d', HS.Ctrl{i}, HS.Variant{i}, ...
        HS.n_windows(i), HS.eps_below(i), HS.eps_within(i), HS.eps_above(i), HS.eps_outside(i), HS.eps_absmax_allseeds_pct(i), HS.fast_below(i), HS.fast_within(i), ...
        HS.fast_above(i), HS.fast_peak_max_allseeds_Nm(i), HS.deps_absmax_allseeds_pts(i), HS.de_absmax_allseeds_Nm(i), HS.deps_below(i), HS.deps_within(i), ...
        HS.deps_above(i), HS.deps_outside(i)); %#ok<AGROW>
end
L{end+1} = 'Hold windows where the change load_full - nom has the same sign at all seeds (rule 5.1), with mean change:';
for ic = 1:3
    q = H(strcmp(H.Ctrl, ctrls{ic}), :); ws = unique(strcat(q.Case, ':', q.Window), 'stable');
    for j = 1:numel(ws)
        z = q(strcmp(strcat(q.Case, ':', q.Window), ws{j}), :);
        L{end+1} = sprintf('  %-7s %-20s Tref %.2f N.m eps %+.2f -> %+.2f %%, change %+.2f pts [%+.2f, %+.2f] %s, JND %.1f-%.1f %%, fast peak %.3f -> %.3f N.m', ctrls{ic}, ws{j}, ...
            mean(z.Tref_nom_Nm), mean(z.eps_nom_pct), mean(z.eps_load_pct), mean(z.deps_pts), min(z.deps_pts), max(z.deps_pts), signRule(z.deps_pts), z.JND_lo_pct(1), ...
            z.JND_hi_pct(1), max(z.fastTs_peak_nom), max(z.fastTs_peak_load)); %#ok<AGROW>
    end
end
L{end+1} = 'Fast part of T_s over 2-100 s (report only), max over seeds: RMS, peak | mean over seeds: E_RMS (1 ms), share of e_T^2 at T_a,max or within 1 s after, E_RMS without those samples, time share of those samples';
for ic = 1:3, for k = 1:3, for iv = 1:2
    q = F(strcmp(F.Ctrl, ctrls{ic}) & strcmp(F.Case, cases{k}) & strcmp(F.Variant, vars{iv}), :);
    L{end+1} = sprintf('  %-7s %-7s %-9s RMS %.4f peak %.3f N.m | E %.4f N.m, share %.1f %%, E without %.4f N.m, time %.2f %%', ctrls{ic}, cases{k}, vars{iv}, ...
        max(q.fastTs_rms_Nm), max(q.fastTs_peak_Nm), mean(q.E_1ms_Nm), mean(q.E2_share_sat1s_pct), mean(q.E_excl_sat1s_Nm), mean(q.time_sat1s_pct)); %#ok<AGROW>
end, end, end
fid = fopen(fullfile(root, 'Robust2_summary.txt'), 'w'); fprintf(fid, '%s\n', L{:}); fclose(fid);
fprintf('%s\n', L{:});

% ---------- figure (mean over the seeds; labels in Vietnamese for the thesis) ----------
f = figure('Visible', 'off', 'Position', [50 50 1150 820]);
tiledlayout(2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
col = [0.85 0.33 0.10; 0 0.45 0.74; 0.47 0.67 0.19];
qm = H(strcmp(H.Ctrl, 'Map') & H.Seed == max(seeds), :);
wl = strcat(qm.Case, ':', qm.Window); n = numel(wl); x = 1:n; lab = cell(n, 1);
for j = 1:n
    tok = regexp(qm.Window{j}, '^v(\d+)a(\d)p(\d+)([lr])$', 'tokens', 'once');
    if ~isempty(tok), lab{j} = sprintf('STEADY %s km/h %s.%s g', tok{1}, tok{2}, tok{3});
    else, lab{j} = ['SLIP ' strrep(qm.Window{j}, '_', '\_')]; end
end
ax1 = nexttile; hold on; grid on;
for j = 1:n
    if ~isnan(qm.JND_lo_pct(j))
        patch(j + [-0.45 0.45 0.45 -0.45], [qm.JND_lo_pct(j) qm.JND_lo_pct(j) qm.JND_hi_pct(j) qm.JND_hi_pct(j)], [0.85 0.85 0.85], 'EdgeColor', 'none', 'HandleVisibility', 'off');
    end
end
hh = [];
for ic = 1:3
    q = H(strcmp(H.Ctrl, ctrls{ic}), :); en = zeros(n, 1); el = en;
    for j = 1:n
        z = q(strcmp(strcat(q.Case, ':', q.Window), wl{j}), :);
        en(j) = abs(mean(z.eps_nom_pct)); el(j) = abs(mean(z.eps_load_pct));
    end
    dx = (ic - 2) * 0.22;
    hh(end+1) = plot(x + dx, en, 'o', 'Color', col(ic, :), 'MarkerSize', 6, 'LineWidth', 1); %#ok<AGROW>
    hh(end+1) = plot(x + dx, el, 's', 'Color', col(ic, :), 'MarkerFaceColor', col(ic, :), 'MarkerSize', 6); %#ok<AGROW>
end
set(ax1, 'YScale', 'log', 'XTick', x, 'XTickLabel', lab, 'XTickLabelRotation', 50, 'XLim', [0.4 n + 0.6], 'YLim', [1e-3 200]);
ylabel('|\epsilon_w| (%)');
legend(hh, {'Map, danh định', 'Map, chở đầy', 'PID, danh định', 'PID, chở đầy', 'MapPID, danh định', 'MapPID, chở đầy'}, ...
    'Location', 'southoutside', 'Orientation', 'horizontal', 'NumColumns', 6);
title('(a) Độ lệch có dấu \epsilon_w ở các cửa sổ giữ (trị tuyệt đối, trung bình năm seed); dải xám: ngưỡng phân biệt của [26]', 'FontWeight', 'normal');
ax2 = nexttile; hold on; grid on;
xb = []; tk = {};
for k = 1:3
    for ic = 1:3
        xc = (k - 1) * 4 + ic; xb(end+1) = xc; tk{end+1} = sprintf('%s\\newline%s', ctrls{ic}, cases{k}); %#ok<AGROW>
        q = F(strcmp(F.Ctrl, ctrls{ic}) & strcmp(F.Case, cases{k}), :);
        En = mean(q.E_1ms_Nm(strcmp(q.Variant, 'nom'))); El = mean(q.E_1ms_Nm(strcmp(q.Variant, 'load_full')));
        Xn = mean(q.E_excl_sat1s_Nm(strcmp(q.Variant, 'nom'))); Xl = mean(q.E_excl_sat1s_Nm(strcmp(q.Variant, 'load_full')));
        bar(xc - 0.18, En, 0.34, 'FaceColor', 'none', 'EdgeColor', col(ic, :), 'LineWidth', 1.2, 'HandleVisibility', 'off');
        bar(xc + 0.18, El, 0.34, 'FaceColor', col(ic, :), 'EdgeColor', col(ic, :), 'HandleVisibility', 'off');
        plot(xc - 0.18, Xn, 'kx', 'MarkerSize', 8, 'LineWidth', 1.2, 'HandleVisibility', 'off');
        plot(xc + 0.18, Xl, 'kx', 'MarkerSize', 8, 'LineWidth', 1.2, 'HandleVisibility', 'off');
    end
end
plot(nan, nan, 's', 'MarkerEdgeColor', [0.3 0.3 0.3], 'MarkerFaceColor', 'none', 'DisplayName', 'xe danh định');
plot(nan, nan, 's', 'MarkerEdgeColor', [0.3 0.3 0.3], 'MarkerFaceColor', [0.3 0.3 0.3], 'DisplayName', 'chở đầy');
plot(nan, nan, 'kx', 'DisplayName', 'bỏ các mẫu ở T_{a,max} và 1 s sau đó');
set(ax2, 'XTick', xb, 'XTickLabel', tk, 'XLim', [0.3 11.7], 'YLim', [0 1.9]); ylabel('E_{RMS} (N·m)');
legend('Location', 'north', 'Orientation', 'horizontal');
title('(b) E_{RMS} toàn kịch bản (trung bình năm seed)', 'FontWeight', 'normal');
exportgraphics(f, fullfile(root, 'Robust2_load_full.png'), 'Resolution', 150); close(f);
end

function r = signRule(d)
    if all(d < 0), r = 'lower'; elseif all(d > 0), r = 'higher'; else, r = 'tie'; end
end
function c = cls(v, J)
    if any(isnan(J)), c = 'outside'; elseif v < J(1), c = 'below'; elseif v <= J(2), c = 'within'; else, c = 'above'; end
end
function c = clsFast(p)
    if p < 0.2, c = 'below'; elseif p <= 0.3, c = 'within'; else, c = 'above'; end
end

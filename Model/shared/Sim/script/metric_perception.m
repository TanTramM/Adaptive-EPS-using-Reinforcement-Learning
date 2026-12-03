function metric_perception(seeds)
%METRIC_PERCEPTION K2: are the differences between Map, PID and MapPID large enough for the driver to feel (KeHoach_DoNhay_K2K3.md, sections 2, 5.1, 5.2, 5.7).
%
%   metric_perception()   seeds 99995-99999; no new simulation. Reads
%     Result/Controllers/<Ctrl>/Cases_ssw/<Ctrl>_metrics_s<seed>.csv   (metrics of chapter 4, computed at 1 ms)
%     Result/Compare/Robust_v2/nom/sig1ms/<Ctrl>_<CASE>_sig1ms_s<seed>.csv   (1 ms signals of the nominal vehicle, robust2_run, same model,
%                                                                          parameters and seeds; R1 of robust2_check found identical metrics)
%     Result/Compare/Pareto_common/ParetoCommon_<Ctrl>_points_s99990-s99994.csv   (CALIB points, for the choice sensitivity)
%   and writes in Result/Compare/MetricSens/:
%     K2_sig1ms_check.txt   (1) 45 signal files present; every tenth sample equals the 10 ms file of Cases_ssw; equals Cases_ssw_1ms where that exists;
%                           E_RMS and S recomputed from 1 ms equal the metrics table
%     K2_perception.csv     pair x case x window: tracking difference (N.m, % of |T_ref|, (4.12)), for hold windows the difference of eps_w (4.11)
%                           against the JND band of [26] (14.8-18 % at 1 N.m, 10.2-12.7 % at 5 N.m, linear, no extrapolation), sign rule 5.1;
%                           noise differences: S (T_a) and the fast part of T_s (first-order high-pass at 5 Hz, as S), sign rule 5.1
%     K2_noise.csv          controller x case x window: S on T_a, RMS and peak of the fast part of T_s; on hold windows the peak is classed
%                           against 0.2 N.m [7] and 0.3 N.m [2] (5.7); elsewhere report only
%     K2_choices.csv        sensitivity to the evaluation and selection choices (2.4): normalisation of the tracking error (N.m or / mean|T_ref|);
%                           tie band 1, 3, 5 %; exponent a = 0.5, 1, 2 of J = R^a S; e_rel,max 5, 10, 15 % (table only, no new design)
%     K2_summary.txt        the numbers used in the text
%     K2_perception.png     one figure: (a) |difference of eps_w| of each pair at the hold windows with the JND band; (b) peak of the fast part of T_s
%   Hold windows: every window of STEADY; ramp_hi, ramp_lo, stair_ref, stair_m0p5, stair_m0p33, stair_m0p24, pud_ref of SLIP. WEAVE has none.
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
addpath(fullfile(modelDir, 'shared')); setup_paths;
if nargin < 1 || isempty(seeds), seeds = 99995:99999; end
out = fullfile(repoDir, 'Result', 'Compare', 'MetricSens'); if ~exist(out, 'dir'), mkdir(out); end
sigDir = fullfile(repoDir, 'Result', 'Compare', 'Robust_v2', 'nom', 'sig1ms');
ctrls = {'Map', 'PID', 'MapPID'}; cases = {'STEADY', 'SLIP', 'WEAVE'};
pairs = {'MapPID', 'PID'; 'MapPID', 'Map'; 'PID', 'Map'};
slipHold = {'ramp_hi', 'ramp_lo', 'stair_ref', 'stair_m0p5', 'stair_m0p33', 'stair_m0p24', 'pud_ref'};
TC = make_cases('SSW');
jnd = @(T) [interp1([1 5], [14.8 10.2], T), interp1([1 5], [18 12.7], T)];   % NaN outside 1-5 N.m

% ---------- (1) signal check and per-window values ----------
L = {sprintf('K2 1 ms signal check, %s, seeds %d-%d', datestr(now, 'yyyy-mm-dd HH:MM'), min(seeds), max(seeds))};
rd = {}; nMiss = 0; worst10 = 0; worst1 = 0; n1 = 0; worstE = 0; worstS = 0;
for ic = 1:3, for k = 1:3
    S = TC(strcmp({TC.tag}, cases{k}));
    wl = {S.win.label};
    for s = seeds
        sens = sensor_tag(s);
        f1 = fullfile(sigDir, sprintf('%s_%s_sig1ms_%s.csv', ctrls{ic}, cases{k}, sens));
        if ~isfile(f1), nMiss = nMiss + 1; L{end+1} = ['MISSING ' f1]; continue; end %#ok<AGROW>
        G = readtable(f1);
        cdir = fullfile(repoDir, 'Result', 'Controllers', ctrls{ic});
        G10 = readtable(fullfile(cdir, 'Cases_ssw', sprintf('%s_%s_sig_%s.csv', ctrls{ic}, cases{k}, sens)));
        cols = {'t', 'v_mps', 'mu', 'T_s', 'T_d_ref', 'e_T', 'T_a'}; Gs = G(1:10:end, :);
        d10 = 0; for c = 1:numel(cols), d10 = max(d10, max(abs(Gs.(cols{c}) - G10.(cols{c})))); end
        worst10 = max(worst10, d10);
        fo = fullfile(cdir, 'Cases_ssw_1ms', sprintf('%s_%s_sig1ms_%s.csv', ctrls{ic}, cases{k}, sens));
        if isfile(fo)
            Go = readtable(fo); d1 = 0; for c = 1:numel(cols), d1 = max(d1, max(abs(G.(cols{c}) - Go.(cols{c})))); end
            worst1 = max(worst1, d1); n1 = n1 + 1;
        end
        M = readtable(fullfile(cdir, 'Cases_ssw', sprintf('%s_metrics_%s.csv', ctrls{ic}, sens)));
        dt = G.t(2) - G.t(1); a = dt / (1 / (2 * pi * 5) + dt);
        hpA = G.T_a - filter(a, [1 -(1 - a)], G.T_a);                 % (4.3), (4.4): S on T_a
        hpS = G.T_s - filter(a, [1 -(1 - a)], G.T_s);                 % same filter on the torsion-bar torque T_s
        in = G.t >= 2;
        r = M(strcmp(M.Case, cases{k}) & strcmp(M.Window, 'whole case'), :);
        Ew = sqrt(mean(G.e_T(in).^2)); Sw = sqrt(mean(hpA(in).^2));
        worstE = max(worstE, abs(Ew - r.RMS_eT_Nm) / r.RMS_eT_Nm); worstS = max(worstS, abs(Sw - r.S_Nm) / r.S_Nm);
        rd(end+1, :) = {ctrls{ic}, cases{k}, 'whole case', 'whole', s, mean(abs(G.T_d_ref(in))), r.RMS_eT_Nm, NaN, NaN, r.S_Nm, ...
            sqrt(mean(hpS(in).^2)), max(abs(hpS(in)))}; %#ok<AGROW>
        for j = 1:numel(wl)
            in = G.t >= S.win(j).t0 & G.t <= S.win(j).t1;
            r = M(strcmp(M.Case, cases{k}) & strcmp(M.Window, wl{j}), :);
            isHold = k == 1 || (k == 2 && any(strcmp(slipHold, wl{j})));
            if isHold, ty = 'hold'; else, ty = 'dynamic'; end
            rd(end+1, :) = {ctrls{ic}, cases{k}, wl{j}, ty, s, mean(abs(G.T_d_ref(in))), r.RMS_eT_Nm, r.Mean_eT_signed_pct_of_Tdref, ...
                r.Mean_eT_Nm * sign(mean(G.T_d_ref(in))), sqrt(mean(hpA(in).^2)), sqrt(mean(hpS(in).^2)), max(abs(hpS(in)))}; %#ok<AGROW>
        end
    end
end, end
D = cell2table(rd, 'VariableNames', {'Ctrl', 'Case', 'Window', 'Type', 'Seed', 'Tref_Nm', 'E_Nm', 'eps_pct', 'e_signed_Nm', 'S_Nm', 'fTs_rms_Nm', 'fTs_peak_Nm'});
L{end+1} = sprintf('files missing: %d of %d', nMiss, 3 * 3 * numel(seeds));
L{end+1} = sprintf('every tenth 1 ms sample vs Cases_ssw 10 ms file: max |difference| %.3g (all 45 files)', worst10);
L{end+1} = sprintf('vs Cases_ssw_1ms (%d files that exist): max |difference| %.3g', n1, worst1);
L{end+1} = sprintf('E_RMS from 1 ms vs metrics table: max relative difference %.3g; S: %.3g', worstE, worstS);
ok = nMiss == 0 && worst10 < 1e-9 && worst1 < 1e-9 && worstE < 1e-9 && worstS < 1e-9;
if ok, L{end+1} = '[metric_perception] signal check PASS: no further export needed'; else, L{end+1} = '[metric_perception] signal check FAIL'; end
fid = fopen(fullfile(out, 'K2_sig1ms_check.txt'), 'w'); fprintf(fid, '%s\n', L{:}); fclose(fid); fprintf('%s\n', L{:});
assert(ok, 'metric_perception: signal check failed, see K2_sig1ms_check.txt');

% ---------- (2) pair differences ----------
rp = {};
for p = 1:3, for k = 1:3
    A = D(strcmp(D.Ctrl, pairs{p, 1}) & strcmp(D.Case, cases{k}), :); B = D(strcmp(D.Ctrl, pairs{p, 2}) & strcmp(D.Case, cases{k}), :);
    ws = unique(A.Window, 'stable');
    for j = 1:numel(ws)
        a = A(strcmp(A.Window, ws{j}), :); b = B(strcmp(B.Window, ws{j}), :);
        assert(isequal(a.Seed, b.Seed));
        T = mean([a.Tref_Nm; b.Tref_Nm]); J = jnd(T);
        dE = a.E_Nm - b.E_Nm; dEr = 100 * dE ./ b.E_Nm; dET = 100 * dE ./ b.Tref_Nm;
        dS = 100 * (a.S_Nm - b.S_Nm) ./ b.S_Nm; dF = a.fTs_peak_Nm - b.fTs_peak_Nm; dR = 100 * (a.fTs_rms_Nm - b.fTs_rms_Nm) ./ b.fTs_rms_Nm;
        if strcmp(a.Type{1}, 'hold')
            de = a.eps_pct - b.eps_pct; dn = a.e_signed_Nm - b.e_signed_Nm;
            main = mean(abs(de)); rule = signRule(de); c = cls(abs(mean(de)), J); ca = cls(abs(mean(a.eps_pct)), J); cb = cls(abs(mean(b.eps_pct)), J);
        else
            de = nan(size(dE)); dn = de; main = abs(mean(dET)); rule = signRule(dE); c = ['indicator ' cls(abs(mean(dET)), J)]; ca = ''; cb = '';
        end
        rp(end+1, :) = {[pairs{p, 1} '_vs_' pairs{p, 2}], cases{k}, ws{j}, a.Type{1}, T, J(1), J(2), J(1) * T / 100, ...
            mean(a.eps_pct), mean(b.eps_pct), mean(de), min(de), max(de), mean(dn), ca, cb, ...
            mean(dE), min(dE), max(dE), mean(dEr), min(dEr), max(dEr), mean(dET), signRule(dE), rule, c, main / J(1), ...
            mean(dS), min(dS), max(dS), signRule(dS), mean(dR), min(dR), max(dR), signRule(dR), mean(dF), signRule(dF)}; %#ok<AGROW>
    end
end, end
P = cell2table(rp, 'VariableNames', {'Pair', 'Case', 'Window', 'Type', 'Tref_Nm', 'JND_lo_pct', 'JND_hi_pct', 'JND_lo_Nm', ...
    'eps_A_pct', 'eps_B_pct', 'deps_pts_mean', 'deps_pts_min', 'deps_pts_max', 'de_Nm_mean', 'eps_A_class', 'eps_B_class', ...
    'dE_Nm_mean', 'dE_Nm_min', 'dE_Nm_max', 'Delta_E_pct_mean', 'Delta_E_pct_min', 'Delta_E_pct_max', 'dE_pct_of_Tref', 'dE_rule', ...
    'main_rule', 'perception_class', 'ratio_to_JND_lo', 'Delta_S_pct_mean', 'Delta_S_pct_min', 'Delta_S_pct_max', 'S_rule', 'Delta_fTs_rms_pct_mean', 'Delta_fTs_rms_pct_min', 'Delta_fTs_rms_pct_max', 'fTs_rms_rule', 'dfTs_peak_Nm_mean', 'fTs_peak_rule'});
writetable(P, fullfile(out, 'K2_perception.csv'));

% ---------- (3) noise levels per controller ----------
rn = {};
for ic = 1:3, for k = 1:3
    A = D(strcmp(D.Ctrl, ctrls{ic}) & strcmp(D.Case, cases{k}), :); ws = unique(A.Window, 'stable');
    for j = 1:numel(ws)
        a = A(strcmp(A.Window, ws{j}), :);
        if strcmp(a.Type{1}, 'hold'), c = clsFast(max(a.fTs_peak_Nm)); else, c = 'report only'; end
        rn(end+1, :) = {ctrls{ic}, cases{k}, ws{j}, a.Type{1}, mean(a.S_Nm), std(a.S_Nm), mean(a.fTs_rms_Nm), max(a.fTs_rms_Nm), ...
            mean(a.fTs_peak_Nm), max(a.fTs_peak_Nm), c, mean(a.fTs_rms_Nm ./ a.S_Nm)}; %#ok<AGROW>
    end
end, end
N = cell2table(rn, 'VariableNames', {'Ctrl', 'Case', 'Window', 'Type', 'S_Ta_Nm_mean', 'S_Ta_Nm_sd', 'fTs_rms_Nm_mean', 'fTs_rms_Nm_max', ...
    'fTs_peak_Nm_mean', 'fTs_peak_Nm_max', 'Lee_class', 'ratio_fTs_rms_to_S'});
writetable(N, fullfile(out, 'K2_noise.csv'));

% ---------- (4) choices ----------
rc = {};
% (4a) normalisation of the tracking error at evaluation: N.m or divided by the controller's own mean|T_ref|
for p = 1:3, for k = 1:3
    A = D(strcmp(D.Ctrl, pairs{p, 1}) & strcmp(D.Case, cases{k}), :); B = D(strcmp(D.Ctrl, pairs{p, 2}) & strcmp(D.Case, cases{k}), :);
    ws = unique(A.Window, 'stable');
    for j = 1:numel(ws)
        a = A(strcmp(A.Window, ws{j}), :); b = B(strcmp(B.Window, ws{j}), :);
        r1 = signRule(a.E_Nm - b.E_Nm); r2 = signRule(a.E_Nm ./ a.Tref_Nm - b.E_Nm ./ b.Tref_Nm);
        rc(end+1, :) = {'normalisation', [pairs{p, 1} '_vs_' pairs{p, 2}], [cases{k} ':' ws{j}], 'N.m', r1, '/mean|T_ref|', r2, double(~strcmp(r1, r2)), ...
            NaN, NaN, NaN, NaN, NaN, ''}; %#ok<AGROW>
    end
end, end
% (4b) selection rule on the CALIB common-seed points: tie band, exponent a, e_rel,max (defaults 3 %, 1, 10 %)
ref = struct('Map', 12.071915878, 'PID', 3.2241344426, 'MapPID', 2.5329654554);   % R_tb of the designs of Table 4.2 (data/*.json, ParetoCommon_select.csv)
spec = {'tie_pct', [1 3 5]; 'a', [0.5 1 2]; 'erel_max_pct', [5 10 15]};
for ic = 1:3
    Pt = readtable(fullfile(repoDir, 'Result', 'Compare', 'Pareto_common', sprintf('ParetoCommon_%s_points_s99990-s99994.csv', ctrls{ic})));
    for q = 1:3
        for v = spec{q, 2}
            o = struct('tie_pct', 3, 'a', 1, 'erel_max_pct', 10); o.(spec{q, 1}) = v;
            [k, face, nPend, undecided] = selectPoint(Pt, o);
            same = abs(Pt.Rtb(k) - ref.(ctrls{ic})) < 1e-6;
            note = ''; if nPend > 0, note = sprintf('%d front points without acceptance test', nPend); end
            if undecided, note = [note '; a point without the test has lower J: choice undecided']; end %#ok<AGROW>
            rc(end+1, :) = {'selection', ctrls{ic}, sprintf('%s=%g', spec{q, 1}, v), face, '', '', '', double(~same), ...
                Pt.Rtb(k), Pt.Stb(k), Pt.erel_max(k), Pt.PM(k), nPend, note}; %#ok<AGROW>
        end
    end
end
Ch = cell2table(rc, 'VariableNames', {'Choice', 'Subject', 'Setting', 'Value1', 'Result1', 'Value2', 'Result2', 'Changed', ...
    'Rtb', 'Stb', 'erel_max', 'PM_deg', 'n_pending', 'Note'});
writetable(Ch, fullfile(out, 'K2_choices.csv'));

% ---------- (5) text ----------
L = {sprintf('K2 summary, %s, seeds %d-%d; sources K2_perception.csv, K2_noise.csv, K2_choices.csv', datestr(now, 'yyyy-mm-dd HH:MM'), min(seeds), max(seeds))};
L{end+1} = 'Whole case: pair, case, mean|T_ref|, dE N.m mean [min, max], (4.12) % mean [min, max], dE as % of |T_ref|, rule, JND lo %, ratio | Delta S % [min, max] rule | Delta fast T_s RMS % [min, max] rule | d peak fast T_s';
q = P(strcmp(P.Window, 'whole case'), :);
for i = 1:height(q)
    L{end+1} = sprintf('  %-14s %-7s Tref %.3f | dE %+.4f [%+.4f, %+.4f] N.m, %+.2f %% [%+.2f, %+.2f], %+.2f %% of Tref, %s, JND %.1f %%, ratio %.3f | dS %+.2f [%+.2f, %+.2f] %s | dfTs %+.2f [%+.2f, %+.2f] %s | dpeak %+.4f %s', ...
        q.Pair{i}, q.Case{i}, q.Tref_Nm(i), q.dE_Nm_mean(i), q.dE_Nm_min(i), q.dE_Nm_max(i), q.Delta_E_pct_mean(i), q.Delta_E_pct_min(i), q.Delta_E_pct_max(i), ...
        q.dE_pct_of_Tref(i), q.dE_rule{i}, q.JND_lo_pct(i), q.ratio_to_JND_lo(i), q.Delta_S_pct_mean(i), q.Delta_S_pct_min(i), q.Delta_S_pct_max(i), q.S_rule{i}, ...
        q.Delta_fTs_rms_pct_mean(i), q.Delta_fTs_rms_pct_min(i), q.Delta_fTs_rms_pct_max(i), q.fTs_rms_rule{i}, q.dfTs_peak_Nm_mean(i), q.fTs_peak_rule{i}); %#ok<AGROW>
end
L{end+1} = 'Hold windows: pair, window, |T_ref|, eps A, eps B, d eps pts [min, max], d e N.m, rule, JND band, class, ratio to JND lo';
q = P(strcmp(P.Type, 'hold'), :);
for i = 1:height(q)
    L{end+1} = sprintf('  %-14s %-7s %-12s Tref %.2f | eps %+.2f vs %+.2f | d %+.3f [%+.3f, %+.3f] pts, %+.4f N.m, %s | JND %.1f-%.1f %% -> %s, ratio %.4f', ...
        q.Pair{i}, q.Case{i}, q.Window{i}, q.Tref_Nm(i), q.eps_A_pct(i), q.eps_B_pct(i), q.deps_pts_mean(i), q.deps_pts_min(i), q.deps_pts_max(i), q.de_Nm_mean(i), ...
        q.main_rule{i}, q.JND_lo_pct(i), q.JND_hi_pct(i), q.perception_class{i}, q.ratio_to_JND_lo(i)); %#ok<AGROW>
end
for p = 1:3
    nm = [pairs{p, 1} '_vs_' pairs{p, 2}]; q = P(strcmp(P.Pair, nm) & strcmp(P.Type, 'hold'), :);
    L{end+1} = sprintf('Hold windows %s: %d windows, classes below %d, within %d, above %d, outside 1-5 N.m %d; rule higher %d lower %d tie %d; max |d eps| %.3f pts; max ratio %.4f', nm, height(q), ...
        sum(strcmp(q.perception_class, 'below')), sum(strcmp(q.perception_class, 'within')), sum(strcmp(q.perception_class, 'above')), sum(strcmp(q.perception_class, 'outside')), ...
        sum(strcmp(q.main_rule, 'higher')), sum(strcmp(q.main_rule, 'lower')), sum(strcmp(q.main_rule, 'tie')), max(abs(q.deps_pts_mean)), max(q.ratio_to_JND_lo)); %#ok<AGROW>
    q = P(strcmp(P.Pair, nm) & strcmp(P.Type, 'dynamic'), :);
    L{end+1} = sprintf('Dynamic windows %s: %d windows; |dE| as %% of |T_ref| max %.2f; ratio to JND lo max %.3f (indicator only); rule higher %d lower %d tie %d', nm, height(q), ...
        max(abs(q.dE_pct_of_Tref)), max(q.ratio_to_JND_lo), sum(strcmp(q.dE_rule, 'higher')), sum(strcmp(q.dE_rule, 'lower')), sum(strcmp(q.dE_rule, 'tie'))); %#ok<AGROW>
end
L{end+1} = 'Noise: controller, case, S on T_a mean, fast T_s RMS mean, peak max (whole case); hold windows: peak max, Lee classes';
for ic = 1:3, for k = 1:3
    q = N(strcmp(N.Ctrl, ctrls{ic}) & strcmp(N.Case, cases{k}), :); w = q(strcmp(q.Window, 'whole case'), :); h = q(strcmp(q.Type, 'hold'), :);
    s = sprintf('  %-7s %-7s S %.4f | fast T_s RMS %.4f peak %.3f N.m (whole, report only)', ctrls{ic}, cases{k}, w.S_Ta_Nm_mean, w.fTs_rms_Nm_mean, w.fTs_peak_Nm_max);
    if ~isempty(h), s = sprintf('%s | hold: peak max %.4f N.m, below %d within %d above %d', s, max(h.fTs_peak_Nm_max), sum(strcmp(h.Lee_class, 'below')), ...
            sum(strcmp(h.Lee_class, 'within')), sum(strcmp(h.Lee_class, 'above'))); end
    L{end+1} = s; %#ok<AGROW>
end, end
q = Ch(strcmp(Ch.Choice, 'normalisation'), :);
L{end+1} = sprintf('Choice normalisation: %d of %d pair x window comparisons change their rule', sum(q.Changed), height(q));
for i = find(q.Changed)', L{end+1} = sprintf('  changed: %s %s: %s -> %s', q.Subject{i}, q.Setting{i}, q.Result1{i}, q.Result2{i}); end %#ok<AGROW>
q = Ch(strcmp(Ch.Choice, 'selection'), :);
for i = 1:height(q)
    L{end+1} = sprintf('Choice selection %-7s %-17s face %-4s R_tb %.4f S_tb %.4f e_rel %.2f PM %.2f changed %d %s', q.Subject{i}, q.Setting{i}, q.Value1{i}, q.Rtb(i), q.Stb(i), ...
        q.erel_max(i), q.PM_deg(i), q.Changed(i), q.Note{i}); %#ok<AGROW>
end
fid = fopen(fullfile(out, 'K2_summary.txt'), 'w'); fprintf(fid, '%s\n', L{:}); fclose(fid); fprintf('%s\n', L{:});

% ---------- (6) figure (labels in Vietnamese for the thesis) ----------
f = figure('Visible', 'off', 'Position', [50 50 1150 780]);
tiledlayout(2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
col = [0 0 0; 0.55 0.35 0.65; 0.55 0.55 0.55];
H = P(strcmp(P.Pair, 'MapPID_vs_PID') & strcmp(P.Type, 'hold'), :); n = height(H); x = 1:n; lab = cell(n, 1);
for j = 1:n
    tok = regexp(H.Window{j}, '^v(\d+)a(\d)p(\d+)([lr])$', 'tokens', 'once');
    if ~isempty(tok), lab{j} = sprintf('STEADY %s km/h %s.%s g', tok{1}, tok{2}, tok{3}); else, lab{j} = ['SLIP ' strrep(H.Window{j}, '_', '\_')]; end
end
ax1 = nexttile; hold on; grid on;
for j = 1:n
    if ~isnan(H.JND_lo_pct(j)), patch(j + [-0.45 0.45 0.45 -0.45], [H.JND_lo_pct(j) H.JND_lo_pct(j) H.JND_hi_pct(j) H.JND_hi_pct(j)], [0.85 0.85 0.85], ...
            'EdgeColor', 'none', 'HandleVisibility', 'off'); end
end
pl = {'MapPID so với PID', 'MapPID so với Map', 'PID so với Map'}; mk = {'o', 's', '^'};
for p = 1:3
    q = P(strcmp(P.Pair, [pairs{p, 1} '_vs_' pairs{p, 2}]) & strcmp(P.Type, 'hold'), :);
    plot(x + (p - 2) * 0.22, max(abs(q.deps_pts_mean), 1e-3), mk{p}, 'Color', col(p, :), 'MarkerFaceColor', col(p, :), 'MarkerSize', 6, 'DisplayName', pl{p});
end
set(ax1, 'YScale', 'log', 'XTick', x, 'XTickLabel', {}, 'XLim', [0.4 n + 0.6], 'YLim', [1e-3 200]);
ylabel('|\Delta\epsilon_w| (điểm %)');
legend('Location', 'south', 'Orientation', 'horizontal');
title('(a) Chênh lệch độ lệch có dấu \epsilon_w giữa hai bộ ở các cửa sổ giữ (trung bình năm seed); dải xám: ngưỡng phân biệt của [26]', 'FontWeight', 'normal');
ax2 = nexttile; hold on; grid on;
cc = [0.85 0.33 0.10; 0 0.45 0.74; 0.47 0.67 0.19];
for ic = 1:3
    q = N(strcmp(N.Ctrl, ctrls{ic}) & strcmp(N.Type, 'hold'), :);
    plot(x + (ic - 2) * 0.22, q.fTs_peak_Nm_max, mk{ic}, 'Color', cc(ic, :), 'MarkerFaceColor', cc(ic, :), 'MarkerSize', 6, 'DisplayName', ctrls{ic});
end
yline(0.2, 'k--', 'mốc 0.2 N·m [7]', 'LabelHorizontalAlignment', 'left', 'LabelVerticalAlignment', 'bottom', 'HandleVisibility', 'off');
yline(0.3, 'k-.', 'mốc 0.3 N·m [2]', 'LabelHorizontalAlignment', 'left', 'LabelVerticalAlignment', 'top', 'HandleVisibility', 'off');
set(ax2, 'YScale', 'log', 'XTick', x, 'XTickLabel', lab, 'XTickLabelRotation', 50, 'XLim', [0.4 n + 0.6], 'YLim', [1e-3 1]);
ylabel('Đỉnh phần nhanh của T_s (N·m)');
legend('Location', 'north', 'Orientation', 'horizontal');
title('(b) Đỉnh phần nhanh của mô-men thanh xoắn (lọc cao qua 5 Hz) ở các cửa sổ giữ, lớn nhất trên năm seed', 'FontWeight', 'normal');
exportgraphics(f, fullfile(out, 'K2_perception.png'), 'Resolution', 150); close(f);
end

function [k, face, nPend, undecided] = selectPoint(Pt, o)
%SELECTPOINT Selection of compare_pareto_common (rule 0(e), 10.1.3) with the tie band, exponent and e_rel threshold as options.
%   Fronts use only the stored acceptance (margin) results; a front point without a result is counted as pending and left out.
aliveS = Pt.complete == 1 & Pt.valid == 1 & Pt.in_set == 1;
aliveF = aliveS & Pt.erel_max <= o.erel_max_pct;
[frF, pF] = frontOf(Pt, aliveF); [frS, pS] = frontOf(Pt, aliveS);
if any(frF) || any(pF), face = 'full'; fr = frF; pe = pF; else, face = 'safe'; fr = frS; pe = pS; end
J = Pt.Rtb .^ o.a .* Pt.Stb; idx = find(fr);
tie = idx(J(idx) <= (1 + o.tie_pct / 100) * min(J(idx)));
[~, q] = max(Pt.PM(tie)); k = tie(q);
nPend = nnz(pe); undecided = any(J(pe) <= (1 + o.tie_pct / 100) * J(k));
end

function [front, pending] = frontOf(A, alive)
fail = false(height(A), 1);
while true
    F = paretoMask(A.Rtb, A.Stb, alive & ~fail);
    nf = F & A.margin_done == 1 & A.margin_pass ~= 1;
    if ~any(nf), break; end
    fail = fail | nf;
end
pending = F & A.margin_done ~= 1; front = F & ~pending;
end

function F = paretoMask(R, S, alive)
F = false(numel(R), 1); ia = find(alive);
for q = 1:numel(ia)
    i = ia(q); dom = alive & R <= R(i) & S <= S(i) & (R < R(i) | S < S(i)); dom(i) = false; F(i) = ~any(dom);
end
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

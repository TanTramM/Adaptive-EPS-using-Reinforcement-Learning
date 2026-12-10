function run_review_checks(stage)
%RUN_REVIEW_CHECKS Additional report-only runs R0-R5 of Documents/Shared/kehoach/KeHoach_ChayThem_PhanBien_eng.md (R6 is run_golf_review.m).
%
%   run_review_checks('R0')   reproduction checks R0a (Map SSW), R0b (MapPID SSW) at seed 99999 and R0c (Map CALIB seed 99990)
%   run_review_checks('R1')   MapPID without the map branch (R1a, five seeds) and PID with the MapPID gains (R1b, seed 99999)
%   run_review_checks('R2')   branch logging of MapPID and PID on SLIP, seed 99999, nominal and T_f = 0
%   run_review_checks('R3')   controller delay 0-10 ms on CALIB, seed 99990, three controllers
%   run_review_checks('R4')   friction smoothing coefficient c = 30, 300, 1000 (CALIB five seeds; SSW for 300 and 1000)
%   run_review_checks('R5')   assist limit variants R5a (40 N.m flat) and R5b (no dip at 20, 25 km/h), SSW, five seeds
%   run_review_checks('all')  R0 .. R5 in this order (resumable: finished runs are skipped)
%
%   Nothing outside Result/Compare/Review/ is written; no model or json file is changed (variables are set in the base workspace or with
%   setVariable only). Machine hygiene as in run_friction_check.m.
if nargin < 1, stage = 'all'; end
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
addpath(fullfile(modelDir, 'shared')); setup_paths;
addpath(fullfile(modelDir, 'VDB', 'Blocks', 'script'));
use_sim_tmp();
cache = 'D:\sim_cache\review'; if ~isfolder(cache), mkdir(cache); end
Simulink.fileGenControl('set', 'CacheFolder', cache, 'CodeGenFolder', cache, 'createDir', true);
tmp = 'D:\sim_tmp\review'; if ~isfolder(tmp), mkdir(tmp); end
setenv('TEMP', tmp); setenv('TMP', tmp);

ctx.root = fullfile(repoDir, 'Result', 'Compare', 'Review');
if ~isfolder(ctx.root), mkdir(ctx.root); end
ctx.repo = repoDir; ctx.model = modelDir;
ctx.progress = fullfile(ctx.root, 'Review_progress.txt');
ctx.loader = struct('Map', 'load_map', 'PID', 'load_pid', 'MapPID', 'load_mappid');
ctx.ctrls = {'Map', 'PID', 'MapPID'};
logLine(ctx.progress, sprintf('%s START stage=%s', stamp(), stage));
if any(strcmp(stage, {'R0', 'all'})), stageR0(ctx); end
if any(strcmp(stage, {'R1', 'all'})), stageR1(ctx); end
if any(strcmp(stage, {'R2', 'all'})), stageR2(ctx); end
if any(strcmp(stage, {'R3', 'all'})), stageR3(ctx); end
if any(strcmp(stage, {'R5', 'all'})), stageR5(ctx); end
if any(strcmp(stage, {'R4', 'all'})), stageR4(ctx); end
logLine(ctx.progress, sprintf('%s FINISHED stage=%s', stamp(), stage));
end

%% ---------------------------------------------------------------- R0
function stageR0(ctx)
    d = fullfile(ctx.root, 'R0'); if ~isfolder(d), mkdir(d); end
    seed = 99999; sens = sensor_tag(seed); out = '';
    letters = 'ab';
    for k = 1:2
        if k == 2, ctrl = 'MapPID'; else, ctrl = 'Map'; end
        f = fullfile(d, sprintf('%s_metrics_%s.csv', ctrl, sens));
        if ~isfile(f), runSSW(ctx, ctrl, seed, d, []); end
        A = readtable(f); B = readtable(fullfile(ctx.repo, 'Result', 'Controllers', ctrl, 'Cases_ssw', sprintf('%s_metrics_%s.csv', ctrl, sens)));
        rel = maxRel(A, B);
        out = [out sprintf('R0%s %s: largest relative difference %.3g (threshold 1e-6)\n', letters(k),ternary(rel <= 1e-6, 'PASS', 'FAIL'), rel)]; %#ok<AGROW>
        if rel > 1e-6, finishR0(ctx, out); error('run_review_checks:R0', 'R0 fails for %s', ctrl); end
    end
    % R0c: CALIB of Map, seed 99990, must give erel_max 26.0407 %
    f = fullfile(d, 'R0c_Map_CALIB_s99990.csv');
    if ~isfile(f)
        checkDisk(ctx.progress); evalin('base', [ctx.loader.Map ';']);
        [~, m] = calib_run('Model_Map', 99990, []); Simulink.sdi.clear;
        writetable(table(m.erel, m.R, m.S, 'VariableNames', {'erel', 'R', 'S'}), f);
    end
    T = readtable(f); ok = abs(T.erel - 26.0407) < 5e-4;
    out = [out sprintf('R0c %s: Map CALIB seed 99990 erel_max %.4f %% (expected 26.0407)\n', ternary(ok, 'PASS', 'FAIL'), T.erel)];
    finishR0(ctx, out);
    if ~ok, error('run_review_checks:R0', 'R0c fails'); end
end
function finishR0(ctx, out)
    fid = fopen(fullfile(ctx.root, 'R0', 'Review_R0.txt'), 'w'); fprintf(fid, '%s', out); fclose(fid);
    logLine(ctx.progress, [stamp() ' ' strtrim(strrep(out, newline, ' | '))]);
end

%% ---------------------------------------------------------------- R1
function stageR1(ctx)
    assertR0(ctx);
    d = fullfile(ctx.root, 'R1'); if ~isfolder(d), mkdir(d); end
    dA = fullfile(d, 'R1a'); if ~isfolder(dA), mkdir(dA); end
    for seed = 99995:99999
        runSSW(ctx, 'MapPID', seed, dA, @(~) assignin('base', 'MapPID_table', zeros(size(evalin('base', 'MapPID_table')))));
    end
    dB = fullfile(d, 'R1b'); if ~isfolder(dB), mkdir(dB); end
    runSSW(ctx, 'PID', 99999, dB, @prepR1b);
    % comparison of R1a (seed 99999) and R1b
    a = readtable(fullfile(dA, 'MapPID_metrics_s99999.csv')); b = readtable(fullfile(dB, 'PID_metrics_s99999.csv'));
    w = strcmp(a.Window, 'whole case');
    msg = sprintf('R1b vs R1a seed 99999, RMS_eT whole case (STEADY, SLIP, WEAVE): R1a %s, R1b %s, largest relative difference over all columns %.3g', ...
        mat2str(a.RMS_eT_Nm(w)', 6), mat2str(b.RMS_eT_Nm(w)', 6), maxRel(a, b));
    logLine(ctx.progress, [stamp() ' ' msg]);
    summarizeR1(ctx);
end
function prepR1b(~)
    for nm = {'Kp', 'Ki', 'Kd', 'Tf', 'Kaw'}
        assignin('base', ['PID_' nm{1}], evalin('base', ['MapPID_' nm{1}]));
    end
end
function summarizeR1(ctx)
    d = fullfile(ctx.root, 'R1'); seeds = 99995:99999;
    P = zeros(numel(seeds), 3); M = P; A = P; names = {};
    for i = 1:numel(seeds)
        s = sensor_tag(seeds(i));
        rp = readtable(fullfile(ctx.repo, 'Result', 'Controllers', 'PID', 'Cases_ssw', sprintf('PID_metrics_%s.csv', s)));
        rm = readtable(fullfile(ctx.repo, 'Result', 'Controllers', 'MapPID', 'Cases_ssw', sprintf('MapPID_metrics_%s.csv', s)));
        ra = readtable(fullfile(d, 'R1a', sprintf('MapPID_metrics_%s.csv', s)));
        w = strcmp(rp.Window, 'whole case'); P(i, :) = rp.RMS_eT_Nm(w)'; M(i, :) = rm.RMS_eT_Nm(w)'; A(i, :) = ra.RMS_eT_Nm(w)';
        if i == 1
            win = rp.Window; cs = rp.Case; wi = strcmp(cs, 'WEAVE') & ~w; names = win(wi); WP = zeros(numel(seeds), nnz(wi)); WM = WP; WA = WP;
        end
        wi = strcmp(rp.Case, 'WEAVE') & ~strcmp(rp.Window, 'whole case');
        WP(i, :) = rp.RMS_eT_Nm(wi)'; WM(i, :) = rm.RMS_eT_Nm(wi)'; WA(i, :) = ra.RMS_eT_Nm(wi)';
    end
    f = (A - P) ./ (M - P);                                   % share of the MapPID-PID gap reproduced without the map branch
    fw = (WA - WP) ./ (WM - WP);
    T = table(seeds', P(:, 3), M(:, 3), A(:, 3), f(:, 3), 'VariableNames', {'seed', 'ERMS_WEAVE_PID', 'ERMS_WEAVE_MapPID', 'ERMS_WEAVE_R1a', 'f_WEAVE'});
    writetable(T, fullfile(d, 'R1_table_whole.csv'));
    Tw = array2table([mean(fw, 1); std(fw, 0, 1); min(fw, [], 1); max(fw, [], 1)], 'VariableNames', matlab.lang.makeValidName(names'), 'RowNames', {'mean', 'sd', 'min', 'max'});
    writetable(Tw, fullfile(d, 'R1_table_windows_f.csv'), 'WriteRowNames', true);
    logLine(ctx.progress, sprintf('%s R1 f(WEAVE whole) per seed %s (>=0.8 all: PID gains; <=0.2 all: map interaction)', stamp(), mat2str(f(:, 3)', 3)));
end

%% ---------------------------------------------------------------- R2
function stageR2(ctx)
    assertR0(ctx);
    d = fullfile(ctx.root, 'R2'); if ~isfolder(d), mkdir(d); end
    seed = 99999; sens = sensor_tag(seed);
    TC = make_cases('SSW'); S = TC(strcmp({TC.tag}, 'SLIP')); noiseVars = sensor_noise_vars(seed);
    for ic = [3 2]
        ctrl = ctx.ctrls{ic};
        for tf0 = [0 1]
            tag = ternary(tf0 == 0, 'nom', 'Tf0');
            f = fullfile(d, sprintf('%s_SLIP_branch_%s_%s.csv', ctrl, tag, sens));
            if isfile(f), continue; end
            checkDisk(ctx.progress); t0 = tic;
            evalin('base', [ctx.loader.(ctrl) ';']);
            if tf0, assignin('base', 'T_f', 0); evalin('base', 'load_derived;'); end
            mdl = ['Model_' ctrl]; load_system(mdl);
            b = sprintf('%s/%s/%s', mdl, mdl, ctrl);
            if strcmp(ctrl, 'MapPID')
                src = {'u_map', [b '/Cal u_map']; 'u_P', [b '/Prod_P']; 'u_I', [b '/Int_uI']; 'u_D', [b '/Sum_d']; 'T_a_cmd_port', [b '/Sum_Ta']};
            else
                src = {'u_P', [b '/Prod_P']; 'u_I', [b '/Int_uI']; 'u_D', [b '/Sum_d']; 'T_a_cmd_port', [b '/Sum_Ta']};
            end
            try
                set_param(mdl, 'SignalLogging', 'on');
                for k = 1:size(src, 1)
                    ph = get_param(src{k, 2}, 'PortHandles');
                    set_param(ph.Outport(1), 'DataLogging', 'on', 'DataLoggingNameMode', 'Custom', 'DataLoggingName', src{k, 1});
                end
                so = runCase(mdl, S, noiseVars);
                L = collect(so, S, {'T_s', 'T_d_ref', 'e_T'}, 'linear'); L.T_a = collect(so, S, {'T_a'}, 'previous').T_a;
                ls = so.get('logsout');
                for k = 1:size(src, 1), L.(src{k, 1}) = holdOn(ls.get(src{k, 1}).Values, S.t); end
                Simulink.sdi.clear; close_system(mdl, 0);
            catch ME
                try close_system(mdl, 0); catch, end
                logLine(ctx.progress, sprintf('%s R2 %s %s FAILED to log branches: %s', stamp(), ctrl, tag, ME.message)); continue
            end
            Tamax = interp1(evalin('base', 'Tamax_v_bp_ms'), evalin('base', 'Tamax_table'), S.v, 'linear', 'extrap');
            vars = {'t', 'v', 'mu', 'T_s', 'T_d_ref', 'e_T', 'u_P', 'u_I', 'u_D', 'T_a_cmd', 'T_a', 'Tamax'}; cols = {S.t, S.v, S.mu, L.T_s, L.T_d_ref, L.e_T, L.u_P, L.u_I, L.u_D, L.T_a_cmd_port, L.T_a, Tamax};
            if isfield(L, 'u_map'), vars = [vars {'u_map'}]; cols = [cols {L.u_map}]; end
            writetable(table(cols{:}, 'VariableNames', vars), f);
            logLine(ctx.progress, sprintf('%s DONE R2 %s %s %.0f s', stamp(), ctrl, tag, toc(t0)));
        end
    end
    summarizeR2(ctx, S);
end
function summarizeR2(ctx, S)
    d = fullfile(ctx.root, 'R2'); sens = sensor_tag(99999); rows = {};
    seg = {'before 51.5 s (speed ramps)', 2, 51.5; 'friction stair 51.5-66.5 s', 51.5, 66.5; 'after 66.5 s (return, puddle)', 66.5, 100};
    for ctrl = {'MapPID', 'PID'}
        for tag = {'nom', 'Tf0'}
            f = fullfile(d, sprintf('%s_SLIP_branch_%s_%s.csv', ctrl{1}, tag{1}, sens));
            if ~isfile(f), continue; end
            T = readtable(f); t = T.t;
            for k = 1:size(seg, 1)
                m = t >= seg{k, 2} & t < seg{k, 3};
                rows(end + 1, :) = {ctrl{1}, tag{1}, seg{k, 1}, sqrt(mean(T.e_T(m).^2)), NaN, NaN, NaN, NaN, NaN}; %#ok<AGROW>
            end
            for t0 = [66.5 87]
                m = t >= t0 & t <= t0 + 3; i0 = find(t >= t0 - 0.05, 1); i2 = find(t >= t0 + 2, 1);
                [pk, ip] = max(abs(T.e_T(m))); tm = t(m); tpk = tm(ip) - t0;
                uI = T.u_I; uI0 = uI(i0); uI2 = uI(i2); span = uI2 - uI0;
                j = find(abs(uI(t >= t0)  - uI0) >= 0.9 * abs(span), 1); t90 = ternary(isempty(j), NaN, (j - 1) * 0.001);
                mm = t >= t0 & t <= t0 + tpk; satFrac = mean(abs(T.T_a_cmd(mm)) >= T.Tamax(mm));
                rows(end + 1, :) = {ctrl{1}, tag{1}, sprintf('mu step at %.1f s', t0), pk, tpk, uI2 - uI0, t90, satFrac, T.u_I(find(t >= t0 + tpk, 1)) - uI0}; %#ok<AGROW>
            end
        end
    end
    if isempty(rows), return; end
    R = cell2table(rows, 'VariableNames', {'ctrl', 'variant', 'item', 'ERMS_or_peak_abs_eT', 'time_of_peak_s', 'uI_change_0to2s', 'time_uI_90pct_s', 'frac_cmd_at_limit_until_peak', 'uI_change_at_peak'});
    writetable(R, fullfile(d, 'R2_table.csv'));
end

%% ---------------------------------------------------------------- R3
function stageR3(ctx)
    assertR0(ctx);
    d = fullfile(ctx.root, 'R3'); if ~isfolder(d), mkdir(d); end
    f = fullfile(d, 'R3_delay_CALIB_s99990.csv'); delays = [0 2 3 4 6 8 10] / 1000; seed = 99990;
    if isfile(f), R = readtable(f); else, R = table(); end
    for ic = 1:3
        ctrl = ctx.ctrls{ic};
        for dl = delays
            if ~isempty(R) && any(strcmp(R.ctrl, ctrl) & abs(R.delay_ms - 1000 * dl) < 1e-9), continue; end
            checkDisk(ctx.progress); t0 = tic;
            evalin('base', [ctx.loader.(ctrl) ';']);
            fin = true;
            try
                [~, m] = calib_run(['Model_' ctrl], seed, struct('ctrl_delay', dl)); Rv = m.R; Sv = m.S; Ev = m.erel;
                fin = all(isfinite([Rv Sv Ev]));
            catch ME
                Rv = NaN; Sv = NaN; Ev = NaN; fin = false; logLine(ctx.progress, sprintf('%s R3 %s delay %g ms: %s', stamp(), ctrl, 1000 * dl, ME.message));
            end
            Simulink.sdi.clear;
            Rk = table({ctrl}, 1000 * dl, Rv, Sv, Ev, fin, 'VariableNames', {'ctrl', 'delay_ms', 'R', 'S', 'erel', 'finite'});
            if isempty(R), R = Rk; else, R = [R; Rk]; end %#ok<AGROW>
            writetable(R, f);
            logLine(ctx.progress, sprintf('%s DONE R3 %s delay %g ms %.0f s R %.3f S %.3f erel %.3f', stamp(), ctrl, 1000 * dl, toc(t0), Rv, Sv, Ev));
        end
        try close_system(['Model_' ctrl], 0); catch, end
    end
    summarizeR3(ctx);
end
function summarizeR3(ctx)
    d = fullfile(ctx.root, 'R3'); R = readtable(fullfile(d, 'R3_delay_CALIB_s99990.csv')); out = {};
    for ic = 1:3
        ctrl = ctx.ctrls{ic}; r = R(strcmp(R.ctrl, ctrl), :); r = sortrows(r, 'delay_ms');
        if isempty(r) || r.delay_ms(1) ~= 0, continue; end
        rho = r.R / r.R(1); ok = r.finite & rho <= 2; k = find(~ok, 1);
        lastOk = ternary(isempty(k), r.delay_ms(end), ternary(k == 1, NaN, r.delay_ms(k - 1)));
        out(end + 1, :) = {ctrl, lastOk, ternary(isempty(k), NaN, r.delay_ms(k))}; %#ok<AGROW>
        r.rho_R = rho; r.ratio_S = r.S / r.S(1);
        writetable(r, fullfile(d, sprintf('R3_%s_table.csv', ctrl)));
    end
    if ~isempty(out), writetable(cell2table(out, 'VariableNames', {'ctrl', 'largest_delay_ms_rho_le_2', 'first_failing_delay_ms'}), fullfile(d, 'R3_margin.csv')); end
end

%% ---------------------------------------------------------------- R5
function stageR5(ctx)
    assertR0(ctx);
    d = fullfile(ctx.root, 'R5'); if ~isfolder(d), mkdir(d); end
    variants = {'R5a', @(t) 40 * ones(size(t)); 'R5b', @(t) [t(3) t(3) t(3:end)]};
    for iv = 1:size(variants, 1)
        dv = fullfile(d, variants{iv, 1}); if ~isfolder(dv), mkdir(dv); end
        for ic = 1:3
            for seed = 99995:99999
                fn = variants{iv, 2};
                runSSW(ctx, ctx.ctrls{ic}, seed, dv, @(~) assignin('base', 'Tamax_table', fn(evalin('base', 'Tamax_table'))));
            end
        end
    end
    summarizeSSW(ctx, 'R5', {'R5a', 'R5b'});
end

%% ---------------------------------------------------------------- R4
function stageR4(ctx)
    assertR0(ctx);
    d = fullfile(ctx.root, 'R4'); if ~isfolder(d), mkdir(d); end
    f = fullfile(d, 'R4_CALIB_c.csv'); seeds = 99990:99994; cvals = [30 300 1000];
    if isfile(f), R = readtable(f); else, R = table(); end
    % solver check: Map, c = 1000, one seed; stop R4 if it is more than 5 times slower than the nominal run (about 80 s)
    for c = cvals
        for ic = 1:3
            ctrl = ctx.ctrls{ic};
            for seed = seeds
                if ~isempty(R) && any(strcmp(R.ctrl, ctrl) & R.c == c & R.seed == seed), continue; end
                checkDisk(ctx.progress); t0 = tic;
                evalin('base', [ctx.loader.(ctrl) ';']);
                try
                    [~, m] = calib_run(['Model_' ctrl], seed, struct('c', c)); Rv = m.R; Sv = m.S; Ev = m.erel; fin = true;
                catch ME
                    Rv = NaN; Sv = NaN; Ev = NaN; fin = false; logLine(ctx.progress, sprintf('%s R4 %s c %g: %s', stamp(), ctrl, c, ME.message));
                end
                Simulink.sdi.clear; el = toc(t0);
                Rk = table({ctrl}, c, seed, Rv, Sv, Ev, fin, el, 'VariableNames', {'ctrl', 'c', 'seed', 'R', 'S', 'erel', 'finite', 'seconds'});
                if isempty(R), R = Rk; else, R = [R; Rk]; end %#ok<AGROW>
                writetable(R, f);
                logLine(ctx.progress, sprintf('%s DONE R4 CALIB %s c %g seed %d %.0f s R %.3f S %.3f erel %.3f', stamp(), ctrl, c, seed, el, Rv, Sv, Ev));
                if c == 1000 && el > 400
                    logLine(ctx.progress, sprintf('%s R4 STOP: c = 1000 takes %.0f s per CALIB run (> 5 x nominal)', stamp(), el)); return
                end
            end
            try close_system(['Model_' ctrl], 0); catch, end
        end
    end
    for c = [300 1000]
        dv = fullfile(d, sprintf('c%d', c)); if ~isfolder(dv), mkdir(dv); end
        for ic = 1:3
            for seed = 99995:99999
                runSSW(ctx, ctx.ctrls{ic}, seed, dv, @(~) assignin('base', 'c', c));
            end
        end
    end
    summarizeSSW(ctx, 'R4', {'c300', 'c1000'});
end

%% ---------------------------------------------------------------- shared helpers
function runSSW(ctx, ctrl, seed, outDir, prep)
    sens = sensor_tag(seed);
    if isfile(fullfile(outDir, sprintf('%s_metrics_%s.csv', ctrl, sens))), return; end
    checkDisk(ctx.progress); t0 = tic;
    evalin('base', [ctx.loader.(ctrl) ';']);
    if ~isempty(prep), prep(0); end
    M = run_cases(ctrl, seed, 'SSW', outDir);
    Simulink.sdi.clear; try close_system(['Model_' ctrl], 0); catch, end
    w = strcmp(M.Window, 'whole case'); r = M.RMS_eT_Nm(w);
    logLine(ctx.progress, sprintf('%s DONE %s %s %s %.0f s RMS_eT STEADY %.4f SLIP %.4f WEAVE %.4f', stamp(), outDir(end-min(11, numel(outDir)-1):end), ctrl, sens, toc(t0), r(1), r(2), r(3)));
end
function summarizeSSW(ctx, tag, variants)
    % mean over five seeds of whole-case E_RMS and S per controller and variant, plus paired MapPID vs PID differences (4.12)
    d = fullfile(ctx.root, tag); rows = {};
    for iv = 1:numel(variants)
        E = zeros(5, 3, 3); Sn = E; Sat = E;
        for ic = 1:3
            for is = 1:5
                f = fullfile(d, variants{iv}, sprintf('%s_metrics_%s.csv', ctx.ctrls{ic}, sensor_tag(99994 + is)));
                if ~isfile(f), E(:) = NaN; continue; end
                M = readtable(f); w = strcmp(M.Window, 'whole case');
                E(is, :, ic) = M.RMS_eT_Nm(w)'; Sn(is, :, ic) = M.S_Nm(w)'; Sat(is, :, ic) = M.Sat_pct(w)';
            end
        end
        cs = {'STEADY', 'SLIP', 'WEAVE'};
        for k = 1:3
            dE = 100 * (E(:, k, 3) - E(:, k, 2)) ./ E(:, k, 2); dS = 100 * (Sn(:, k, 3) - Sn(:, k, 2)) ./ Sn(:, k, 2);
            rows(end + 1, :) = {variants{iv}, cs{k}, mean(E(:, k, 1)), mean(E(:, k, 2)), mean(E(:, k, 3)), mean(E(:, k, 1)) / mean(E(:, k, 3)), ...
                mean(dE), std(dE), sum(dE < 0), mean(dS), mean(Sn(:, k, 2)), mean(Sn(:, k, 3)), mean(Sat(:, k, 2)), mean(Sat(:, k, 3))}; %#ok<AGROW>
        end
    end
    R = cell2table(rows, 'VariableNames', {'variant', 'case', 'ERMS_Map', 'ERMS_PID', 'ERMS_MapPID', 'ratio_Map_over_MapPID', 'dERMS_MapPID_vs_PID_pct', 'sd_dERMS', 'seeds_MapPID_lower', ...
        'dS_MapPID_vs_PID_pct', 'S_PID', 'S_MapPID', 'Sat_pct_PID', 'Sat_pct_MapPID'});
    writetable(R, fullfile(d, sprintf('%s_summary.csv', tag)));
end
function rel = maxRel(A, B)
    assert(isequal(size(A), size(B)) && isequal(A.Window, B.Window) && isequal(A.Case, B.Case), 'metrics table layout differs');
    rel = 0;
    for k = 3:width(A)
        a = A{:, k}; b = B{:, k};
        assert(isequal(isnan(a), isnan(b)), 'NaN pattern differs in column %s', A.Properties.VariableNames{k});
        ok = ~isnan(a); r = abs(a(ok) - b(ok)) ./ max(abs(b(ok)), 1e-12);
        if ~isempty(r), rel = max(rel, max(r)); end
    end
end
function assertR0(ctx)
    f = fullfile(ctx.root, 'R0', 'Review_R0.txt');
    assert(isfile(f) && ~contains(fileread(f), 'FAIL') && contains(fileread(f), 'R0c PASS'), 'run_review_checks: run R0 first (needs PASS)');
end
function so = runCase(mdl, S, noiseVars)
    assignin('base', 'sc_theta1', [S.t S.theta1]); assignin('base', 'sc_v', [S.t S.v]); assignin('base', 'sc_mu', [S.t S.mu]);
    in = Simulink.SimulationInput(mdl);
    in = in.setModelParameter('StopTime', sprintf('%.15g', S.t(end)));
    fn = fieldnames(noiseVars);
    for k = 1:numel(fn), in = in.setVariable(fn{k}, noiseVars.(fn{k})); end
    so = sim(in);
end
function L = collect(so, S, names, method)
    for i = 1:numel(names)
        ts = so.get(['log_' names{i}]); [tu, iu] = unique(ts.Time, 'last');
        L.(names{i}) = interp1(tu, squeeze(ts.Data(iu)), S.t, method, 'extrap');
    end
end
function y = holdOn(ts, tq)
    [tu, iu] = unique(ts.Time, 'last');
    y = interp1(tu, squeeze(ts.Data(iu)), tq + 1e-9, 'previous', 'extrap');
end
function checkDisk(progress)
    freeC = java.io.File('C:\').getFreeSpace() / 2^30;
    if freeC < 10, logLine(progress, sprintf('%s STOP drive C has %.1f GB (< 10 GB)', stamp(), freeC)); error('run_review_checks: drive C below 10 GB'); end
end
function s = stamp(), s = datestr(now, 'yyyy-mm-dd HH:MM:SS'); end
function v = ternary(c, a, b), if c, v = a; else, v = b; end, end
function logLine(file, txt)
    fid = fopen(file, 'a'); fprintf(fid, '%s\n', txt); fclose(fid); fprintf('%s\n', txt);
end

function ok = robust2_check(what, seeds)
%ROBUST2_CHECK Checks of K3 (KeHoach_DoNhay_K2K3.md, sections 3.3 and 6.2). Writes Result/Compare/Robust_v2/Robust2_<what>.txt.
%
%   robust2_check('R0')            no simulation: the base-workspace variables of every variant, through the same path as robust2_run
%                                  (load_<ctrl>, assign, load_derived), against an independent computation from data/params.json
%                                  (relative error < 1e-12); every other plant variable must equal the nominal value
%   robust2_check('R1', 99999)     nom/<ctrl>_metrics_<sens>.csv equal to Result/Controllers/<ctrl>/Cases_ssw/<ctrl>_metrics_<sens>.csv
%   robust2_check('R0sweep')       as R0 for the eight trail variants of section 7; the expected t_0, e_p0, e_c are typed from the
%                                  table of section 7.2 of the plan. Writes Robust2_sweep_R0.txt.
%   robust2_check('R23sweep', seeds)  R2: every trail variant differs from nom (whole-case RMS e_T); R3: files complete
%   robust2_check('R23', seeds)    R2: load_full differs from nom (whole-case RMS e_T) for every controller and seed;
%                                  R3: every variant, controller, seed has the metrics csv (3 cases, all windows) and the three 1 ms csv
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
addpath(fullfile(modelDir, 'shared')); setup_paths;
if nargin < 2 || isempty(seeds), seeds = 99995:99999; end
rootDir = fullfile(repoDir, 'Result', 'Compare', 'Robust_v2');
if ~isfolder(rootDir), mkdir(rootDir); end
ctrls = {'Map', 'PID', 'MapPID'}; loader = struct('Map', 'load_map', 'PID', 'load_pid', 'MapPID', 'load_mappid');
lines = {sprintf('%s robust2_check %s', datestr(now, 'yyyy-mm-dd HH:MM'), what)};
ok = true;
switch what
    case {'R0', 'R0sweep'}
        % name, t_0 [m], e_p0 [m] (section 7.2 of the plan)
        tab = {'t0_m50', 0.0125, 0.0355; 't0_m25', 0.01875, 0.04175; 't0_p25', 0.03125, 0.05425; 't0_p50', 0.0375, 0.0605; ...
               'ec_m50', 0.025, 0.0365; 'ec_m25', 0.025, 0.04225; 'ec_p25', 0.025, 0.05375; 'ec_p50', 0.025, 0.0595};
        if strcmp(what, 'R0'), vlist = robust2_variants(); else, vlist = robust2_variants('sweep'); end
        raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
        nomv = struct();
        for blk = {'cum1', 'cum2', 'cum3'}
            fn = fieldnames(raw.(blk{1}));
            for i = 1:numel(fn)
                if isfield(raw.(blk{1}).(fn{i}), 'value'), nomv.(fn{i}) = raw.(blk{1}).(fn{i}).value; end
            end
        end
        vars = fieldnames(nomv)'; vars = [vars, {'F_zf', 'F_zr', 'e_c'}];
        P = robust2_variants('payload');
        for ic = 1:numel(ctrls)
            for vn = vlist
                ex = nomv;
                it = strcmp(tab(:, 1), vn{1});
                if any(it), ex.t_0 = tab{it, 2}; ex.e_p0 = tab{it, 3}; end
                if strcmp(vn{1}, 'load_full')        % independent re-computation of section 3.2 of the plan
                    L = nomv.l_f + nomv.l_r; M2 = nomv.m + sum(P.items(:, 1));
                    lf2 = (nomv.m * nomv.l_f + P.items(:, 1)' * P.items(:, 2)) / M2;
                    ex.Iz = nomv.Iz + nomv.m * (lf2 - nomv.l_f)^2 + P.items(:, 1)' * (P.items(:, 2) - lf2).^2;
                    k = @(F) sin(2 * atan(F / (2.130 * 4000)));
                    ex.C_alpha_f = nomv.C_alpha_f * k(M2 * nomv.g * (L - lf2) / L / 2) / k(nomv.m * nomv.g * nomv.l_r / L / 2);
                    ex.C_r = nomv.C_r * k(M2 * nomv.g * lf2 / L / 2) / k(nomv.m * nomv.g * nomv.l_f / L / 2);
                    ex.m = M2; ex.l_f = lf2; ex.l_r = L - lf2;
                end
                ex.F_zf = ex.m * ex.g * ex.l_r / (ex.l_f + ex.l_r); ex.F_zr = ex.m * ex.g * ex.l_f / (ex.l_f + ex.l_r); ex.e_c = ex.e_p0 - ex.t_0;
                evalin('base', [loader.(ctrls{ic}) ';']);
                A = robust2_variants(vn{1});
                for j = 1:size(A, 1), assignin('base', A{j, 1}, A{j, 2}); end
                evalin('base', 'load_derived;');
                bad = {}; vals = {};
                for i = 1:numel(vars)
                    got = evalin('base', vars{i});
                    if abs(got - ex.(vars{i})) > 1e-12 * max(abs(ex.(vars{i})), eps), bad{end+1} = vars{i}; end %#ok<AGROW>
                    vals{end+1} = sprintf('%s=%.10g', vars{i}, got); %#ok<AGROW>
                end
                if ~isempty(bad), ok = false; end
                lines{end+1} = sprintf('%-7s %-10s %s | %s', ctrls{ic}, vn{1}, ternary(isempty(bad), 'OK', ['FAIL ' strjoin(bad, ',')]), strjoin(vals, ' ')); %#ok<AGROW>
            end
        end
    case 'R1'
        for ic = 1:numel(ctrls)
            for s = seeds
                sens = sensor_tag(s);
                f1 = fullfile(rootDir, 'nom', sprintf('%s_metrics_%s.csv', ctrls{ic}, sens));
                f0 = fullfile(result_dir(ctrls{ic}, 'CasesSSW'), sprintf('%s_metrics_%s.csv', ctrls{ic}, sens));
                if ~isfile(f1) || ~isfile(f0), lines{end+1} = sprintf('%-7s %s MISSING %s', ctrls{ic}, sens, ternary(isfile(f1), f0, f1)); ok = false; continue; end %#ok<AGROW>
                A = readtable(f1); B = readtable(f0);
                num = varfun(@isnumeric, A, 'OutputFormat', 'uniform');
                a = table2array(A(:, num)); b = table2array(B(:, num));
                same = isequal(size(a), size(b)) && isequal(A.Case, B.Case) && isequal(A.Window, B.Window);
                d = NaN; if same, d = max(abs(a(:) - b(:)) ./ max(abs(b(:)), 1e-9), [], 'omitnan'); end
                pass = same && d < 1e-6; ok = ok && pass;
                lines{end+1} = sprintf('%-7s %s max relative difference %.3g %s', ctrls{ic}, sens, d, ternary(pass, 'OK', 'FAIL')); %#ok<AGROW>
            end
        end
    case {'R23', 'R23sweep'}
        if strcmp(what, 'R23'), others = {'load_full'}; else, others = robust2_variants('sweep'); end
        cases = {'STEADY', 'SLIP', 'WEAVE'};
        for ic = 1:numel(ctrls)
            for s = seeds
                sens = sensor_tag(s); r = struct();
                for vn = [{'nom'}, others]
                    f = fullfile(rootDir, vn{1}, sprintf('%s_metrics_%s.csv', ctrls{ic}, sens));
                    miss = ~isfile(f);
                    for c = cases, miss = miss || ~isfile(fullfile(rootDir, vn{1}, 'sig1ms', sprintf('%s_%s_sig1ms_%s.csv', ctrls{ic}, c{1}, sens))); end
                    if miss, lines{end+1} = sprintf('R3 %-7s %-10s %s MISSING', ctrls{ic}, vn{1}, sens); ok = false; r.(vn{1}) = NaN(3, 1); continue; end %#ok<AGROW>
                    M = readtable(f);
                    if ~all(ismember(cases, M.Case)) || any(isnan(M.RMS_eT_Nm)), lines{end+1} = sprintf('R3 %-7s %-10s %s INCOMPLETE', ctrls{ic}, vn{1}, sens); ok = false; end %#ok<AGROW>
                    r.(vn{1}) = M.RMS_eT_Nm(strcmp(M.Window, 'whole case'));
                end
                for vn = others
                    differ = all(abs(r.(vn{1}) - r.nom) > 0);
                    ok = ok && differ;
                    lines{end+1} = sprintf('R2 %-7s %s RMS e_T nom %s %s %s %s', ctrls{ic}, sens, mat2str(r.nom', 5), vn{1}, mat2str(r.(vn{1})', 5), ternary(differ, 'OK', 'FAIL')); %#ok<AGROW>
                end
            end
        end
    otherwise
        error('robust2_check: what must be R0, R0sweep, R1, R23 or R23sweep');
end
lines{end+1} = sprintf('[robust2_check] %s %s', what, ternary(ok, 'PASS', 'FAIL'));
out = strrep(strrep(what, 'R0sweep', 'sweep_R0'), 'R23sweep', 'sweep_R23');
fid = fopen(fullfile(rootDir, sprintf('Robust2_%s.txt', out)), 'w'); fprintf(fid, '%s\n', lines{:}); fclose(fid);
fprintf('%s\n', lines{:});
end

function s = ternary(c, a, b)
    if c, s = a; else, s = b; end
end

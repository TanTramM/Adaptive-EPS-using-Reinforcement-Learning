function analyze_pil()
%ANALYZE_PIL Tables of the PIL experiment (set SSW, seed 99999), built only from the csv files in PIL/results/ and the thesis
%   folders Result/Controllers/<Ctrl>/Cases_ssw (read only). Descriptive: no pass/fail thresholds.
%
%   analyze_pil
%
% Writes in PIL/results/:
%   PIL_milcheck_s99999.csv      MIL rerun here minus the thesis metrics (largest absolute difference per case, all numeric columns)
%   PIL_closedloop_s99999.csv    E_RMS (RMS_eT_Nm) and S (S_Nm) of every mode, relative change vs MIL, largest window difference
%   PIL_ranking_s99999.csv       order of Map, PID, MapPID (smallest first) per case, metric and mode
%   PIL_tasample_s99999.csv      closed-loop T_a minus MIL T_a at the saved samples (every 10 ms)
% Plan: PIL/docs/KeHoach_PIL.md section 5.4.

pilDir = fileparts(fileparts(mfilename('fullpath'))); repoDir = fileparts(pilDir); res = fullfile(pilDir, 'results');
ctrls = {'Map', 'PID', 'MapPID'}; cases = {'STEADY', 'SLIP', 'WEAVE'}; sens = 's99999';
modes = {'mil', 'sil_d', 'sil_s', 'pil', 'mil_delay1ms'};

M = struct();
for im = 1:numel(modes)
    for ic = 1:3
        name = ctrls{ic}; if any(strcmp(modes{im}, {'sil_d', 'sil_s', 'pil'})), name = [name '_PIL']; end %#ok<AGROW>
        M.(modes{im}).(ctrls{ic}) = readtable(fullfile(res, ['ssw_' modes{im}], sprintf('%s_metrics_%s.csv', name, sens)));
    end
end

% 1. MIL rerun versus the thesis
rows = {};
for ic = 1:3
    ref = readtable(fullfile(repoDir, 'Model', '..', 'Result', 'Controllers', ctrls{ic}, 'Cases_ssw', sprintf('%s_metrics_%s.csv', ctrls{ic}, sens)));
    a = M.mil.(ctrls{ic});
    assert(isequal(a.Case, ref.Case) && isequal(a.Window, ref.Window), 'window list differs from the thesis (%s)', ctrls{ic});
    for ik = 1:3
        k = strcmp(a.Case, cases{ik}); X = a{k, 3:end}; Y = ref{k, 3:end};
        assert(isequal(isnan(X), isnan(Y)), 'NaN pattern differs from the thesis (%s %s)', ctrls{ic}, cases{ik});
        d = abs(X - Y); d(isnan(d)) = 0;
        rows(end+1, :) = {ctrls{ic}, cases{ik}, nnz(k), max(d(:))}; %#ok<AGROW>
    end
end
Tm = cell2table(rows, 'VariableNames', {'Ctrl', 'Case', 'Windows', 'MaxAbsDiff_all_columns'});
writetable(Tm, fullfile(res, ['PIL_milcheck_' sens '.csv'])); disp(Tm);

% 2. closed-loop metrics
rows = {};
for ik = 1:3
    for ic = 1:3
        a = M.mil.(ctrls{ic}); w = strcmp(a.Case, cases{ik}) & strcmp(a.Window, 'whole case'); k = strcmp(a.Case, cases{ik});
        for im = 1:numel(modes)
            b = M.(modes{im}).(ctrls{ic});
            assert(isequal(a.Case, b.Case) && isequal(a.Window, b.Window), 'window list differs (%s %s)', modes{im}, ctrls{ic});
            dE = abs(b.RMS_eT_Nm(k) - a.RMS_eT_Nm(k));
            rows(end+1, :) = {cases{ik}, ctrls{ic}, modes{im}, b.RMS_eT_Nm(w), b.S_Nm(w), 100 * (b.RMS_eT_Nm(w) / a.RMS_eT_Nm(w) - 1), ...
                100 * (b.S_Nm(w) / a.S_Nm(w) - 1), max(dE)}; %#ok<AGROW>
        end
    end
end
Tc = cell2table(rows, 'VariableNames', {'Case', 'Ctrl', 'Mode', 'E_RMS_Nm', 'S_Nm', 'dE_RMS_pct', 'dS_pct', 'MaxWindow_dRMS_eT_Nm'});
writetable(Tc, fullfile(res, ['PIL_closedloop_' sens '.csv'])); disp(Tc);

% 3. ranking
rows = {};
for ik = 1:3
    for met = {'E_RMS_Nm', 'S_Nm'}
        for im = 1:numel(modes)
            k = strcmp(Tc.Case, cases{ik}) & strcmp(Tc.Mode, modes{im});
            v = Tc.(met{1})(k); n = Tc.Ctrl(k); [~, o] = sort(v);
            rows(end+1, :) = {cases{ik}, met{1}, modes{im}, strjoin(n(o)', ' < ')}; %#ok<AGROW>
        end
    end
end
Tr = cell2table(rows, 'VariableNames', {'Case', 'Metric', 'Mode', 'Order'});
Tr.SameAsMIL = false(height(Tr), 1);
for i = 1:height(Tr)
    j = strcmp(Tr.Case, Tr.Case{i}) & strcmp(Tr.Metric, Tr.Metric{i}) & strcmp(Tr.Mode, 'mil');
    Tr.SameAsMIL(i) = strcmp(Tr.Order{i}, Tr.Order{j});
end
writetable(Tr, fullfile(res, ['PIL_ranking_' sens '.csv'])); disp(Tr);

% 4. closed-loop T_a versus MIL (saved samples)
rows = {};
for ik = 1:3
    for ic = 1:3
        a = readtable(fullfile(res, 'ssw_mil', sprintf('%s_%s_sig_%s.csv', ctrls{ic}, cases{ik}, sens)));
        for im = 2:numel(modes)
            name = ctrls{ic}; if ~strcmp(modes{im}, 'mil_delay1ms'), name = [name '_PIL']; end %#ok<AGROW>
            b = readtable(fullfile(res, ['ssw_' modes{im}], sprintf('%s_%s_sig_%s.csv', name, cases{ik}, sens)));
            assert(height(a) == height(b) && max(abs(a.t - b.t)) < 1e-9, 'time base differs');
            d = b.T_a - a.T_a; first = find(abs(d) > 1e-2, 1); t1 = NaN; if ~isempty(first), t1 = a.t(first); end
            rows(end+1, :) = {cases{ik}, ctrls{ic}, modes{im}, max(abs(d)), sqrt(mean(d.^2)), t1}; %#ok<AGROW>
        end
    end
end
Ts = cell2table(rows, 'VariableNames', {'Case', 'Ctrl', 'Mode', 'MaxAbs_dTa_Nm', 'RMS_dTa_Nm', 'FirstTime_over_0p01Nm_s'});
writetable(Ts, fullfile(res, ['PIL_tasample_' sens '.csv'])); disp(Ts);
disp('[PilAnalyze] DONE');
end

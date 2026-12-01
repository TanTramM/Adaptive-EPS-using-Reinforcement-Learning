function analyze_pil_sweep()
%ANALYZE_PIL_SWEEP  Summary of the MIL sweeps of run_pil_sweep: change of E_RMS and S against the unchanged model (tag base) for
%   every controller, case and setting, and whether the order of the three controllers by E_RMS and by S in each case is kept.
% Output: PIL/results/sweep/PIL_sweep_change_s99999.csv, PIL_sweep_summary_s99999.csv.
% Map has no T_a_lim input, so a delay behind the Actuator is the same as ctrl_delay for it: its dcmd rows are used for dact.

pilDir = fileparts(fileparts(mfilename('fullpath')));
d = fullfile(pilDir, 'results', 'sweep');
ctrls = {'Map', 'PID', 'MapPID'};
A = table();
for i = 1:3
    A = [A; readtable(fullfile(d, sprintf('PIL_sweep_%s_s99999.csv', ctrls{i})), 'Delimiter', ',')]; %#ok<AGROW>
end
m = A(strcmp(A.Ctrl, 'Map') & startsWith(A.Tag, 'dcmd'), :);
m.Tag = strrep(m.Tag, 'dcmd', 'dact'); m.DelayAct_ms = m.DelayCmd_ms; m.DelayCmd_ms(:) = 0;
A = [A; m];
n = height(A); dE = nan(n, 1); dS = nan(n, 1);
for i = 1:n
    b = A(strcmp(A.Ctrl, A.Ctrl{i}) & strcmp(A.Case, A.Case{i}) & strcmp(A.Tag, 'base'), :);
    dE(i) = 100 * (A.E_RMS_Nm(i) / b.E_RMS_Nm - 1);
    dS(i) = 100 * (A.S_Nm(i) / b.S_Nm - 1);
end
A.dE_pct = dE; A.dS_pct = dS;
writetable(A, fullfile(d, 'PIL_sweep_change_s99999.csv'));

tags = unique(A.Tag, 'stable'); cases = {'STEADY', 'SLIP', 'WEAVE'};
rows = {};
for it = 1:numel(tags)
    sameE = 0; sameS = 0; nc = 0; textE = '';
    for ic = 1:3
        X = A(strcmp(A.Tag, tags{it}) & strcmp(A.Case, cases{ic}), :);
        B = A(strcmp(A.Tag, 'base') & strcmp(A.Case, cases{ic}), :);
        if height(X) ~= 3, continue; end
        nc = nc + 1;
        oe = order(X, 'E_RMS_Nm', ctrls); ob = order(B, 'E_RMS_Nm', ctrls);
        se = order(X, 'S_Nm', ctrls); sb = order(B, 'S_Nm', ctrls);
        sameE = sameE + strcmp(oe, ob); sameS = sameS + strcmp(se, sb);
        if ~strcmp(oe, ob), textE = [textE sprintf('%s: %s (base %s); ', cases{ic}, oe, ob)]; end %#ok<AGROW>
    end
    for i = 1:3
        X = A(strcmp(A.Tag, tags{it}) & strcmp(A.Ctrl, ctrls{i}), :);
        if isempty(X), continue; end
        rows(end + 1, :) = {tags{it}, ctrls{i}, height(X), min(X.dE_pct), max(X.dE_pct), min(X.dS_pct), max(X.dS_pct), ...
            max(X.MaxAbs_Ts_Nm), sameE, sameS, nc, textE}; %#ok<AGROW>
    end
end
T = cell2table(rows, 'VariableNames', {'Tag', 'Ctrl', 'Cases', 'dE_min_pct', 'dE_max_pct', 'dS_min_pct', 'dS_max_pct', 'MaxAbs_Ts_Nm', ...
    'Cases_same_order_E', 'Cases_same_order_S', 'Cases_ranked', 'Changed_order_E'});
writetable(T, fullfile(d, 'PIL_sweep_summary_s99999.csv'));
disp(T(:, 1:11));
fprintf('[AnalyzePilSweep] DONE (%d runs)\n', height(A));
end

function s = order(X, col, ctrls)
v = zeros(1, 3);
for i = 1:3, v(i) = X.(col)(strcmp(X.Ctrl, ctrls{i})); end
[~, j] = sort(v);
s = strjoin(ctrls(j), '<');
end

function test_ctrl_sil(tolD)
%TEST_CTRL_SIL Open-loop replay of the logged controller inputs through the C code (SIL) and comparison with the Simulink (MIL) output.
%
%   test_ctrl_sil          % tolerance for SIL-d: 1e-9 N.m (PIL/docs/KeHoach_PIL.md section 5, installation check)
%
% Needs PIL/results/PIL_<Ctrl>_<CA>_io_s99999.mat (log_ctrl_io.m) and the MEX files (build_ctrl_mex.m).
% Prints, for each controller and case, max |T_a(SIL-d) - T_a(MIL)| and max |T_a(SIL-s) - T_a(MIL)|, also writes PIL/results/PIL_ctrl_sil_error.csv.
% Prints "[CtrlSIL] TEST PASS" when the SIL-d error is <= tolD in every row.

if nargin < 1, tolD = 1e-9; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
ctrls = {'Map', 'PID', 'MapPID'}; ids = [1 2 3]; cases = {'STEADY', 'SLIP', 'WEAVE'}; sens = 's99999';   % thesis set SSW (log_ctrl_io)
rows = {}; pass = true;
for ic = 1:3
    for ik = 1:3
        f = fullfile(pilDir, 'results', sprintf('PIL_%s_%s_io_%s.mat', ctrls{ic}, cases{ik}, sens));
        assert(isfile(f), 'missing %s: run log_ctrl_io first', f);
        L = load(f);
        % the log holds the signals of the same step; ctrl_step takes T_a_lim of the PREVIOUS step (ctrl_api.h)
        u = L.u; u(:, 4) = [0; L.u(1:end-1, 4)];
        ctrl_sil_d('init', ids(ic)); yd = ctrl_sil_d('run', u);
        ctrl_sil_s('init', ids(ic)); ys = ctrl_sil_s('run', u);
        eD = max(abs(yd - L.y)); eS = max(abs(ys - L.y));
        [~, iD] = max(abs(yd - L.y));
        rmsT = sqrt(mean(L.y .^ 2));
        fprintf('%-7s %-6s  N=%d  max|T_a| MIL %.4f  SIL-d err %.3g (k=%d)  SIL-s err %.3g N.m\n', ctrls{ic}, cases{ik}, numel(L.y), max(abs(L.y)), eD, iD - 1, eS);
        rows(end+1, :) = {ctrls{ic}, cases{ik}, numel(L.y), max(abs(L.y)), rmsT, eD, eS}; %#ok<AGROW>
        if eD > tolD, pass = false; end
    end
end
T = cell2table(rows, 'VariableNames', {'Ctrl', 'Case', 'N', 'MaxAbs_Ta_MIL_Nm', 'RMS_Ta_MIL_Nm', 'MaxErr_SILd_Nm', 'MaxErr_SILs_Nm'});
writetable(T, fullfile(pilDir, 'results', 'PIL_ctrl_sil_error.csv'));
if pass
    fprintf('[CtrlSIL] TEST PASS (SIL-d <= %g N.m for all 9 rows)\n', tolD);
else
    fprintf('[CtrlSIL] TEST FAIL (SIL-d error above %g N.m)\n', tolD);
end
end

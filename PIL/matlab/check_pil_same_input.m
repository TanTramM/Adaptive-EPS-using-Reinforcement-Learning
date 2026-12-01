function check_pil_same_input()
%CHECK_PIL_SAME_INPUT  Does the chip compute the same command as the simulation when both see the same samples?
%   For every real-time run of the ECU mode (PIL/results/rt_ecu) the inputs the chip used tick by tick are rebuilt from the
%   sequence numbers it returned (T_s of PC step k_used; v and a_y of PC step k_esc) and the log of the values the PC sent.
%   The C step of the ECU in DOUBLE precision (ctrl_sil_d('ecu'), equal to MIL within 1e-11 N.m, test_ctrl_ecu) is run on that
%   sequence and compared with the commands of the chip (single precision). Also compared: the single precision build on the PC.
%   Needs every frame of the run (the controller state depends on the whole sequence).
% Output: PIL/results/rt_ecu/PIL_RT_same_input_s99999.csv.
pilDir = fileparts(fileparts(mfilename('fullpath')));
rtDir = fullfile(pilDir, 'results', 'rt_ecu');
addpath(fullfile(pilDir, 'build'));
ids = struct('Map', 1, 'PID', 2, 'MapPID', 3);
R = readtable(fullfile(rtDir, 'PIL_RT_summary_s99999.csv'), 'Delimiter', ',');
R = sortrows(R, {'Ctrl', 'Case', 'Tag'});
out = table();
for i = 1:height(R)
    ctrl = R.Ctrl{i}; ca = R.Case{i}; tag = R.Tag{i};
    D = load(fullfile(rtDir, sprintf('PIL_RT_%s_%s_%s_s99999.mat', ctrl, ca, tag)));
    tick = double(D.chip.tick);
    assert(isequal(tick(:).', 1:numel(tick)), '%s %s %s: frames missing', ctrl, ca, tag);
    kt = double(D.chip.k_used); ke = double(D.chip.k_esc);
    X = [D.pc.u(kt, 1), D.pc.u(ke, 2), D.pc.u(ke, 3)];
    ctrl_sil_d('init', ids.(ctrl)); yd = ctrl_sil_d('ecu', X);
    ctrl_sil_s('init', ids.(ctrl)); ys = ctrl_sil_s('ecu', X);
    y = double(D.chip.y);
    d = y - yd;
    lim = abs(yd) >= ctrl_sil_d('tamax', X(:, 2)) - 1e-9;
    row = table({ctrl}, {ca}, {tag}, numel(y), sum(lim), max(abs(yd)), sqrt(mean(yd.^2)), ...
        max(abs(d)), sqrt(mean(d.^2)), 100 * mean(abs(d) < 1e-3), max(abs(y - ys)), 100 * mean(single(y) == single(ys)), ...
        'VariableNames', {'Ctrl', 'Case', 'Tag', 'Ticks', 'Limited_ticks', 'MaxAbs_Ta_Nm', 'RMS_Ta_Nm', 'MaxAbs_diff_double_Nm', ...
        'RMS_diff_double_Nm', 'Below_1mNm_pct', 'MaxAbs_diff_single_Nm', 'Equal_single_pct'});
    out = [out; row]; %#ok<AGROW>
    fprintf('SAME %-6s %-6s %-5s ticks %d (limited %d) | chip - double: max %.3g rms %.3g N.m, <1 mN.m %.3f %% | chip - single PC: max %.3g, equal %.2f %%\n', ...
        ctrl, ca, tag, numel(y), sum(lim), row.MaxAbs_diff_double_Nm, row.RMS_diff_double_Nm, row.Below_1mNm_pct, ...
        row.MaxAbs_diff_single_Nm, row.Equal_single_pct);
end
writetable(out, fullfile(rtDir, 'PIL_RT_same_input_s99999.csv'));
disp('[CheckPilSameInput] DONE');
end

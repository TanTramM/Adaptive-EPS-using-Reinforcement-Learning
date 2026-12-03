function count_pil_saturation()
%COUNT_PIL_SATURATION  How often did the clamp and the anti-windup of the ECU step act in the real-time runs?
%   No new run: the inputs the chip used tick by tick are rebuilt from the logs of PIL/results/rt_ecu (as in
%   check_pil_same_input) and the C step is repeated on the PC in DOUBLE precision, once as the ECU step (limited command)
%   and once as the controller step alone (command before the clamp). Clamp branch: command before the clamp outside
%   +/- T_a,max(v). Anti-windup (PID and MapPID only, Map has no integrator): the term Kaw (T_a_lim - T_a) of tick k is
%   non-zero when tick k-1 was clipped. Cross-check from the chip log itself: ticks whose returned command sits on the
%   single precision limit.
% Output: PIL/results/rt_ecu/PIL_RT_saturation_s99999.csv.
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
    ctrl_sil_d('init', ids.(ctrl)); ud = ctrl_sil_d('run', [X, [0; yd(1:end-1)]]);
    m = ctrl_sil_d('tamax', X(:, 2));
    assert(max(abs(min(max(ud, -m), m) - yd)) == 0, '%s %s %s: replay does not match the ECU step', ctrl, ca, tag);
    pos = ud > m; neg = ud < -m; cl = pos | neg;
    y = double(D.chip.y);
    chipAt = abs(abs(y) - ctrl_sil_s('tamax', X(:, 2))) <= 2e-6;
    d = abs(y - yd);
    if strcmp(ctrl, 'Map')
        aw = false(size(cl));
    else
        aw = [false; cl(1:end-1)];
    end
    episodes = sum(diff([false; cl]) == 1);
    row = table({ctrl}, {ca}, {tag}, numel(y), sum(pos), sum(neg), sum(cl), sum(chipAt), sum(cl ~= chipAt), episodes, sum(aw), ...
        maxOr0(d(cl)), maxOr0(d(aw)), ...
        'VariableNames', {'Ctrl', 'Case', 'Tag', 'Ticks', 'Clamp_pos_ticks', 'Clamp_neg_ticks', 'Clamp_ticks', 'Chip_at_limit_ticks', ...
        'Chip_vs_double_mismatch', 'Clamp_episodes', 'AW_active_ticks', 'MaxDiff_clamp_ticks_Nm', 'MaxDiff_AW_ticks_Nm'});
    out = [out; row]; %#ok<AGROW>
    fprintf('SAT %-6s %-6s %-5s ticks %d | clamp + %d - %d | chip at limit %d (mismatch %d) | episodes %d | AW %d | maxdiff %.3g / %.3g\n', ...
        ctrl, ca, tag, numel(y), sum(pos), sum(neg), sum(chipAt), sum(cl ~= chipAt), episodes, sum(aw), row.MaxDiff_clamp_ticks_Nm, row.MaxDiff_AW_ticks_Nm);
end
writetable(out, fullfile(rtDir, 'PIL_RT_saturation_s99999.csv'));
disp('[CountPilSaturation] DONE');
end

function v = maxOr0(x)
if isempty(x), v = 0; else, v = max(x); end
end

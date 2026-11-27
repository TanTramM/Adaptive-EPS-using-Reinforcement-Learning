function T = run_pil_replay(port)
%RUN_PIL_REPLAY Open-loop replay on the board: the logged MIL inputs of every controller and thesis case (set SSW, seed 99999)
%   are sent to the STM32F411 sample by sample; the chip output is compared with SIL-s (same C code, float, PC) and with MIL.
%
%   run_pil_replay            % COM3
%
% Writes PIL/results/PIL_replay_<Ctrl>_<CA>_s99999.mat (y chip, DWT cycles, round trip s) and PIL_replay_summary_s99999.csv.
% Resumable: a case whose .mat exists is not rerun (delete the file to rerun).
% Plan: PIL/docs/KeHoach_PIL.md section 5.4, steps 1 and 2.

if nargin < 1, port = 'COM3'; end
pilDir = fileparts(fileparts(mfilename('fullpath'))); res = fullfile(pilDir, 'results');
ctrls = {'Map', 'PID', 'MapPID'}; ids = [1 2 3]; cases = {'STEADY', 'SLIP', 'WEAVE'}; sens = 's99999';
cleanup = onCleanup(@() pil_step('close'));
pil_step('mode', 'pil', port);
rows = {};
for ic = 1:3
    for ik = 1:3
        io = load(fullfile(res, sprintf('PIL_%s_%s_io_%s.mat', ctrls{ic}, cases{ik}, sens)));
        u = io.u; u(:, 4) = [0; io.u(1:end-1, 4)];          % T_a_lim of the previous step (ctrl_api.h)
        f = fullfile(res, sprintf('PIL_replay_%s_%s_%s.mat', ctrls{ic}, cases{ik}, sens));
        if isfile(f)
            R = load(f);
        else
            t0 = tic;
            pil_step('begin', ids(ic));
            y = pil_step('run', u);
            L = pil_step('log');
            pil_step('end');
            R = struct('y', y, 'cycles', L.cycles, 'tin', L.tin, 'wall', toc(t0));
            save(f, '-struct', 'R');
        end
        ctrl_sil_s('init', ids(ic)); ys = ctrl_sil_s('run', u);
        dS = abs(R.y - ys); dM = abs(R.y - io.y); sM = abs(ys - io.y);
        c = double(R.cycles); cs = sort(c); p999 = cs(ceil(0.999 * numel(cs)));
        rows(end+1, :) = {ctrls{ic}, cases{ik}, numel(R.y), max(abs(io.y)), max(dS), sqrt(mean(dS.^2)), max(dM), sqrt(mean(dM.^2)), max(sM), ...
            mean(c), p999, max(c), mean(c) / 100, p999 / 100, max(c) / 100, max(c) / 100 / 1000 * 100, 1e3 * mean(R.tin), R.wall}; %#ok<AGROW>
        fprintf('replay %-6s %-6s N=%d  chip-SILs max %.3g  chip-MIL max %.3g  cycles mean %.0f max %.0f (%.1f us)  %.0f s\n', ctrls{ic}, cases{ik}, ...
            numel(R.y), max(dS), max(dM), mean(c), max(c), max(c) / 100, R.wall);
        T = cell2table(rows, 'VariableNames', {'Ctrl', 'Case', 'N', 'MaxAbs_Ta_MIL_Nm', 'Max_chip_SILs_Nm', 'RMS_chip_SILs_Nm', 'Max_chip_MIL_Nm', ...
            'RMS_chip_MIL_Nm', 'Max_SILs_MIL_Nm', 'Cycles_mean', 'Cycles_p999', 'Cycles_max', 'Time_mean_us', 'Time_p999_us', 'Time_max_us', ...
            'Time_max_pct_of_1ms', 'Roundtrip_mean_ms', 'Wall_s'});
        writetable(T, fullfile(res, ['PIL_replay_summary_' sens '.csv']));
    end
end
disp('[PilReplay] DONE');
end

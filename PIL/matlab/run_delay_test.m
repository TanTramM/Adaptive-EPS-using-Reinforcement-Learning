function run_delay_test(delay)
%RUN_DELAY_TEST MIL closed loop of the thesis cases (set SSW, seed 99999) with an added computation delay on the controller command.
%
%   run_delay_test            % 1 ms (one controller period): upper bound, the measured execution time on the chip is about 13 us
%   run_delay_test(5e-4)
%
% The closed-loop models already have a transport delay 'ctrl_delay' between the controller command T_a_cmd and the Actuator
% (0 in the thesis, set by load_actuator), so no model is changed: the base variable is set after load_<ctrl> and reset to 0
% afterwards. T_a_lim is taken after that delay (model structure), so the anti-windup of PID and MapPID also sees the delay.
% Output PIL/results/ssw_mil_delay<ms>ms/ (<Ctrl>_metrics_s99999.csv, _sig_ files). Resumable per controller.
% Plan: PIL/docs/KeHoach_PIL.md section 5.4, step 4.

if nargin < 1, delay = 1e-3; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
outDir = fullfile(pilDir, 'results', sprintf('ssw_mil_delay%gms', 1e3 * delay));
if ~isfolder(outDir), mkdir(outDir); end
for ctrl = {'Map', 'PID', 'MapPID'}
    c = ctrl{1};
    if isfile(fullfile(outDir, [c '_metrics_s99999.csv'])), fprintf('skip %s (done)\n', c); continue; end
    evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', c, ['load_' lower(c) '.m']), '\', '/')));
    assignin('base', 'ctrl_delay', delay);
    t0 = tic;
    run_cases(c, 99999, 'SSW', outDir);
    fprintf('== delay %g ms %s done in %.0f s\n', 1e3 * delay, c, toc(t0));
    assignin('base', 'ctrl_delay', 0);
    bdclose('all');
    Simulink.sdi.clear;
end
disp('[PilDelay] DONE');
end

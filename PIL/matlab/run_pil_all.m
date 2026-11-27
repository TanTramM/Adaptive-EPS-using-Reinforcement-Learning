function run_pil_all()
%RUN_PIL_ALL The whole PIL_RUN sequence in priority order (PIL/docs/KeHoach_PIL.md section 5.4); each step is resumable.
%   A step that fails is reported and the next ones still run. Progress also goes to PIL/build/pil_run_progress.log.
pilDir = fileparts(fileparts(mfilename('fullpath')));
logFile = fullfile(pilDir, 'build', 'pil_run_progress.log');
steps = {'replay on the board', @() run_pil_replay('COM3'); ...
         'closed loop MIL',     @() run_pil_cases({'mil'}); ...
         'closed loop PIL',     @() run_pil_cases({'pil'}, 'COM3'); ...
         'closed loop SIL',     @() run_pil_cases({'sil_d', 'sil_s'}); ...
         'delay test MIL',      @() run_delay_test(1e-3)};
for i = 1:size(steps, 1)
    note(logFile, sprintf('START %s', steps{i, 1}));
    t0 = tic;
    try
        steps{i, 2}();
        note(logFile, sprintf('DONE  %s (%.0f s)', steps{i, 1}, toc(t0)));
    catch err
        note(logFile, sprintf('FAIL  %s after %.0f s: %s', steps{i, 1}, toc(t0), getReport(err, 'extended', 'hyperlinks', 'off')));
        pil_step('close');
        bdclose('all');
    end
    Simulink.sdi.clear;
end
note(logFile, 'ALL FINISHED');
end

function note(file, msg)
line = sprintf('%s  %s', datestr(now, 'yyyy-mm-dd HH:MM:SS'), msg);
disp(line);
fid = fopen(file, 'a'); fprintf(fid, '%s\n', line); fclose(fid);
end

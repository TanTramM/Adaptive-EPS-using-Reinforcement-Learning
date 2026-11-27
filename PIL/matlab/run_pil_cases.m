function run_pil_cases(modes, port)
%RUN_PIL_CASES Closed-loop runs of the thesis cases (set SSW: STEADY, SLIP, WEAVE, seed 99999) for Map, PID, MapPID.
%
%   run_pil_cases({'mil'})                       % original Model_<Ctrl>
%   run_pil_cases({'pil', 'sil_d', 'sil_s'})     % Model_<Ctrl>_PIL, controller on the board or in the MEX files
%
% Uses the scoring function of the thesis, run_cases(name, 99999, 'SSW', outDir), so E_RMS and S are computed exactly as in the
% thesis tables. Output folder PIL/results/ssw_<mode>/ (<Ctrl> or <Ctrl>_PIL _metrics_s99999.csv and _sig_ files). The thesis
% folders Result/Controllers/<Ctrl>/Cases_ssw are not written. Resumable: a controller whose metrics csv exists is skipped.
% Plan: PIL/docs/KeHoach_PIL.md section 5.4, step 3.

if nargin < 2, port = 'COM3'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
ctrls = {'Map', 'PID', 'MapPID'};
cleanup = onCleanup(@() pil_step('close'));
for im = 1:numel(modes)
    mode = modes{im};
    outDir = fullfile(pilDir, 'results', ['ssw_' mode]);
    if ~isfolder(outDir), mkdir(outDir); end
    for ic = 1:3
        ctrl = ctrls{ic};
        isMil = strcmp(mode, 'mil');
        name = ctrl; if ~isMil, name = [ctrl '_PIL']; end
        if isfile(fullfile(outDir, [name '_metrics_s99999.csv']))
            fprintf('skip %s %s (done)\n', mode, ctrl); continue;
        end
        evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
        if ~isMil
            if ~isfile(fullfile(pilDir, 'models', ['Model_' ctrl '_PIL.mdl'])), build_pil_model(ctrl, true); end
            pil_step('mode', mode, port);
        end
        t0 = tic;
        run_cases(name, 99999, 'SSW', outDir);
        fprintf('== %s %s done in %.0f s\n', mode, ctrl, toc(t0));
        bdclose('all');
        Simulink.sdi.clear;
    end
end
disp('[PilCases] DONE');
end

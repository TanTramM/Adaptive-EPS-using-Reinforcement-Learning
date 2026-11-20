function run_driver_cases(seed)
%RUN_DRIVER_CASES D5 and D6 of KeHoach_NguoiLai.txt: run Map and MapPID on the three scenes (stair, pud, lane), both variants (orig, mu08), seed 99999.
%   - rigid driver (the scoring cases' driver): Model_<ctrl>, sc_theta1 = theta1_tgt;                                     2 ctrl x 6 = 12 runs
%   - hand-force driver: Model_<ctrl>_DriverC, T_h = hand_force(D, K_h), for the three hand sets of D0(e)
%     (H_relaxed = main set of D5, W and H_tense = the sweep of D6);                                                       2 ctrl x 3 sets x 6 = 36 runs
%   Resumable: every finished run is appended to Result/PRSM/Driver/Driver_runs_s<seed>.mat (variable runs); a rerun skips the keys already there.
%   A run that errors is written to Driver_run_errors_s<seed>.txt and the loop goes on (stop rule: one lone failed run is not a reason to stop).
%   Parameters of the controllers, the scenes and the criteria are NOT changed here.
    if nargin < 1, seed = 99999; end
    scriptDir = fileparts(mfilename('fullpath')); driverDir = fileparts(scriptDir); modelDir = fileparts(fileparts(fileparts(driverDir)));
    driver_env('main');
    out = result_dir('Driver');
    matFile = fullfile(out, sprintf('Driver_runs_s%05d.mat', seed));
    errFile = fullfile(out, sprintf('Driver_run_errors_s%05d.txt', seed));
    runs = struct('key', {}, 'ctrl', {}, 'set', {}, 'tag', {}, 'L', {});
    if exist(matFile, 'file'), s = load(matFile); runs = s.runs; end
    done = {runs.key};
    dc = make_driver_cases();
    drvJson = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'driver.json')));
    sets = {'H_relaxed', 'W', 'H_tense'};
    noise = sensor_noise_vars(seed);
    for ctrl = {'Map', 'MapPID'}
        c = ctrl{1};
        evalin('base', 'clear sc_Th sc_theta1');
        evalin('base', sprintf('run(''%s'')', fullfile(modelDir, 'original', 'Controllers', c, ['load_' lower(c) '.m'])));
        for kk = 1:numel(dc)
            key = sprintf('%s|rigid|%s', c, dc(kk).tag);
            if any(strcmp(done, key)), continue; end
            try
                L = driver_sim(['Model_' c], dc(kk), struct('theta1', dc(kk).theta1_tgt), noise);
                runs(end+1) = struct('key', key, 'ctrl', c, 'set', 'rigid', 'tag', dc(kk).tag, 'L', L); %#ok<AGROW>
                save(matFile, 'runs'); done{end+1} = key; %#ok<AGROW>
                fprintf('%s done (RMS e_T %.3f)\n', key, sqrt(mean(L.e_T(L.t >= 2).^2)));
            catch ME
                logError(errFile, key, ME);
            end
        end
        for si = 1:numel(sets)
            assignin('base', 'driver_set', sets{si});
            evalin('base', sprintf('run(''%s'')', fullfile(driverDir, 'load_driver.m')));
            Kh = drvJson.sets.(sets{si}).K_h;
            for kk = 1:numel(dc)
                key = sprintf('%s|%s|%s', c, sets{si}, dc(kk).tag);
                if any(strcmp(done, key)), continue; end
                try
                    L = driver_sim(['Model_' c '_DriverC'], dc(kk), struct('Th', hand_force(dc(kk), Kh)), noise);
                    runs(end+1) = struct('key', key, 'ctrl', c, 'set', sets{si}, 'tag', dc(kk).tag, 'L', L); %#ok<AGROW>
                    save(matFile, 'runs'); done{end+1} = key; %#ok<AGROW>
                    fprintf('%s done (theta1 max %.3f, RMS e_T %.3f)\n', key, max(abs(L.theta1)), sqrt(mean(L.e_T(L.t >= 2).^2)));
                catch ME
                    logError(errFile, key, ME);
                end
            end
        end
    end
    fprintf('run_driver_cases: %d runs in file\n', numel(runs));
end

function logError(errFile, key, ME)
    fid = fopen(errFile, 'a'); fprintf(fid, '%s | %s | %s\n', datestr(now), key, strrep(ME.message, newline, ' ')); fclose(fid);
    fprintf('RUN FAILED %s: %s\n', key, ME.message);
    try, Simulink.sdi.clear; catch, end
end

function robust2_run(variantList, seeds, ctrlList)
%ROBUST2_RUN Run the SSW cases (STEADY, SLIP, WEAVE) of each K3 variant on Map, PID, MapPID (KeHoach_DoNhay_K2K3.md, section 6.2, K3-5).
%
%   robust2_run()                                  every variant (robust2_variants), seeds 99995-99999, all three controllers
%   robust2_run({'nom'}, 99999, {'Map'})           subsets (one MATLAB process per controller when run in parallel)
%
%   Per (variant, controller, seed): load_<ctrl> (nominal) -> assign robust2_variants(variant) -> load_derived ->
%   run_cases(ctrl, seed, 'SSW', outDir) (metrics + 10 ms signals) -> Simulink.sdi.clear ->
%   export_ssw_signals(ctrl, seed, outDir/sig1ms) (1 ms signals, Simulink.sdi.clear after each case) -> Simulink.sdi.clear.
%   outDir = Result/Compare/Robust_v2/<variant>/. A triple whose metrics csv and three 1 ms csv exist is skipped (resumable).
%   Progress: Result/Compare/Robust_v2/Robust2_progress_<ctrl list>.txt. Models are closed without saving.
%   TEMP and the Simulink cache are on drive D (D:/sim_tmp/robust2/<ctrl>, D:/sim_cache/robust2/<ctrl>), one folder per process.
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
addpath(fullfile(modelDir, 'shared')); setup_paths;
if nargin < 1 || isempty(variantList), variantList = robust2_variants(); end
if nargin < 2 || isempty(seeds), seeds = 99995:99999; end
if nargin < 3 || isempty(ctrlList), ctrlList = {'Map', 'PID', 'MapPID'}; end
loader = struct('Map', 'load_map', 'PID', 'load_pid', 'MapPID', 'load_mappid');

tag = strjoin(ctrlList, '');
tmp = fullfile('D:', 'sim_tmp', 'robust2', tag); if ~isfolder(tmp), mkdir(tmp); end
setenv('TEMP', tmp); setenv('TMP', tmp);
cache = fullfile('D:', 'sim_cache', 'robust2', tag); if ~isfolder(cache), mkdir(cache); end
Simulink.fileGenControl('set', 'CacheFolder', cache, 'CodeGenFolder', cache, 'createDir', true);

rootDir = fullfile(repoDir, 'Result', 'Compare', 'Robust_v2');
if ~isfolder(rootDir), mkdir(rootDir); end
progress = fullfile(rootDir, sprintf('Robust2_progress_%s.txt', tag));
logLine(progress, sprintf('%s START variants=%s seeds=%s ctrl=%s', stamp(), strjoin(variantList, ','), mat2str(seeds), tag));
cases = {'STEADY', 'SLIP', 'WEAVE'};
for iv = 1:numel(variantList)
    vn = variantList{iv};
    outDir = fullfile(rootDir, vn); sigDir = fullfile(outDir, 'sig1ms');
    if ~isfolder(sigDir), mkdir(sigDir); end
    for ic = 1:numel(ctrlList)
        ctrl = ctrlList{ic};
        for is = 1:numel(seeds)
            seed = seeds(is); sens = sensor_tag(seed);
            mfile = fullfile(outDir, sprintf('%s_metrics_%s.csv', ctrl, sens));
            sfiles = cellfun(@(c) fullfile(sigDir, sprintf('%s_%s_sig1ms_%s.csv', ctrl, c, sens)), cases, 'UniformOutput', false);
            if isfile(mfile) && all(cellfun(@isfile, sfiles)), continue; end
            freeC = java.io.File('C:\').getFreeSpace() / 2^30; freeD = java.io.File('D:\').getFreeSpace() / 2^30;
            if freeC < 10 || freeD < 20
                logLine(progress, sprintf('%s STOP free space C %.1f GB, D %.1f GB', stamp(), freeC, freeD)); error('robust2_run: low disk space');
            end
            t0 = tic;
            try
                evalin('base', [loader.(ctrl) ';']);                                  % (1) nominal values
                A = robust2_variants(vn);                                              % reads the nominal values of the base workspace
                for j = 1:size(A, 1), assignin('base', A{j, 1}, A{j, 2}); end          % (2)
                evalin('base', 'load_derived;');                                       % (3) F_zf, F_zr, e_c
                if ~isfile(mfile)
                    M = run_cases(ctrl, seed, 'SSW', outDir);                          % (4) metrics + 10 ms signals
                    Simulink.sdi.clear;
                else
                    M = readtable(mfile);
                end
                export_ssw_signals(ctrl, seed, sigDir);                                % (5) 1 ms signals
                Simulink.sdi.clear;
                try close_system(['Model_' ctrl], 0); catch, end
                w = strcmp(M.Window, 'whole case'); r = M.RMS_eT_Nm(w);
                logLine(progress, sprintf('%s DONE %s %s %s %.0f s RMS_eT STEADY %.4f SLIP %.4f WEAVE %.4f (free C %.0f GB, D %.0f GB)', ...
                    stamp(), vn, ctrl, sens, toc(t0), r(1), r(2), r(3), freeC, freeD));
            catch err
                Simulink.sdi.clear;
                try close_system(['Model_' ctrl], 0); catch, end
                logLine(progress, sprintf('%s ERROR %s %s %s: %s', stamp(), vn, ctrl, sens, err.message));
            end
        end
    end
end
logLine(progress, sprintf('%s ALL FINISHED', stamp()));
end

function s = stamp(), s = datestr(now, 'yyyy-mm-dd HH:MM:SS'); end
function logLine(file, txt)
    fid = fopen(file, 'a'); fprintf(fid, '%s\n', txt); fclose(fid); fprintf('%s\n', txt);
end

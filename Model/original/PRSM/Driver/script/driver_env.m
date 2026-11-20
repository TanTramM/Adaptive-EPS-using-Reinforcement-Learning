function driver_env(tag)
%DRIVER_ENV Environment of every Driver run: paths, TEMP on drive D (use_sim_tmp), and a Simulink cache / code-generation folder of its OWN
%   (so that the slprj folders of this MATLAB session and of the VDB_TIRE session on the same machine never collide).
%   driver_env('name') uses D:\sim_tmp_driver_<name>\cache (fallback: tempdir).
    if nargin < 1, tag = 'main'; end
    scriptDir = fileparts(mfilename('fullpath'));
    modelDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
    addpath(fullfile(modelDir, 'shared')); setup_paths;
    use_sim_tmp();
    if exist('D:\', 'dir'), root = fullfile('D:\', ['sim_tmp_driver_' tag]); else, root = fullfile(tempdir, ['sim_tmp_driver_' tag]); end
    if ~exist(root, 'dir'), mkdir(root); end
    setenv('TEMP', root); setenv('TMP', root);
    Simulink.fileGenControl('set', 'CacheFolder', fullfile(root, 'cache'), 'CodeGenFolder', fullfile(root, 'codegen'), 'createDir', true);
end

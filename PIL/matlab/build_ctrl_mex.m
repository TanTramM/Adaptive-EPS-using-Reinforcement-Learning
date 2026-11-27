function build_ctrl_mex()
%BUILD_CTRL_MEX Build the SIL MEX files ctrl_sil_d (real_t = double) and ctrl_sil_s (real_t = float) into PIL/build/.
%   Sources: PIL/c/{ctrl,ctrl_common,ctrl_map,ctrl_pid,ctrl_mappid}.c and PIL/matlab/ctrl_mex.c. Compiler: the one chosen with mex -setup C (MSVC 2022).
%   Run export_ctrl_params first (ctrl_params.h is generated).

pilDir = fileparts(fileparts(mfilename('fullpath')));
cDir = fullfile(pilDir, 'c'); buildDir = fullfile(pilDir, 'build');
if ~isfolder(buildDir), mkdir(buildDir); end
assert(isfile(fullfile(cDir, 'ctrl_params.h')), 'ctrl_params.h missing: run export_ctrl_params first');
src = {fullfile(pilDir, 'matlab', 'ctrl_mex.c')};
for f = {'ctrl', 'ctrl_common', 'ctrl_map', 'ctrl_pid', 'ctrl_mappid'}
    src{end+1} = fullfile(cDir, [f{1} '.c']); %#ok<AGROW>
end
clear ctrl_sil_d ctrl_sil_s
variants = {'ctrl_sil_d', {'-DCTRL_USE_DOUBLE'}; 'ctrl_sil_s', {}};
for i = 1:size(variants, 1)
    mex(variants{i, 2}{:}, ['-I' cDir], '-outdir', buildDir, '-output', variants{i, 1}, src{:});
    fprintf('build_ctrl_mex: built %s\n', variants{i, 1});
end
rehash path;
assert(ctrl_sil_d('realbytes') == 8 && ctrl_sil_s('realbytes') == 4, 'real_t size check failed');
fprintf('build_ctrl_mex: ctrl_sil_d (real_t 8 bytes), ctrl_sil_s (real_t 4 bytes) OK\n');
end

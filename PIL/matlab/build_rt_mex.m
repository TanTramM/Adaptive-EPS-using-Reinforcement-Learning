function build_rt_mex()
%BUILD_RT_MEX  Build pil_rt_mex (PC side of the real-time PIL mode) into PIL/build/. Compiler: the one chosen with mex -setup C.
pilDir = fileparts(fileparts(mfilename('fullpath')));
cDir = fullfile(pilDir, 'c'); buildDir = fullfile(pilDir, 'build');
if ~isfolder(buildDir), mkdir(buildDir); end
clear pil_rt_mex
mex(['-I' cDir], '-outdir', buildDir, '-output', 'pil_rt_mex', fullfile(pilDir, 'matlab', 'pil_rt_mex.c'), fullfile(cDir, 'pil_proto.c'));
fprintf('build_rt_mex: built %s\n', fullfile(buildDir, ['pil_rt_mex.' mexext]));
end

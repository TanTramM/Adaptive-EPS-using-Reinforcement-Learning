function setup_pil()
% SETUP_PIL  Run once at the start of every MATLAB session for the PIL sub-project.
%   Adds the repo paths (Model/shared/setup_paths.m) and the PIL folders (matlab/, models/, build/) to the path,
%   creates build/ and results/ if missing, and makes PIL/ the current folder.
%   Usage: cd('<repo>/PIL'); setup_pil
% Plan: PIL/docs/KeHoach_PIL.md, section 3.1.

pilDir  = fileparts(mfilename('fullpath'));
repoDir = fileparts(pilDir);

run(fullfile(repoDir, 'Model', 'shared', 'setup_paths.m'));   % repo layout (Model/original, Model/shared, ...)

for sub = {'build', 'results'}
    d = fullfile(pilDir, sub{1});
    if ~isfolder(d), mkdir(d); end
end
addpath(fullfile(pilDir, 'matlab'), fullfile(pilDir, 'models'), fullfile(pilDir, 'build'));

cd(pilDir);
fprintf('setup_pil: PIL dir %s\n', pilDir);
end

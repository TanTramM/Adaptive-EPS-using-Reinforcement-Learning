% Figures of chapter 4 of the thesis (Documents/Thesis/draft/ch4/ch4.txt) that need other labels than the older script draws:
%   Hinh_4_4_STEADY.png, Hinh_4_6_SLIP.png, Hinh_4_8_WEAVE.png : T_s and T_ref of the three controllers, seed 99999, drawn by
%                         make_fig_thesis_ch5.m with the panel title of the new terminology ("toan kich ban" instead of "ca chuoi")
% They are written to Documents/Thesis/figures/ through a temporary folder, because the older script uses its own file names.
% Vietnamese labels come from the UTF-8 file make_fig_thesis_ch4_resp_labels.json so that this file stays ASCII.
%
% Run: matlab -softwareopengl -batch "run('<repo>\tools\make_fig_thesis_ch4_resp.m')"

toolsDir = fileparts(mfilename('fullpath'));
newLab = jsondecode(fileread(fullfile(toolsDir, 'make_fig_thesis_ch4_resp_labels.json'), 'Encoding', 'UTF-8'));
figOut = fullfile(fileparts(toolsDir), 'Documents', 'Thesis', 'figures');
tmpOut = tempname; mkdir(tmpOut);

for sel = {'steady', 'slip', 'weave'}
    runOne(fullfile(toolsDir, 'make_fig_thesis_ch5.m'), sel{1}, tmpOut, newLab);
end
old = {'Hinh_5_2_STEADY.png', 'Hinh_5_3_SLIP.png', 'Hinh_5_4_WEAVE.png'};
new = {'Hinh_4_4_STEADY.png', 'Hinh_4_6_SLIP.png', 'Hinh_4_8_WEAVE.png'};
for k = 1:3, movefile(fullfile(tmpOut, old{k}), fullfile(figOut, new{k}), 'f'); end
fprintf('done: %s\n', figOut);

function runOne(script, sel, outDirOverride, labOverride) %#ok<INUSD>
% Run one part of the older figure script in this function workspace (it reads sel, outDirOverride and labOverride from here).
    run(script);
end

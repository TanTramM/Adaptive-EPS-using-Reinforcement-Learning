%% load_driver.m
% Base workspace variables of the hand-force driver (plan C, Documents/Shared/KeHoach_NguoiLai.txt): Driver_J, Driver_C, Driver_K
% of ONE parameter set of data/driver.json. The set is chosen with the base variable driver_set ('W', 'H_relaxed', 'H_tense');
% when it does not exist the default of the json (H_relaxed) is used.
%   >> driver_set = 'W'; run('<Model>/original/PRSM/Driver/load_driver.m')

modelDir = fileparts(fileparts(fileparts(fileparts(mfilename('fullpath')))));   % Model/ (this file is Model/original/PRSM/Driver/)
addpath(fullfile(modelDir, 'shared')); setup_paths;
Driver_raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'driver.json')));
if evalin('base', 'exist(''driver_set'', ''var'')'), Driver_name = evalin('base', 'driver_set'); else, Driver_name = Driver_raw.default; end
Driver_p = Driver_raw.sets.(Driver_name);
assignin('base', 'Driver_J', Driver_p.J_h);
assignin('base', 'Driver_C', Driver_p.C_h);
assignin('base', 'Driver_K', Driver_p.K_h);
fprintf('load_driver (%s): J_h %g, C_h %g, K_h %g\n', Driver_name, Driver_p.J_h, Driver_p.C_h, Driver_p.K_h);
clear Driver_raw Driver_name Driver_p modelDir

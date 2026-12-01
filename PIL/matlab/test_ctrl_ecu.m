function test_ctrl_ecu(tolD, workDir)
%TEST_CTRL_ECU  The C step of the ECU (ctrl_step_ecu: controller, assist limit, anti-windup) against Simulink.
%   (a) ctrl_tamax against the block Lookup_Tamax of AssistLimit.mdl, simulated, on every speed of the nine logged MIL runs
%       and on a dense grid 0..40 m/s (both ends outside the table);
%   (b) ctrl_step_ecu fed with the logged inputs [T_s v a_y] against the LIMITED command of MIL: for PID and MapPID the logged
%       controller input T_a_lim, for Map (no such port) the logged command clipped with the block of (a).
% Needs PIL/results/PIL_<Ctrl>_<CA>_io_s99999.mat (log_ctrl_io) and the MEX files (build_ctrl_mex). Writes
% PIL/results/rt_ecu/PIL_ecu_sil_error.csv. Tolerance of (b) for the double build: tolD (default 1e-9 N.m); (a) single: 1e-5 N.m.
if nargin < 1 || isempty(tolD), tolD = 1e-9; end
if nargin < 2, workDir = 'D:\tmp\pil_rt'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
run(fullfile(modelDir, 'shared', 'setup_paths.m'));
addpath(fullfile(pilDir, 'build'));
outDir = fullfile(pilDir, 'results', 'rt_ecu'); if ~isfolder(outDir), mkdir(outDir); end
evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'PRSM', 'AssistLimit', 'load_assistlimit.m'), '\', '/')));
Simulink.fileGenControl('set', 'CacheFolder', fullfile(workDir, 'cache_t'), 'CodeGenFolder', fullfile(workDir, 'code_t'), 'createDir', true);

ctrls = {'Map', 'PID', 'MapPID'}; ids = [1 2 3]; cases = {'STEADY', 'SLIP', 'WEAVE'};
L = cell(3, 3); V = linspace(0, 40, 4001).';
for ic = 1:3
    for ik = 1:3
        L{ic, ik} = load(fullfile(pilDir, 'results', sprintf('PIL_%s_%s_io_s99999.mat', ctrls{ic}, cases{ik})));
        V = [V; unique(L{ic, ik}.u(:, 2))]; %#ok<AGROW>
    end
end
V = unique(V);

% (a) the Simulink block itself
load_system(fullfile(modelDir, 'original', 'PRSM', 'AssistLimit', 'AssistLimit.mdl'));
h = new_system('t_tamax'); %#ok<NASGU>
src = find_system('AssistLimit', 'LookUnderMasks', 'all', 'Name', 'Lookup_Tamax');
assert(numel(src) == 1, 'Lookup_Tamax not found');
add_block(src{1}, 't_tamax/Lookup_Tamax');
add_block('simulink/Sources/From Workspace', 't_tamax/In', 'VariableName', 't_v', 'SampleTime', '1', 'Interpolate', 'off', ...
    'OutputAfterFinalValue', 'Holding final value');
add_block('simulink/Sinks/To Workspace', 't_tamax/Out', 'VariableName', 't_m', 'SaveFormat', 'Array');
add_line('t_tamax', 'In/1', 'Lookup_Tamax/1'); add_line('t_tamax', 'Lookup_Tamax/1', 'Out/1');
in = Simulink.SimulationInput('t_tamax');
in = in.setModelParameter('Solver', 'FixedStepDiscrete', 'FixedStep', '1', 'StopTime', num2str(numel(V) - 1));
in = in.setVariable('t_v', [(0:numel(V) - 1).', V]);
so = sim(in);
mBlk = so.t_m(:);
bdclose('t_tamax'); bdclose('AssistLimit');
eTd = max(abs(ctrl_sil_d('tamax', V) - mBlk));
eTs = max(abs(ctrl_sil_s('tamax', V) - mBlk));
fprintf('T_a_max: %d speeds %.3f..%.3f m/s | C double - block %.3g | C single - block %.3g N.m\n', numel(V), V(1), V(end), eTd, eTs);

% (b) the whole step of the ECU
rows = {}; pass = eTs <= 1e-5 && eTd <= tolD;
for ic = 1:3
    for ik = 1:3
        D = L{ic, ik};
        if strcmp(ctrls{ic}, 'Map')
            m = interp1(V, mBlk, D.u(:, 2));
            ref = min(max(D.y, -m), m);
            chk = 0;
        else
            ref = D.u(:, 4);
            m = interp1(V, mBlk, D.u(:, 2));
            chk = max(abs(min(max(D.y, -m), m) - ref));      % the logged T_a_lim is the clipped command of the same step
        end
        ctrl_sil_d('init', ids(ic)); yd = ctrl_sil_d('ecu', D.u(:, 1:3));
        ctrl_sil_s('init', ids(ic)); ys = ctrl_sil_s('ecu', D.u(:, 1:3));
        eD = max(abs(yd - ref)); eS = max(abs(ys - ref));
        nLim = sum(abs(D.y) > m);
        fprintf('%-7s %-6s N=%d limited steps %d | MIL clip check %.3g | ecu double err %.3g | ecu single err %.3g N.m\n', ...
            ctrls{ic}, cases{ik}, numel(ref), nLim, chk, eD, eS);
        rows(end + 1, :) = {ctrls{ic}, cases{ik}, numel(ref), nLim, eD, eS}; %#ok<AGROW>
        if eD > tolD, pass = false; end
    end
end
T = cell2table(rows, 'VariableNames', {'Ctrl', 'Case', 'N', 'Limited_steps', 'MaxErr_ecu_double_Nm', 'MaxErr_ecu_single_Nm'});
T.Tamax_err_double_Nm = repmat(eTd, height(T), 1); T.Tamax_err_single_Nm = repmat(eTs, height(T), 1);
writetable(T, fullfile(outDir, 'PIL_ecu_sil_error.csv'));
if pass, disp('[CtrlEcu] TEST PASS'); else, disp('[CtrlEcu] TEST FAIL'); end
end

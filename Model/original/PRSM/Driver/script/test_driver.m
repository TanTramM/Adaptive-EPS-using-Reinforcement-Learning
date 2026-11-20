function test_driver()
%TEST_DRIVER Check Driver.slx against an INDEPENDENT ode45 solution of (D1), for every parameter set of data/driver.json.
%   Harness: T_s = K_s*theta1 (a dummy spring, K_s = 143.24 N.m/rad, the torsion bar with theta2 = 0), T_h = a step of 5 N.m at 0.2 s, then -5 N.m at 2 s.
%   Prints [Driver] TEST PASS when the largest |theta1(Simulink) - theta1(ode45)| is below 1e-4 of the largest |theta1|.
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
driver_env('test');
drvFile = fullfile(fileparts(scriptDir), 'Driver.slx');
raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'driver.json')));   % independent: read the json here, not the base workspace
Ks = 143.24; Th0 = 5; tEnd = 5;
setNames = fieldnames(raw.sets);
out = struct('name', {}, 'err', {}, 'amp', {});
fig = figure('Visible', 'off', 'Position', [50 50 900 300 * numel(setNames)]);
for s = 1:numel(setNames)
    p = raw.sets.(setNames{s});
    assignin('base', 'Driver_J', p.J_h); assignin('base', 'Driver_C', p.C_h); assignin('base', 'Driver_K', p.K_h);
    % --- independent solution ---
    Th = @(t) Th0 * (t >= 0.2) - 2 * Th0 * (t >= 2);
    f = @(t, x) [x(2); (Th(t) - p.C_h * x(2) - p.K_h * x(1) - Ks * x(1)) / p.J_h];
    % --- Simulink harness ---
    mdl = 'Driver_test_harness';
    if bdIsLoaded(mdl), close_system(mdl, 0); end
    load_system(drvFile);
    new_system(mdl);
    add_block('Driver/Driver', [mdl '/Driver']);
    assert(strcmp(get_param([mdl '/Driver/T_h'], 'Port'), '1') && strcmp(get_param([mdl '/Driver/T_s'], 'Port'), '2'), 'Driver ports must be T_h (1) and T_s (2)');
    add_block('simulink/Sources/Step', [mdl '/Step1'], 'Time', '0.2', 'Before', '0', 'After', num2str(Th0));
    add_block('simulink/Sources/Step', [mdl '/Step2'], 'Time', '2', 'Before', '0', 'After', num2str(-2 * Th0));
    add_block('simulink/Math Operations/Add', [mdl '/Sum_Th'], 'Inputs', '++');
    add_block('simulink/Math Operations/Gain', [mdl '/Gain_Ks'], 'Gain', num2str(Ks));
    add_block('simulink/Sinks/To Workspace', [mdl '/To Workspace'], 'VariableName', 'drv_theta1', 'SaveFormat', 'Timeseries');
    add_line(mdl, 'Step1/1', 'Sum_Th/1'); add_line(mdl, 'Step2/1', 'Sum_Th/2');
    % the Inport numbers inside the subsystem are the port numbers of the subsystem block
    add_line(mdl, 'Sum_Th/1', 'Driver/1');
    add_line(mdl, 'Driver/1', 'Gain_Ks/1');
    add_line(mdl, 'Gain_Ks/1', 'Driver/2');
    add_line(mdl, 'Driver/1', 'To Workspace/1');
    set_param(mdl, 'StopTime', num2str(tEnd), 'MaxStep', '1e-3', 'RelTol', '1e-8', 'AbsTol', '1e-10', 'ReturnWorkspaceOutputs', 'on');
    so = sim(Simulink.SimulationInput(mdl)); Simulink.sdi.clear;
    ts = so.get('drv_theta1');
    th = squeeze(ts.Data); [tg, iu] = unique(ts.Time, 'last'); th = th(iu);   % compare at the Simulink time points (no interpolation error)
    [~, X] = ode45(f, tg, [0; 0], odeset('RelTol', 1e-10, 'AbsTol', 1e-12, 'MaxStep', 1e-3));
    ref = X(:, 1);
    out(s).name = setNames{s}; out(s).err = max(abs(th - ref)); out(s).amp = max(abs(ref));
    subplot(numel(setNames), 1, s); plot(tg, th, 'b', tg, ref, 'r--', 'LineWidth', 1); grid on; ylabel('\theta_1 [rad]');
    title(sprintf('%s: J %.3f C %.2f K %.2f | max |Simulink - ode45| = %.2e rad', setNames{s}, p.J_h, p.C_h, p.K_h, out(s).err));
    if s == 1, legend('Simulink', 'ode45', 'Location', 'best'); end
    close_system(mdl, 0);
end
xlabel('t [s]');
exportgraphics(fig, fullfile(result_dir('Driver'), 'Driver_test_theta1.png'), 'Resolution', 130); close(fig);
T = struct2table(out); writetable(T, fullfile(result_dir('Driver'), 'Driver_test_theta1.csv'));
disp(T);
assert(all([out.err] < 1e-4 * max([out.amp])), 'Driver: Simulink and ode45 disagree');
fprintf('[Driver] TEST PASS (max error %.2e rad)\n', max([out.err]));
end

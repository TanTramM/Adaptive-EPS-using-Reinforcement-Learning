function test_sim_cum23()
%TEST_SIM_CUM23 Check that the plain-MATLAB sim_cum23 gives the same a_y, yaw rate and side-slip as the thesis models Tires.mdl + Bike2DOF.mdl.
%
%   The two models are wired as in Plant.mdl (Tires <-> Bike2DOF through beta and gamma), driven by the SAME road-wheel angle and speed
%   histories (theta2 = delta * n_st, because Tires.mdl divides by n_st), mu = 1. Two parameter sets: the nominal params.json and a
%   non-nominal set (different mass, geometry, stiffness) so that a wrong parameter mapping would show. Tolerance: 1e-6 of the peak.
%   The base workspace is overwritten with the test parameters; the nominal values are reloaded at the end.

scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));    % Model/validation/RealData/script -> Model/
addpath(fullfile(modelDir, 'shared')); setup_paths; addpath(scriptDir);
plantDir = fullfile(modelDir, 'original', 'PRSM', 'Plant');

evalin('base', 'load_plant;');
raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
nom = struct('m', raw.cum2.m.value, 'lf', raw.cum2.l_f.value, 'lr', raw.cum2.l_r.value, 'Iz', raw.cum3.Iz.value, 'g', raw.cum2.g.value, ...
    'Caf', raw.cum2.C_alpha_f.value, 'Car', raw.cum2.C_r.value, 'C', raw.cum2.C.value, 'E', raw.cum2.E.value, 'mu', 1);
nst = raw.cum2.n_st.value;
alt = nom; alt.m = 1380; alt.lf = 1.18; alt.lr = 1.45; alt.Iz = 2400; alt.Caf = 110000; alt.Car = 135000;
sets = {nom, alt}; names = {'nominal', 'non-nominal'};

dt = 0.01; t = (0:dt:40)';
delta = 0.05 * sin(2*pi*t/6) + 0.02 * sin(2*pi*t/2.3);          % up to about 4 deg road-wheel angle
v = 20 + 5 * sin(2*pi*t/17);

for k = 1:numel(sets)
    p = sets{k};
    assignin('base', 'm', p.m); assignin('base', 'l_f', p.lf); assignin('base', 'l_r', p.lr); assignin('base', 'Iz', p.Iz);
    assignin('base', 'C_alpha_f', p.Caf); assignin('base', 'C_r', p.Car);
    evalin('base', 'load_derived;');
    [g_ref, ay_ref, b_ref] = sim_cum23(delta, v, dt, p, 5);
    [g_sl, ay_sl, b_sl] = run_models(plantDir, t, delta * nst, v, dt);
    ea = max(abs(ay_sl - ay_ref)) / max(abs(ay_ref));
    eg = max(abs(g_sl - g_ref)) / max(abs(g_ref));
    eb = max(abs(b_sl - b_ref)) / max(abs(b_ref));
    fprintf('[sim_cum23] %-11s peak a_y %.3f m/s2, yaw %.4f rad/s | relative error: a_y %.2e, yaw %.2e, beta %.2e\n', names{k}, max(abs(ay_ref)), max(abs(g_ref)), ea, eg, eb);
    assert(ea < 1e-6 && eg < 1e-6 && eb < 1e-6, 'sim_cum23 differs from the Simulink models (%s)', names{k});
end
evalin('base', 'load_plant;');       % restore the nominal parameters
fprintf('[sim_cum23] TEST PASS\n');
end

function [gamma, ay, beta] = run_models(plantDir, t, theta2, v, dt)
    h = 'test_sim_cum23_harness';
    if bdIsLoaded(h), close_system(h, 0); end
    new_system(h);
    for nm = {'Tires', 'Bike2DOF'}
        if bdIsLoaded(nm{1}), close_system(nm{1}, 0); end
        load_system(fullfile(plantDir, [nm{1} '.mdl']));
        subs = find_system(nm{1}, 'SearchDepth', 1, 'BlockType', 'SubSystem');
        assert(numel(subs) == 1, '%s must have one root subsystem', nm{1});
        add_block(subs{1}, [h '/' nm{1}]);
    end
    add_block('simulink/Sources/From Workspace', [h '/th2'], 'VariableName', 'th2_data', 'Interpolate', 'on', 'OutputAfterFinalValue', 'Holding final value');
    add_block('simulink/Sources/From Workspace', [h '/vin'], 'VariableName', 'v_data', 'Interpolate', 'on', 'OutputAfterFinalValue', 'Holding final value');
    add_block('simulink/Sources/Constant', [h '/mu'], 'Value', '1');
    for o = {'ay', 'gamma', 'beta'}
        add_block('simulink/Sinks/To Workspace', [h '/' o{1} '_out'], 'VariableName', [o{1} '_log'], 'SaveFormat', 'Array', 'SampleTime', num2str(dt));
    end
    ln = @(a, b) add_line(h, a, b, 'autorouting', 'on');
    ln('th2/1', pr([h '/Tires'], 'theta2'));  ln('vin/1', pr([h '/Tires'], 'v'));  ln('mu/1', pr([h '/Tires'], 'mu'));
    ln('vin/1', pr([h '/Bike2DOF'], 'v'));
    ln(pr([h '/Bike2DOF'], 'beta'), pr([h '/Tires'], 'beta'));
    ln(pr([h '/Bike2DOF'], 'gamma'), pr([h '/Tires'], 'gamma'));
    ln(pr([h '/Tires'], 'F_yf'), pr([h '/Bike2DOF'], 'F_yf'));
    ln(pr([h '/Tires'], 'F_yr'), pr([h '/Bike2DOF'], 'F_yr'));
    ln(pr([h '/Bike2DOF'], 'a_y'), 'ay_out/1');
    ln(pr([h '/Bike2DOF'], 'gamma'), 'gamma_out/1');
    ln(pr([h '/Bike2DOF'], 'beta'), 'beta_out/1');
    set_param(h, 'Solver', 'ode4', 'FixedStep', '0.002', 'StopTime', num2str(t(end)), 'ReturnWorkspaceOutputs', 'on');
    in = Simulink.SimulationInput(h);
    in = in.setVariable('th2_data', [t(:), theta2(:)]);
    in = in.setVariable('v_data', [t(:), v(:)]);
    out = sim(in);
    ay = out.get('ay_log'); gamma = out.get('gamma_log'); beta = out.get('beta_log');
    n = numel(t); ay = ay(1:n); gamma = gamma(1:n); beta = beta(1:n);
    close_system(h, 0); close_system('Tires', 0); close_system('Bike2DOF', 0);
end

function ref = pr(blockPath, portName)
% '<block name in parent>/<port number>' of the port named portName, found BY NAME.
    parts = strsplit(blockPath, '/');
    nameInParent = parts{end};
    for kind = {'Inport', 'Outport'}
        ports = find_system(blockPath, 'SearchDepth', 1, 'BlockType', kind{1});
        for k = 1:numel(ports)
            if strcmp(get_param(ports{k}, 'Name'), portName)
                ref = sprintf('%s/%s', nameInParent, get_param(ports{k}, 'Port'));
                return;
            end
        end
    end
    error('Port "%s" not found in %s', portName, blockPath);
end

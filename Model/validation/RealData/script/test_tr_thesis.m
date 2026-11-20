function test_tr_thesis()
%TEST_TR_THESIS Check tr_thesis.m against the T_r output of the thesis model Tires.mdl (driven through Tires + Bike2DOF as in Plant.mdl).
%   Two parameter sets (nominal and non-nominal e_c, t_0, C_alpha_f, mass) and two mu values (1 and 0.4), steering large enough to drive the
%   pneumatic trail to zero. Reference: T_r from Tires.mdl times n_st, against tr_thesis(alpha_f, F_yf, ...) with alpha_f rebuilt from the
%   logged beta, gamma, v and the road-wheel angle. Tolerance 1e-6 of the peak torque.
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
addpath(fullfile(modelDir, 'shared')); setup_paths; addpath(scriptDir);
plantDir = fullfile(modelDir, 'original', 'PRSM', 'Plant');
evalin('base', 'load_plant;');
raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
nom = struct('m', raw.cum2.m.value, 'lf', raw.cum2.l_f.value, 'lr', raw.cum2.l_r.value, 'Iz', raw.cum3.Iz.value, 'g', raw.cum2.g.value, ...
    'Caf', raw.cum2.C_alpha_f.value, 'Car', raw.cum2.C_r.value, 'C', raw.cum2.C.value, 'E', raw.cum2.E.value, ...
    't0', raw.cum2.t_0.value, 'ep0', raw.cum2.e_p0.value);
nst = raw.cum2.n_st.value;
alt = nom; alt.m = 1900; alt.lf = 1.3; alt.lr = 1.4; alt.Iz = 3000; alt.Caf = 220000; alt.Car = 230000; alt.t0 = 0.04; alt.ep0 = 0.07;
sets = {nom, alt}; names = {'nominal', 'non-nominal'};
dt = 0.01; t = (0:dt:30)';
delta = 0.03 * sin(2*pi*t/7) + 0.01 * sin(2*pi*t/2.3);
v = 20 + 5 * sin(2*pi*t/13);
for k = 1:numel(sets)
    p = sets{k};
    for mu = [1 0.4]
        sc = 1 + 0.6 * (mu < 1) * (k == 1) - 0.2 * (mu < 1) * (k == 2);     % amplitude scale: bigger on low mu so t_p reaches zero, but stays stable
        assignin('base', 'm', p.m); assignin('base', 'l_f', p.lf); assignin('base', 'l_r', p.lr); assignin('base', 'Iz', p.Iz);
        assignin('base', 'C_alpha_f', p.Caf); assignin('base', 'C_r', p.Car); assignin('base', 't_0', p.t0); assignin('base', 'e_p0', p.ep0);
        evalin('base', 'load_derived;');
        Fzf = p.m * p.g * p.lr / (p.lf + p.lr);
        [Tr, Fyf, beta, gamma] = run_models(plantDir, t, sc * delta * nst, v, mu, dt);
        af = sc * delta - beta - p.lf * gamma ./ v;
        [~, Mw] = tr_thesis(af, Fyf, mu, p.Caf, Fzf, p.ep0 - p.t0, p.t0);
        ok = abs(af) < 0.6;      % the block uses sgn*tan, the thesis equation |tan|: they differ only beyond 90 deg (spin), outside the small-angle range
        e = max(abs(Mw(ok) - Tr(ok) * nst)) / max(abs(Tr(ok) * nst));
        zero = nnz(ok & abs(tan(af)) > 3*mu*Fzf/p.Caf) / nnz(ok);
        fprintf('[tr_thesis] %-11s mu %.1f: %d%% of samples compared, peak M_w %.1f N.m, fraction with t_p = 0: %.2f, relative error %.2e\n', names{k}, mu, round(100*mean(ok)), max(abs(Mw(ok))), zero, e);
        assert(e < 1e-6, 'tr_thesis differs from Tires.mdl (%s, mu %.1f)', names{k}, mu);
    end
end
evalin('base', 'load_plant;');
fprintf('[TrThesis] TEST PASS\n');
end

function [Tr, Fyf, beta, gamma] = run_models(plantDir, t, theta2, v, mu, dt)
    h = 'test_tr_thesis_harness';
    if bdIsLoaded(h), close_system(h, 0); end
    new_system(h);
    for nm = {'Tires', 'Bike2DOF'}
        if bdIsLoaded(nm{1}), close_system(nm{1}, 0); end
        load_system(fullfile(plantDir, [nm{1} '.mdl']));
        subs = find_system(nm{1}, 'SearchDepth', 1, 'BlockType', 'SubSystem');
        add_block(subs{1}, [h '/' nm{1}]);
    end
    add_block('simulink/Sources/From Workspace', [h '/th2'], 'VariableName', 'th2_data', 'Interpolate', 'on', 'OutputAfterFinalValue', 'Holding final value');
    add_block('simulink/Sources/From Workspace', [h '/vin'], 'VariableName', 'v_data', 'Interpolate', 'on', 'OutputAfterFinalValue', 'Holding final value');
    add_block('simulink/Sources/Constant', [h '/mu'], 'Value', num2str(mu));
    for o = {'Tr', 'Fyf', 'gamma', 'beta'}
        add_block('simulink/Sinks/To Workspace', [h '/' o{1} '_out'], 'VariableName', [o{1} '_log'], 'SaveFormat', 'Array', 'SampleTime', num2str(dt));
    end
    ln = @(a, b) add_line(h, a, b, 'autorouting', 'on');
    ln('th2/1', pr([h '/Tires'], 'theta2'));  ln('vin/1', pr([h '/Tires'], 'v'));  ln('mu/1', pr([h '/Tires'], 'mu'));
    ln('vin/1', pr([h '/Bike2DOF'], 'v'));
    ln(pr([h '/Bike2DOF'], 'beta'), pr([h '/Tires'], 'beta'));
    ln(pr([h '/Bike2DOF'], 'gamma'), pr([h '/Tires'], 'gamma'));
    ln(pr([h '/Tires'], 'F_yf'), pr([h '/Bike2DOF'], 'F_yf'));
    ln(pr([h '/Tires'], 'F_yr'), pr([h '/Bike2DOF'], 'F_yr'));
    ln(pr([h '/Tires'], 'T_r'), 'Tr_out/1');
    ln(pr([h '/Tires'], 'F_yf'), 'Fyf_out/1');
    ln(pr([h '/Bike2DOF'], 'gamma'), 'gamma_out/1');
    ln(pr([h '/Bike2DOF'], 'beta'), 'beta_out/1');
    set_param(h, 'Solver', 'ode4', 'FixedStep', '0.002', 'StopTime', num2str(t(end)), 'ReturnWorkspaceOutputs', 'on');
    in = Simulink.SimulationInput(h);
    in = in.setVariable('th2_data', [t(:), theta2(:)]);
    in = in.setVariable('v_data', [t(:), v(:)]);
    out = sim(in);
    n = numel(t);
    Tr = out.get('Tr_log'); Fyf = out.get('Fyf_log'); gamma = out.get('gamma_log'); beta = out.get('beta_log');
    Tr = Tr(1:n); Fyf = Fyf(1:n); gamma = gamma(1:n); beta = beta(1:n);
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
    error('port %s not found in %s', portName, blockPath);
end

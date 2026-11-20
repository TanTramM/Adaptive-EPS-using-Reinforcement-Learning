function export_ssw_pose(ctrl, tag, seed, cases)
%EXPORT_SSW_POSE Run SSW cases of one closed loop and write the vehicle pose (X, Y, psi) for the 3D visualisation, in Model/VDB/temp_test/<ctrl>/Result/.
%   export_ssw_pose('MapPID', '', 99999)                    loop Model_MapPID (paper Plant), all SSW cases
%   export_ssw_pose('Map', 'VDBTireLag', 99999, {'SLIP'})   loop Model_Map_VDBTireLag, SLIP only
%   The closed-loop models do not log gamma, so the Plant output 'gamma' is logged by switching on signal logging on that port IN MEMORY
%   only (the model file is not saved). Pose of the 2-DOF body: psi = int(gamma), beta_dot = a_y/v - gamma (exact, because the Plant computes
%   a_y = (F_yf + F_yr)/m and m v (beta_dot + gamma) = F_yf + F_yr), X = int(v cos(psi + beta)), Y = int(v sin(psi + beta)); trapezoidal
%   integration on the 1 ms case grid. Output <ctrl>[_<tag>]_<CASE>_pose_<sens>.csv: t, X, Y, psi, beta, gamma, v, mu, theta1, a_y, T_s,
%   T_d_ref, e_T, T_a. Same cases, parameters and noise as run_cases / export_ssw_signals.
    if nargin < 2, tag = ''; end
    if nargin < 3, seed = 99999; end
    scriptDir = fileparts(mfilename('fullpath'));
    tempDir = fileparts(scriptDir);
    modelDir = fileparts(fileparts(tempDir));
    addpath(fullfile(modelDir, 'shared')); setup_paths; use_sim_tmp;
    evalin('base', ['load_' lower(ctrl)]);
    if isempty(tag)
        name = ctrl;
    else
        name = [ctrl '_' tag];
        addpath(fullfile(tempDir, ctrl));
        evalin('base', 'load_plant_vdb');
    end
    mdl = ['Model_' name];
    outDir = fullfile(tempDir, ctrl, 'Result'); if ~isfolder(outDir), mkdir(outDir); end
    noiseVars = sensor_noise_vars(seed); sens = sensor_tag(seed);
    TC = make_cases('SSW');
    if nargin >= 4 && ~isempty(cases), TC = TC(ismember({TC.tag}, cases)); end
    load_system(mdl);
    logGamma(mdl);
    for k = 1:numel(TC)
        S = TC(k);
        assignin('base', 'sc_theta1', [S.t S.theta1]); assignin('base', 'sc_v', [S.t S.v]); assignin('base', 'sc_mu', [S.t S.mu]);
        if evalin('base', 'exist(''vdb_v0'', ''var'')'), assignin('base', 'vdb_v0', S.v(1)); end
        in = Simulink.SimulationInput(mdl);
        in = in.setModelParameter('StopTime', sprintf('%.15g', S.t(end)), 'SignalLogging', 'on', 'SignalLoggingName', 'pose_logs');
        fn = fieldnames(noiseVars);
        for i = 1:numel(fn), in = in.setVariable(fn{i}, noiseVars.(fn{i})); end
        so = sim(in);
        t = S.t(:);
        g = so.pose_logs.get('pose_gamma').Values;
        L.gamma = resample1(g, t, 'linear');
        names = {'a_y', 'T_s', 'T_d_ref', 'e_T', 'T_a'};
        for i = 1:numel(names)
            m = 'linear'; if strcmp(names{i}, 'T_a'), m = 'previous'; end
            L.(names{i}) = resample1(so.get(['log_' names{i}]), t, m);
        end
        v = S.v(:);
        psi = cumtrapz(t, L.gamma);
        beta = cumtrapz(t, L.a_y ./ v - L.gamma);
        X = cumtrapz(t, v .* cos(psi + beta));
        Y = cumtrapz(t, v .* sin(psi + beta));
        T = table(t, X, Y, psi, beta, L.gamma, v, S.mu(:), S.theta1(:), L.a_y, L.T_s, L.T_d_ref, L.e_T, L.T_a, ...
            'VariableNames', {'t', 'X', 'Y', 'psi', 'beta', 'gamma', 'v', 'mu', 'theta1', 'a_y', 'T_s', 'T_d_ref', 'e_T', 'T_a'});
        f = fullfile(outDir, sprintf('%s_%s_pose_%s.csv', name, S.tag, sens));
        writetable(T, f);
        Simulink.sdi.clear;
        fprintf('export_ssw_pose: %s %s done, path %.0f m, max |Y| %.1f m, RMS e_T %.4f N.m -> %s\n', name, S.tag, X(end), max(abs(Y)), ...
            sqrt(mean(L.e_T(t >= 2).^2)), f);
    end
end

function logGamma(mdl)
% switch on signal logging (in memory, not saved) on the Plant output port named 'gamma'
    pl = find_system(mdl, 'LookUnderMasks', 'all', 'FollowLinks', 'on', 'Name', 'Plant');
    pl = pl(cellfun(@(b) strcmp(get_param(b, 'Type'), 'block'), pl));
    assert(~isempty(pl), 'export_ssw_pose: no block named Plant in %s', mdl);
    b = pl{1};
    op = find_system(b, 'SearchDepth', 1, 'LookUnderMasks', 'all', 'FollowLinks', 'on', 'BlockType', 'Outport', 'Name', 'gamma');
    assert(~isempty(op), 'export_ssw_pose: Plant has no outport gamma');
    ph = get_param(b, 'PortHandles');
    h = ph.Outport(str2double(get_param(op{1}, 'Port')));
    set_param(h, 'DataLogging', 'on', 'DataLoggingNameMode', 'Custom', 'DataLoggingName', 'pose_gamma');
end

function y = resample1(ts, t, method)
    [tu, iu] = unique(ts.Time, 'last');
    y = interp1(tu, double(squeeze(ts.Data(iu))), t, method, 'extrap');
    y = y(:);
end

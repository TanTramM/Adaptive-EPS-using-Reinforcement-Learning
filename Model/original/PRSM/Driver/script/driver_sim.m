function L = driver_sim(mdl, Dk, drive, noiseVars)
%DRIVER_SIM Run one scene on a closed-loop model and return the logs on the 1 ms grid of the scene.
%   L = driver_sim('Model_Map_DriverC', Dk, struct('Th', T_h), noiseVars)      hand-force driver: sc_Th = T_h(t)
%   L = driver_sim('Model_Map',         Dk, struct('theta1', theta1), noiseVars)  rigid driver of the scoring cases: sc_theta1 = angle table
%   noiseVars = sensor_noise_vars(seed) (struct) or sensor_noise_vars([]) for ideal sensors. Simulink.sdi.clear is called after the run.
    t = Dk.t;
    if isfield(drive, 'Th'), assignin('base', 'sc_Th', [t drive.Th(:)]); else, assignin('base', 'sc_theta1', [t drive.theta1(:)]); end
    assignin('base', 'sc_v', [t Dk.v(:)]);
    assignin('base', 'sc_mu', [t Dk.mu(:)]);
    if ~bdIsLoaded(mdl), load_system(mdl); end
    in = Simulink.SimulationInput(mdl);
    in = in.setModelParameter('StopTime', sprintf('%.15g', t(end)));
    fn = fieldnames(noiseVars);
    for k = 1:numel(fn), in = in.setVariable(fn{k}, noiseVars.(fn{k})); end
    so = sim(in);
    Simulink.sdi.clear;
    L.t = t; L.v = Dk.v; L.mu = Dk.mu;
    names = {'T_s', 'T_d_ref', 'e_T', 'T_a', 'a_y'};
    if isfield(drive, 'Th'), names = [names, {'theta1', 'gamma', 'theta2_dot'}]; end
    for i = 1:numel(names)
        ts = so.get(['log_' names{i}]);
        [tu, iu] = unique(ts.Time, 'last');
        method = 'linear'; if strcmp(names{i}, 'T_a'), method = 'previous'; end   % held between controller samples
        d = squeeze(ts.Data); L.(names{i}) = interp1(tu, d(iu), t, method, 'extrap');
    end
    if ~isfield(drive, 'Th'), L.theta1 = drive.theta1(:); end
end

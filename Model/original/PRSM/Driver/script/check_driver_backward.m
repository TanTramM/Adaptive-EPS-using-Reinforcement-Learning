function check_driver_backward(ctrlName, sceneTag)
%CHECK_DRIVER_BACKWARD D3: the backward check that proves the wiring of Model_<ctrl>_DriverC.
%   Run the ORIGINAL Model_<ctrl> (rigid driver) on a scene with ideal sensors, compute the hand force that would give exactly this motion,
%       T_d(t) = J_h*theta1_ddot + C_h*theta1_dot + K_h*theta1 + T_s(t)      (equation D1 solved for the force, T_s of the run),
%   feed it to Model_<ctrl>_DriverC as T_h: theta1 must repeat the original theta1 (the difference is only numerical).
%   Writes Result/PRSM/Driver/<ctrl>_<scene>_check_ideal.png and .csv. Errors (stop rule of the user) if the difference is large.
    if nargin < 2, sceneTag = 'pud_orig'; end
    scriptDir = fileparts(mfilename('fullpath')); driverDir = fileparts(scriptDir); modelDir = fileparts(fileparts(fileparts(driverDir)));
    driver_env('main');
    run(fullfile(modelDir, 'original', 'Controllers', ctrlName, ['load_' lower(ctrlName) '.m']));
    run(fullfile(driverDir, 'load_driver.m'));
    J = evalin('base', 'Driver_J'); Cd = evalin('base', 'Driver_C'); Kd = evalin('base', 'Driver_K');
    dc = make_driver_cases(); Dk = dc(strcmp({dc.tag}, sceneTag));
    cm = ['Model_' ctrlName '_DriverC'];
    if ~exist(fullfile(driverDir, [cm '.slx']), 'file'), build_closed_loop_driver(ctrlName); end
    noise = sensor_noise_vars([]);
    Lr = driver_sim(['Model_' ctrlName], Dk, struct('theta1', Dk.theta1_tgt), noise);
    th = Dk.theta1_tgt; t = Dk.t; dt = t(2) - t(1);
    w = gradient(th, dt); a = gradient(w, dt);
    Td = J * a + Cd * w + Kd * th + Lr.T_s;
    Lf = driver_sim(cm, Dk, struct('Th', Td), noise);
    err = Lf.theta1 - th;
    [mx, im] = max(abs(err));
    fprintf('[%s %s] backward check: max |theta1_DriverC - theta1_rigid| = %.3e rad at t = %.2f s (theta1 max %.3f rad); max |T_s diff| = %.3e N.m\n', ...
        ctrlName, sceneTag, mx, t(im), max(abs(th)), max(abs(Lf.T_s - Lr.T_s)));
    out = result_dir('Driver');
    f = figure('Visible', 'off', 'Position', [50 50 1000 750]);
    subplot(3, 1, 1); plot(t, th, 'b', t, Lf.theta1, 'r--', 'LineWidth', 1); grid on; ylabel('\theta_1 [rad]'); legend('rigid (original)', 'DriverC (fed back T_d)');
    title(sprintf('%s %s: backward check, max difference %.2e rad', ctrlName, sceneTag, mx));
    subplot(3, 1, 2); plot(t, Lr.T_s, 'b', t, Lf.T_s, 'r--', 'LineWidth', 1); grid on; ylabel('T_s [N.m]');
    subplot(3, 1, 3); plot(t, err, 'k'); grid on; ylabel('\theta_1 difference [rad]'); xlabel('t [s]');
    exportgraphics(f, fullfile(out, sprintf('%s_%s_check_ideal.png', ctrlName, sceneTag)), 'Resolution', 130); close(f);
    writetable(table(t(1:10:end), th(1:10:end), Lf.theta1(1:10:end), err(1:10:end), Td(1:10:end), Lr.T_s(1:10:end), Lf.T_s(1:10:end), 'VariableNames', ...
        {'t', 'theta1_rigid', 'theta1_driverC', 'diff', 'T_h_fed', 'T_s_rigid', 'T_s_driverC'}), fullfile(out, sprintf('%s_%s_check_ideal.csv', ctrlName, sceneTag)));
    assert(mx < 1e-3 * max(abs(th)) + 1e-6, 'D3 backward check FAILED for %s %s (max difference %.3e rad)', ctrlName, sceneTag, mx);
    fprintf('[Driver %s %s] BACKWARD CHECK PASS\n', ctrlName, sceneTag);
end

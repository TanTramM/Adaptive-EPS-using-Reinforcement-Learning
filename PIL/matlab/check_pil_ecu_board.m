function check_pil_ecu_board(tRun, port)
%CHECK_PIL_ECU_BOARD  Bench check of the ECU mode of the board without Simulink: for every controller the PC sends a synthetic
%   input at 1 kHz (T_s a 0.7 Hz sine, v = 50/3.6 m/s, a_y a slow sine; v and a_y go out every 10 steps) for tRun seconds,
%   then compares every command of the chip with ctrl_sil_d('ecu') fed with the samples the chip says it used.
%   Needs the board, the CP2102, pil_rt_mex and the SIL MEX files.
if nargin < 1 || isempty(tRun), tRun = 60; end
if nargin < 2, port = 'COM3'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(pilDir, 'matlab'), fullfile(pilDir, 'build'));
n = round(tRun * 1000); t = (0:n - 1).' * 1e-3;
U = [6 * sin(2 * pi * 0.7 * t), 50 / 3.6 + 0 * t, 2 * sin(2 * pi * 0.2 * t), 0 * t];
ctrls = {'Map', 'PID', 'MapPID'};
cleaner = onCleanup(@() pil_rt_mex('close'));
ok = true;
for ic = 1:3
    pil_rt_mex('open', port);
    pil_rt_mex('begin', ic, 3, 1);
    for k = 1:n, pil_rt_mex('step', U(k, :)); end
    s = pil_rt_mex('end'); L = pil_rt_mex('log');
    pil_rt_mex('close');
    m = numel(L.rx_tick);
    complete = isequal(L.rx_tick(:).', 1:m);
    kt = L.rx_k_used; ke = L.rx_k_esc;
    X = [U(kt, 1), U(ke, 2), U(ke, 3)];
    ctrl_sil_d('init', ic); yd = ctrl_sil_d('ecu', double(single(X)));
    e = max(abs(L.rx_y - yd));
    phase = all(mod(ke - 1, 10) == 0);
    fprintf(['%-6s ticks %d frames %d (complete %d) miss %d txdrop %d rxbad %d pcbad %d | TS frames %d ESC frames %d | stale TS %d ESC %d | ' ...
        'ctrl max %.2f us resp max %.2f us | age TS mean %.0f max %.0f us, ESC max %.0f us | max |chip - double| %.3g N.m\n'], ctrls{ic}, ...
        s.ticks, m, complete, s.miss, s.tx_drop, s.rx_bad, s.pc_bad_frames, s.rx_frames, s.esc_frames, s.ts_stale, s.esc_stale, ...
        s.max_ctrl_cyc / 100, s.max_resp_cyc / 100, mean(L.rx_age_ts_us), max(L.rx_age_ts_us), max(L.rx_age_esc_us), e);
    ok = ok && complete && s.miss == 0 && s.tx_drop == 0 && s.rx_bad == 0 && s.rx_frames == n && s.esc_frames == ceil(n / 10) && ...
        phase && e < 0.01;
end
if ok, disp('[CheckEcuBoard] PASS'); else, disp('[CheckEcuBoard] FAIL'); end
end

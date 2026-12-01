function check_pil_board(nReplay, port)
%CHECK_PIL_BOARD  After flashing: (1) the step-by-step mode gives bit for bit the outputs recorded on 2026-11-25
%   (PIL_replay_<Ctrl>_SLIP_s99999.mat), first nReplay samples; (2) the real-time mode starts, runs 3 s with constant inputs,
%   stops, and reports its counters.
if nargin < 1, nReplay = 5000; end
if nargin < 2, port = 'COM3'; end
pilDir = fileparts(fileparts(mfilename('fullpath'))); res = fullfile(pilDir, 'results');
addpath(fullfile(pilDir, 'matlab'), fullfile(pilDir, 'build'));
ctrls = {'Map', 'PID', 'MapPID'};
pil_step('close');
for ic = 1:3
    io = load(fullfile(res, sprintf('PIL_%s_SLIP_io_s99999.mat', ctrls{ic})));
    R = load(fullfile(res, sprintf('PIL_replay_%s_SLIP_s99999.mat', ctrls{ic})));
    u = io.u; u(:, 4) = [0; io.u(1:end-1, 4)];
    pil_step('mode', 'pil', port); pil_step('begin', ic);
    y = pil_step('run', u(1:nReplay, :)); L = pil_step('log'); pil_step('end');
    fprintf('CHECK step mode %-6s N=%d  max|y - y_25/11| = %.3g  (bit exact: %d)  cycles mean %.0f max %.0f\n', ctrls{ic}, nReplay, ...
        max(abs(y - R.y(1:nReplay))), isequal(y, R.y(1:nReplay)), mean(L.cycles), max(L.cycles));
end
pil_serial('close');
for ic = 1:3
    pil_rt_mex('open', port);
    pil_rt_mex('begin', ic, 1, 1);
    for k = 1:3000, pil_rt_mex('step', [1.5 20 1.0 0]); end
    s = pil_rt_mex('end'); L = pil_rt_mex('log'); pil_rt_mex('close');
    D = (1:numel(L.t)).' - L.k_used; D = D(L.k_used > 0);
    fprintf(['CHECK rt mode %-6s PC steps %d, chip ticks %d, frames at PC %d, miss %d, tx drop %d, rx bad %d, pc bad %d, reuse %d\n' ...
             '      delay steps: mean %.3f median %g max %g | ctrl max %.1f us, period dev max %.2f us, latency max %.2f us, response max %.1f us\n' ...
             '      PC step lateness max %.3f ms, I/O per step mean %.1f us max %.1f us, write waits %d\n'], ctrls{ic}, s.pc_steps, s.ticks, s.pc_frames, ...
        s.miss, s.tx_drop, s.rx_bad, s.pc_bad_frames, s.reuse, mean(D), median(D), max(D), s.max_ctrl_cyc / 100, s.max_dper_cyc / 100, ...
        s.max_lat_cyc / 100, s.max_resp_cyc / 100, 1e3 * max(L.t - (0:numel(L.t) - 1).' * 1e-3), 1e6 * mean(L.t_io), 1e6 * max(L.t_io), s.pc_write_waits);
end
disp('[CheckPilBoard] DONE');
end

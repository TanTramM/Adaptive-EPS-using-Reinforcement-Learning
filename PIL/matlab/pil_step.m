function varargout = pil_step(cmd, varargin)
%PIL_STEP  One controller step in one of four modes; called from the MATLAB Function block of Model_<Ctrl>_PIL.
%   pil_step('mode', 'sil_d'|'sil_s'|'pil'|'rt' [, 'COM3' [, satMode]])   choose the mode (default 'sil_d') and the port;
%                               'rt' = real-time mode of the board (pil_rt_mex): the call paces the simulation at 1 ms of wall
%                               clock, sends the input and returns the newest output of the chip without waiting for it.
%                               satMode (rt only, default 1): 3 = ECU mode (the chip limits the command, two sensor streams;
%                               the thesis runs), 1 send the saturation deficit, 0 send T_a_lim (pil_proto.h)
%   R = pil_step('rtlog')       counters of the chip and logs of the last 'rt' run (set at 'end')
%   pil_step('begin', id)       start a run: reset the step counter and the log, init the controller (id 1 Map, 2 PID, 3 MapPID);
%                               'pil' opens the port if it is closed, pings the board and sends INIT
%   y = pil_step('step', u)     u = [T_s v a_y T_a_lim] (double); returns T_a (double)
%   Y = pil_step('run', U)      N x 4 inputs in order, N outputs (open-loop replay; same modes)
%   L = pil_step('log')         per-step log of the current run (struct, trimmed to the steps done)
%   pil_step('end')             end of a run (StopFcn of the model): closes the port of 'pil'
%   pil_step('close')           same as 'end' and also forgets the log
%   m = pil_step('getmode')
% 'sil_d' and 'sil_s' call the MEX files of PIL_C (ctrl_sil_d: double, ctrl_sil_s: single); 'pil' calls pil_serial.
% Log L: k, T_a (N x 1), u (N x 4, the inputs given), cycles (DWT cycles of ctrl_step, 0 in the sil modes), tcall (time since
% 'begin' at the start of the call, s), tin (time spent inside this function per step, s: the round trip to the board in 'pil').
% tcall(k+1) - tcall(k) - tin(k) is the time Simulink and the other blocks use between two calls.
% Plan: PIL/docs/KeHoach_PIL.md section 5.3.
persistent mode port ctrlId k n T_a cyc tcall tin Uin0 t0 running satMode rtLog
if isempty(mode), mode = 'sil_d'; port = 'COM3'; k = 0; n = 0; running = false; ctrlId = 0; satMode = 1; rtLog = []; end

switch lower(cmd)
    case 'mode'
        m = lower(varargin{1});
        if ~any(strcmp(m, {'sil_d', 'sil_s', 'pil', 'rt'})), error('pil_step:mode', 'mode must be sil_d, sil_s, pil or rt'); end
        mode = m;
        if numel(varargin) > 1, port = varargin{2}; end
        if numel(varargin) > 2, satMode = varargin{3}; end
    case 'getmode'
        varargout{1} = mode;
    case 'begin'
        ctrlId = varargin{1};
        k = 0; n = 0; cap = 1024;
        T_a = zeros(cap, 1); cyc = zeros(cap, 1); tcall = zeros(cap, 1); tin = zeros(cap, 1); Uin0 = zeros(cap, 4);
        switch mode
            case 'sil_d', ctrl_sil_d('init', ctrlId);
            case 'sil_s', ctrl_sil_s('init', ctrlId);
            case 'pil'
                if ~pil_serial('isopen'), pil_serial('open', port); end
                r = pil_serial('ping');
                if r.status ~= 0, error('pil_step:ping', 'PING status %d', r.status); end
                r = pil_serial('init', ctrlId);
                if r.status ~= 0, error('pil_step:init', 'INIT status %d', r.status); end
            case 'rt'
                pil_serial('close');                       % the port is exclusive
                pil_rt_mex('open', port);
                rtLog = [];
                pil_rt_mex('begin', ctrlId, satMode, 1);
        end
        running = true; t0 = tic;
    case 'step'
        if ~running, error('pil_step:notbegun', 'call pil_step(''begin'', id) first'); end
        tc = toc(t0);
        u = double(varargin{1}(:).');
        k = k + 1;
        ts = tic;
        switch mode
            case 'sil_d', y = ctrl_sil_d('step', u); c = 0;
            case 'sil_s', y = ctrl_sil_s('step', u); c = 0;
            case 'pil'
                r = pil_serial('step', k, u);
                y = r.T_a; c = r.cycles;
            case 'rt', y = pil_rt_mex('step', u); c = 0;
        end
        dt = toc(ts);
        if k > numel(T_a)
            grow = numel(T_a);
            T_a(end + grow, 1) = 0; cyc(end + grow, 1) = 0; tcall(end + grow, 1) = 0; tin(end + grow, 1) = 0; Uin0(end + grow, 4) = 0;
        end
        T_a(k) = y; cyc(k) = c; tcall(k) = tc; tin(k) = dt; Uin0(k, :) = u; n = k;
        varargout{1} = y;
    case 'run'
        Um = varargin{1};
        Y = zeros(size(Um, 1), 1);
        for i = 1:size(Um, 1), Y(i) = pil_step('step', Um(i, :)); end
        varargout{1} = Y;
    case 'log'
        varargout{1} = struct('mode', mode, 'ctrlId', ctrlId, 'k', (1:n).', 'T_a', T_a(1:n), 'u', Uin0(1:n, :), ...
                              'cycles', cyc(1:n), 'tcall', tcall(1:n), 'tin', tin(1:n));
    case 'rtlog'
        varargout{1} = rtLog;
    case {'end', 'close'}
        if strcmp(mode, 'rt') && running
            stats = pil_rt_mex('end');
            rtLog = pil_rt_mex('log');
            rtLog.stats = stats; rtLog.satMode = satMode;
            pil_rt_mex('close');
        end
        running = false;
        if strcmp(mode, 'pil'), pil_serial('close'); end
        if strcmpi(cmd, 'close'), T_a = []; cyc = []; tcall = []; tin = []; Uin0 = []; n = 0; k = 0; end
    otherwise
        error('pil_step:cmd', 'unknown command %s', cmd);
end
end

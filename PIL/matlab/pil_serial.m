function varargout = pil_serial(cmd, varargin)
%PIL_SERIAL  Serial link to the STM32F411 PIL firmware, through .NET System.IO.Ports.SerialPort (not MATLAB serialport).
%   pil_serial('open', 'COM3')        open the port (921600 8N1); closes a port left open before
%   pil_serial('close')               close the port explicitly (also done by an onCleanup when this function is cleared)
%   tf = pil_serial('isopen')
%   r  = pil_serial('ping')           r.cycles holds the core clock in Hz, r.T_a = 1
%   r  = pil_serial('init', id)       id 1 Map, 2 PID, 3 MapPID
%   r  = pil_serial('step', k, u)     u = [T_s v a_y T_a_lim]; r.T_a, r.cycles (DWT cycles of ctrl_step only), r.k
%   req = pil_serial('pack', cmd, id, k, u)   26-byte request (no port needed)
%   r   = pil_serial('unpack', bytes20)       parse a 20-byte reply (no port needed)
%   ok  = pil_serial('selftest')              offline check: CRC value, pack against the C frame, unpack, bad CRC
% Packet format: PIL/docs/KeHoach_PIL.md section 4.3. Request 26 bytes (A5 5A, cmd, id, k uint32, 4 x float32, CRC16),
% reply 20 bytes (A5 5A, cmd, status, k, T_a float32, cycles uint32, 2 spare, CRC16). Little-endian.
% Reply wait is 0.5 s; on timeout, bad CRC or status 1 the request is sent once more (input buffer cleared first);
% a second failure raises an error that names the step k. flush is never called per step.
% r fields: crcOk, cmd, status, k, T_a, cycles.
persistent sp cleaner
switch lower(cmd)
    case 'open'
        closePort();
        NET.addAssembly('System');
        p = System.IO.Ports.SerialPort(varargin{1}, 921600, System.IO.Ports.Parity.None, 8, System.IO.Ports.StopBits.One);
        p.Handshake = System.IO.Ports.Handshake.None;
        p.ReadTimeout = 500; p.WriteTimeout = 500;
        p.ReadBufferSize = 65536;
        p.Open();
        p.DiscardInBuffer(); p.DiscardOutBuffer();
        sp = p;
        cleaner = onCleanup(@() closePort()); %#ok<NASGU>
    case 'close'
        closePort();
    case 'isopen'
        varargout{1} = ~isempty(sp) && sp.IsOpen;
    case 'ping'
        varargout{1} = txrx(pack(3, 0, 0, [0 0 0 0]));
    case 'init'
        varargout{1} = txrx(pack(1, varargin{1}, 0, [0 0 0 0]));
    case 'step'
        varargout{1} = txrx(pack(2, 0, varargin{1}, varargin{2}));
    case 'pack'
        varargout{1} = pack(varargin{:});
    case 'unpack'
        varargout{1} = unpack(varargin{1});
    case 'selftest'
        varargout{1} = selftest();
    otherwise
        error('pil_serial:cmd', 'unknown command %s', cmd);
end

    function closePort()
        if ~isempty(sp)
            try, if sp.IsOpen, sp.Close(); end, catch, end
            try, sp.Dispose(); catch, end
        end
        sp = []; cleaner = [];
    end

    function r = txrx(req)
        if isempty(sp) || ~sp.IsOpen, error('pil_serial:closed', 'port is not open: pil_serial(''open'', ''COMx'')'); end
        k = double(typecast(req(5:8), 'uint32'));
        for attempt = 1:2
            if attempt > 1, sp.DiscardInBuffer(); end   % only before a resend
            sp.Write(req, 0, 26);
            try
                rep = readExact(20);
                r = unpack(rep);
                if r.crcOk && r.status ~= 1 && r.cmd == double(req(3)), return; end
            catch
            end
        end
        error('pil_serial:link', 'no valid reply after resend (cmd %d, step k = %d)', req(3), k);
    end

    function b = readExact(n)
        buf = NET.createArray('System.Byte', n);
        got = 0;
        while got < n
            got = got + double(sp.Read(buf, got, n - got));   % throws System.TimeoutException after ReadTimeout
        end
        b = uint8(buf);
    end
end

function req = pack(cmd, id, k, u)
req = zeros(1, 26, 'uint8');
req(1:2) = [165 90];
req(3) = cmd; req(4) = id;
req(5:8) = typecast(uint32(k), 'uint8');
req(9:24) = typecast(single(u(:).'), 'uint8');
req(25:26) = typecast(pil_crc16(req(3:24)), 'uint8');
end

function r = unpack(b)
b = uint8(b(:).');
r = struct('crcOk', false, 'cmd', 0, 'status', 255, 'k', 0, 'T_a', NaN, 'cycles', 0);
if numel(b) ~= 20 || b(1) ~= 165 || b(2) ~= 90, return; end
r.crcOk = typecast(b(19:20), 'uint16') == pil_crc16(b(3:18));
r.cmd = double(b(3)); r.status = double(b(4));
r.k = double(typecast(b(5:8), 'uint32'));
r.T_a = double(typecast(b(9:12), 'single'));
r.cycles = double(typecast(b(13:16), 'uint32'));
end

function ok = selftest()
ok = pil_crc16('selftest');
req = pack(2, 0, 12345, [1.5 -2 0.25 30]);
ok = ok && numel(req) == 26 && typecast(req(25:26), 'uint16') == pil_crc16(req(3:24));
cFrame = uint8([165 90 2 0 57 48 0 0 0 0 192 63 0 0 0 192 0 0 128 62 0 0 240 65 122 27]);   % built by pil_req_build() in PIL/c/pil_proto.c
ok = ok && isequal(req, cFrame);
rep = zeros(1, 20, 'uint8'); rep(1:2) = [165 90]; rep(3:4) = [2 0];
rep(5:8) = typecast(uint32(7), 'uint8'); rep(9:12) = typecast(single(3.25), 'uint8');
rep(13:16) = typecast(uint32(1234), 'uint8'); rep(19:20) = typecast(pil_crc16(rep(3:18)), 'uint8');
r = unpack(rep);
ok = ok && r.crcOk && r.k == 7 && r.T_a == 3.25 && r.cycles == 1234 && r.status == 0;
rep(10) = bitxor(rep(10), uint8(1)); ok = ok && ~unpack(rep).crcOk;
ok = ok && ~unpack(rep(1:19)).crcOk;
if ok, disp('[PilSerial] selftest PASS'); else, disp('[PilSerial] selftest FAIL'); end
end

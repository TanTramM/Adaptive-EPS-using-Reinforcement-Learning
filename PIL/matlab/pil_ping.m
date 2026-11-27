function res = pil_ping(port, nSteps)
% PIL_PING  Quick link test of the STM32F411 firmware from MATLAB (no Simulink). Self-contained.
%   res = pil_ping('COM5')            PING, then INIT + 10000 STEP for each of Map, PID, MapPID
%   res = pil_ping('COM5', 2000)      nSteps STEP per controller
%   pil_ping('selftest')              offline: CRC check value and frame round trip, no board needed
% Packet format: PIL/docs/KeHoach_PIL.md section 3.3 (26-byte request, 20-byte reply, CRC-16/CCITT-FALSE).
% Checks the echoed command and k, status 0 and the reply CRC for every step; with ctrl_sil_s built
% (PIL_C) it also reports the largest |T_a(chip) - T_a(SIL-s)| of the same synthetic input.
% res fields: ok, nSteps, loopMean, loopMax (s, PC side), cycMean, cycMax (DWT cycles of ctrl_step),
%   coreHz, maxDiffSilS (per controller, NaN when ctrl_sil_s is missing).
if nargin < 1, port = ''; end
if nargin < 2, nSteps = 10000; end
if strcmp(port, 'selftest'), res = selftest(); return; end
if isempty(port)
    NET.addAssembly('System');
    lst = cell(System.IO.Ports.SerialPort.GetPortNames());
    if isempty(lst), error('pil_ping:noPort', 'No serial port found: connect the CP2102.'); end
    port = char(lst{end});
    fprintf('pil_ping: using %s\n', port);
end

% .NET SerialPort (plan 3.3): MATLAB's serialport adds ~14 ms per round trip, .NET does not.
NET.addAssembly('System');
sp = System.IO.Ports.SerialPort(port, 921600, System.IO.Ports.Parity.None, 8, System.IO.Ports.StopBits.One);
sp.Handshake    = System.IO.Ports.Handshake.None;
sp.ReadTimeout  = 500;       % ms, plan 3.3: wait at most 0.5 s for a reply
sp.WriteTimeout = 500;
sp.Open();
cleaner = onCleanup(@() close_port(sp)); %#ok<NASGU>
sp.DiscardInBuffer();

haveSil = exist('ctrl_sil_s', 'file') == 3;
names = {'Map', 'PID', 'MapPID'};
res = struct('ok', true, 'nSteps', nSteps, 'coreHz', NaN, 'loopMean', nan(1,3), 'loopMax', nan(1,3), ...
             'cycMean', nan(1,3), 'cycMax', nan(1,3), 'maxDiffSilS', nan(1,3));

r = txrx(sp, build_req(3, 0, 0, [0 0 0 0]));
if r.cmd ~= 3 || r.status ~= 0 || r.T_a ~= 1, error('pil_ping:ping', 'PING reply wrong (cmd %d status %d T_a %g)', r.cmd, r.status, r.T_a); end
res.coreHz = r.cycles;
fprintf('PING ok: core clock %.3f MHz\n', res.coreHz / 1e6);

for id = 1:3
    r = txrx(sp, build_req(1, id, 0, [0 0 0 0]));
    if r.status ~= 0, error('pil_ping:init', 'INIT %s: status %d', names{id}, r.status); end
    if haveSil, ctrl_sil_s('init', id); end
    tloop = zeros(nSteps, 1); cyc = zeros(nSteps, 1); dmax = 0;
    for k = 1:nSteps
        in = synth_input(k);
        t0 = tic;
        r = txrx(sp, build_req(2, 0, k, in));
        tloop(k) = toc(t0);
        if r.cmd ~= 2 || r.status ~= 0 || r.k ~= k
            error('pil_ping:step', '%s step %d: cmd %d status %d k %d', names{id}, k, r.cmd, r.status, r.k);
        end
        cyc(k) = r.cycles;
        if haveSil
            ref = ctrl_sil_s('step', double(in));
            dmax = max(dmax, abs(double(r.T_a) - ref));
        end
    end
    res.loopMean(id) = mean(tloop); res.loopMax(id) = max(tloop);
    res.cycMean(id) = mean(cyc);    res.cycMax(id) = max(cyc);
    if haveSil, res.maxDiffSilS(id) = dmax; end
    fprintf('%-7s %d steps ok | PC round trip mean %.2f ms, max %.2f ms | ctrl_step mean %.0f cycles (%.1f us), max %.0f cycles (%.1f us) | max|chip-SILs| %g\n', ...
        names{id}, nSteps, 1e3*mean(tloop), 1e3*max(tloop), mean(cyc), 1e6*mean(cyc)/res.coreHz, max(cyc), 1e6*max(cyc)/res.coreHz, res.maxDiffSilS(id));
end
end

% ------------------------------------------------------------------------------------------------
function in = synth_input(k)
% Deterministic synthetic input [T_s v a_y T_a_lim], units as the Simulink ports (N.m, m/s, m/s^2, N.m).
in = single([3*sin(2*pi*k/1000), 12 + 6*sin(2*pi*k/4000), 4*sin(2*pi*k/1500), 8]);
end

function r = txrx(sp, req)
% Send one request, read one 20-byte reply; on timeout or a bad reply resend once (plan 3.3), then give up.
for attempt = 1:2
    if attempt > 1, sp.DiscardInBuffer(); end
    sp.Write(req, 0, 26);
    try
        rep = read_exact(sp, 20);
        r = parse_rep(rep);
        if r.crcOk && r.status ~= 1, return; end
    catch
    end
end
error('pil_ping:link', 'No valid reply after resend (request cmd %d).', req(3));
end

function out = read_exact(sp, n)
% Read exactly n bytes; sp.Read blocks until at least one byte arrives and throws after ReadTimeout.
buf = NET.createArray('System.Byte', n);
got = 0;
while got < n
    got = got + double(sp.Read(buf, got, n - got));
end
out = uint8(buf);
end

function close_port(sp)
try
    if sp.IsOpen, sp.Close(); end
    sp.Dispose();
catch
end
end

function req = build_req(cmd, id, k, in)
req = zeros(1, 26, 'uint8');
req(1:2) = [165 90];
req(3) = cmd; req(4) = id;
req(5:8) = typecast(uint32(k), 'uint8');
req(9:24) = typecast(single(in(:).'), 'uint8');
req(25:26) = typecast(uint16(crc16(req(3:24))), 'uint8');
end

function r = parse_rep(b)
b = uint8(b(:).');
r = struct('crcOk', false, 'cmd', 0, 'status', 255, 'k', 0, 'T_a', NaN, 'cycles', 0);
if numel(b) ~= 20 || b(1) ~= 165 || b(2) ~= 90, return; end
r.crcOk = typecast(b(19:20), 'uint16') == crc16(b(3:18));
r.cmd = double(b(3)); r.status = double(b(4));
r.k = double(typecast(b(5:8), 'uint32'));
r.T_a = double(typecast(b(9:12), 'single'));
r.cycles = double(typecast(b(13:16), 'uint32'));
end

function c = crc16(bytes)
% CRC-16/CCITT-FALSE: poly 0x1021, init 0xFFFF, no reflection, no final xor.
c = uint16(65535);
for i = 1:numel(bytes)
    c = bitxor(c, bitshift(uint16(bytes(i)), 8));
    for j = 1:8
        if bitand(c, uint16(32768))
            c = bitxor(bitshift(c, 1), uint16(4129));
        else
            c = bitshift(c, 1);
        end
    end
end
end

function res = selftest()
ok = crc16(uint8('123456789')) == hex2dec('29B1');
req = build_req(2, 0, 12345, [1.5 -2 0.25 30]);
ok = ok && numel(req) == 26 && typecast(req(25:26), 'uint16') == crc16(req(3:24));
% the same frame built by pil_req_build() in PIL/c/pil_proto.c (gcc, tested on the PC)
cFrame = uint8([165 90 2 0 57 48 0 0 0 0 192 63 0 0 0 192 0 0 128 62 0 0 240 65 122 27]);
ok = ok && isequal(req, cFrame);
rep = zeros(1, 20, 'uint8'); rep(1:2) = [165 90]; rep(3:4) = [2 0];
rep(5:8) = typecast(uint32(7), 'uint8'); rep(9:12) = typecast(single(3.25), 'uint8');
rep(13:16) = typecast(uint32(1234), 'uint8'); rep(19:20) = typecast(uint16(crc16(rep(3:18))), 'uint8');
r = parse_rep(rep);
ok = ok && r.crcOk && r.k == 7 && r.T_a == 3.25 && r.cycles == 1234;
rep(10) = bitxor(rep(10), uint8(1)); ok = ok && ~parse_rep(rep).crcOk;
res = ok;
if ok, disp('[PilPing] selftest PASS'); else, disp('[PilPing] selftest FAIL'); end
end

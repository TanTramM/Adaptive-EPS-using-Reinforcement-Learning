function c = pil_crc16(bytes)
%PIL_CRC16  CRC-16/CCITT-FALSE (poly 0x1021, init 0xFFFF, no reflection, no final xor) of a byte vector.
%   c = pil_crc16(uint8([49:57]))   % "123456789" -> 0x29B1
%   pil_crc16('selftest')           % prints [PilCrc16] selftest PASS and returns true
% Table driven (256 entries, built once), so one 22-byte frame costs a few microseconds.
persistent tbl
if ischar(bytes) && strcmp(bytes, 'selftest')
    c = pil_crc16(uint8('123456789')) == uint16(hex2dec('29B1'));
    if c, disp('[PilCrc16] selftest PASS'); else, disp('[PilCrc16] selftest FAIL'); end
    return
end
if isempty(tbl)
    tbl = zeros(1, 256, 'uint16');
    for n = 0:255
        r = uint16(bitshift(uint16(n), 8));
        for j = 1:8
            if bitand(r, uint16(32768))
                r = bitxor(bitshift(r, 1), uint16(4129));
            else
                r = bitshift(r, 1);
            end
        end
        tbl(n + 1) = r;
    end
end
c = uint16(65535);
b = uint8(bytes(:).');
for i = 1:numel(b)
    idx = double(bitxor(uint8(bitshift(c, -8)), b(i))) + 1;
    c = bitxor(bitshift(c, 8), tbl(idx));
end
end

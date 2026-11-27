function seg = load_jkk(fileName, dataDir, varargin)
%LOAD_JKK Read one raw Golf file of JKK Dataset 03 (Dr001-Dr003, struct rawData) and return the usable segments at 20 Hz.
%
%   seg = load_jkk('Dr001_2022-03-08_62A_M7A.mat')            default dataDir = <repo>/References/Dataset_JKK/jkk_dataset_03
%   seg = load_jkk(file, [], 'vcut', 20/3.6)                  speed [m/s] below which the time series is cut (default 8 m/s)
%   seg = load_jkk(file, [], 'fc', 0)                         cut-off [Hz] of the low-pass filter (default 3); 0 = no filter, block average only
%
%   Protocol (Documents/Thesis/Verification/TheoDoi_KiemChung.md section 4.2, fixed before any identification):
%     - signals: VelocityX_ESP [m/s], SteeringAngle [rad, road wheel], yawRateESP [rad/s], AccelerationY_ESP [g, times 9.81], SteeringTorque [N.m]
%     - segments: contiguous runs with v > 8 m/s, at least 10 s
%     - yaw-rate samples exactly 0 while |v*delta/L| > 0.05 rad/s are treated as lost (marked, not used for scoring)
%     - block average of 5 samples (100 Hz to 20 Hz), then zero-phase 4th-order Butterworth low-pass at 3 Hz on every signal
%   Output: struct array with fields name, t [s], v, delta, r, ay [m/s2], T, vr (= v.*r, from the processed signals), ok (scoring mask for r), warm (index of first scored sample).

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));          % script -> RealData -> validation -> Model -> repo
if nargin < 2 || isempty(dataDir)
    dataDir = fullfile(repoDir, 'References', 'Dataset_JKK', 'jkk_dataset_03');
end
ip = inputParser;
addParameter(ip, 'vcut', 8);
addParameter(ip, 'fc', 3);
parse(ip, varargin{:});
vcut = ip.Results.vcut; fc = ip.Results.fc;
S = load(fullfile(dataDir, fileName));
x = S.rawData;
v = x.VelocityX_ESP(:); delta = x.SteeringAngle(:); r = x.yawRateESP(:); ay = x.AccelerationY_ESP(:) * 9.81; T = x.SteeringTorque(:);
L = 2.63;                                   % only for the dropout test of the protocol
lost = (r == 0) & (abs(v .* delta / L) > 0.05);
r(lost) = NaN;

fs = 20; blk = 5;
if fc > 0, [bf, af] = butter(4, fc / (fs / 2)); end
valid = v > vcut;
d = diff([0; valid; 0]);
i0 = find(d == 1); i1 = find(d == -1) - 1;
seg = struct('name', {}, 't', {}, 'v', {}, 'delta', {}, 'r', {}, 'ay', {}, 'T', {}, 'vr', {}, 'ok', {}, 'warm', {});
for k = 1:numel(i0)
    if (i1(k) - i0(k) + 1) < 1000, continue; end
    idx = i0(k):i1(k);
    n = floor(numel(idx) / blk) * blk;
    idx = idx(1:n);
    avg = @(y) mean(reshape(y(idx), blk, []), 1, 'omitnan')';
    sv = avg(v); sd = avg(delta); sr = avg(r); sa = avg(ay); sT = avg(T);
    ok = ~isnan(sr);
    sr = fillmissing(sr, 'linear', 'EndValues', 'nearest');
    % filtfilt needs more than 3*filter-order samples; segments are at least 10 s = 200 samples
    if fc > 0
        sv = filtfilt(bf, af, sv); sd = filtfilt(bf, af, sd); sr = filtfilt(bf, af, sr); sa = filtfilt(bf, af, sa); sT = filtfilt(bf, af, sT);
    end
    m = numel(sv);
    seg(end+1) = struct('name', fileName, 't', (0:m-1)' / fs, 'v', sv, 'delta', sd, 'r', sr, 'ay', sa, 'T', sT, 'vr', sv .* sr, 'ok', ok, 'warm', 2 * fs + 1); %#ok<AGROW>
end
end

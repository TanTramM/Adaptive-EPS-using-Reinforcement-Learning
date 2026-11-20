function seg = load_kit(fileName, dataDir)
%LOAD_KIT Read one KIT dynamic file (IONIQ 5, 1 kHz timeseries) and return the usable segments at 20 Hz. Memory-light: only four signals are
%   kept and the 1 kHz arrays are discarded as soon as they are block-averaged.
%
%   seg = load_kit('dynamic_driving_asphalt_a_1.mat')       default dataDir = <repo>/References/Dataset_KIT/10.35097-44a91t97pmnha1k9/data/dataset
%
%   Protocol (TheoDoi_KiemChung.md section 9.2, fixed before any simulation):
%     - signals: delta_stm_rad (effective steering angle of the single-track model), v_x_cor_mps, w_z_cor_radps (yaw rate), a_y_ra_mps2
%       (lateral acceleration at the REAR AXLE)
%     - everything is interpolated onto the time axis of a_y_ra, block-averaged by 50 samples (1 kHz to 20 Hz), then low-passed with a
%       zero-phase 4th-order Butterworth at 3 Hz
%     - a_y at the centre of gravity: a_y,cog = a_y,ra + l_r * d(yaw rate)/dt (derivative of the filtered yaw rate), l_r = 1.437 m
%     - segments: contiguous runs with v_x >= 4 m/s, at least 5 s; the first 1 s of every segment is not scored
%   Output: struct array with fields name, t, v, delta, r, ay (at CoG), vr (= v.*r), warm. Returns [] when a needed signal is missing.

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
if nargin < 2 || isempty(dataDir)
    dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
end
lr = 1.437;                              % from parameter.m of the dataset
need = {'delta_stm_rad', 'v_x_cor_mps', 'w_z_cor_radps', 'a_y_ra_mps2'};
S = load(fullfile(dataDir, fileName), 'data');
x = S.data; clear S
seg = struct('name', {}, 't', {}, 'v', {}, 'delta', {}, 'r', {}, 'ay', {}, 'vr', {}, 'warm', {});
if ~all(isfield(x, need)), return; end
t = x.a_y_ra_mps2.Time(:);
blk = 50; fs = 20; fc = 3;
n = floor(numel(t) / blk) * blk;
sig = zeros(n / blk, 4);
for k = 1:4
    ts = x.(need{k});
    y = interp1(ts.Time(:), ts.Data(:), t(1:n), 'linear', 'extrap');
    sig(:, k) = mean(reshape(y, blk, []), 1)';
end
clear x t
[bf, af] = butter(4, fc / (fs / 2));
d = sig(:, 1); v = sig(:, 2); r = sig(:, 3); a_ra = sig(:, 4);
valid = v >= 4;
dd = diff([0; valid; 0]);
i0 = find(dd == 1); i1 = find(dd == -1) - 1;
for k = 1:numel(i0)
    if (i1(k) - i0(k) + 1) < 5 * fs, continue; end
    j = i0(k):i1(k);
    sd = filtfilt(bf, af, d(j)); sv = filtfilt(bf, af, v(j)); sr = filtfilt(bf, af, r(j)); sa = filtfilt(bf, af, a_ra(j));
    yawacc = gradient(sr, 1 / fs);
    seg(end+1) = struct('name', fileName, 't', (0:numel(j)-1)' / fs, 'v', sv, 'delta', sd, 'r', sr, 'ay', sa + lr * yawacc, 'vr', sv .* sr, 'warm', fs + 1); %#ok<AGROW>
end
end

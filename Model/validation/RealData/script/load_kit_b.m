function seg = load_kit_b(fileName, dataDir, varargin)
%LOAD_KIT_B Read one KIT dynamic file (IONIQ 5, 1 kHz timeseries) and return the usable segments at 20 Hz, processed like load_jkk (way B):
%   NO low-pass filter, only the 50-sample block average (1 kHz to 20 Hz); the series is cut where v < vcut and segments shorter than 10 s are dropped.
%
%   seg = load_kit_b('dynamic_driving_asphalt_a_1.mat')                 default dataDir = <repo>/References/Dataset_KIT/10.35097-44a91t97pmnha1k9/data/dataset
%   seg = load_kit_b(file, [], 'vcut', 20/3.6)                          speed [m/s] below which the series is cut (default 20 km/h, as for the Golf)
%
%   Signals: delta_stm_rad (effective steering angle of the single-track model), v_x_cor_mps, w_z_cor_radps (yaw rate), a_y_ra_mps2
%   (lateral acceleration at the REAR AXLE), all interpolated onto the time axis of a_y_ra. a_y at the centre of gravity:
%   a_y,cog = a_y,ra + l_r * d(yaw rate)/dt, with the derivative taken as the central difference of the 20 Hz block-averaged yaw rate; l_r = 1.437 m.
%   Output fields: name, t, v, delta, r, ay (CoG), vr (= v.*r from the unfiltered signals), warm (index of the first scored sample, after 2 s).
%   The scoring mask (20-100 km/h, |v r| <= 0.4 g) is applied by the caller. Returns [] when a needed signal is missing.

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
if nargin < 2 || isempty(dataDir)
    dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
end
ip = inputParser; addParameter(ip, 'vcut', 20 / 3.6); parse(ip, varargin{:}); vcut = ip.Results.vcut;
lr = 1.437;                              % from parameter.m of the dataset
need = {'delta_stm_rad', 'v_x_cor_mps', 'w_z_cor_radps', 'a_y_ra_mps2'};
S = load(fullfile(dataDir, fileName), 'data');
x = S.data; clear S
seg = struct('name', {}, 't', {}, 'v', {}, 'delta', {}, 'r', {}, 'ay', {}, 'vr', {}, 'warm', {});
if ~all(isfield(x, need)), return; end
t = x.a_y_ra_mps2.Time(:);
blk = 50; fs = 20;
n = floor(numel(t) / blk) * blk;
sig = zeros(n / blk, 4);
for k = 1:4
    ts = x.(need{k});
    y = interp1(ts.Time(:), ts.Data(:), t(1:n), 'linear', 'extrap');
    sig(:, k) = mean(reshape(y, blk, []), 1)';
end
clear x t
d = sig(:, 1); v = sig(:, 2); r = sig(:, 3); a_ra = sig(:, 4);
valid = v >= vcut;
dd = diff([0; valid; 0]);
i0 = find(dd == 1); i1 = find(dd == -1) - 1;
for k = 1:numel(i0)
    if (i1(k) - i0(k) + 1) < 10 * fs, continue; end
    j = i0(k):i1(k);
    sr = r(j);
    yawacc = gradient(sr, 1 / fs);
    seg(end+1) = struct('name', fileName, 't', (0:numel(j)-1)' / fs, 'v', v(j), 'delta', d(j), 'r', sr, 'ay', a_ra(j) + lr * yawacc, ...
        'vr', v(j) .* sr, 'warm', 2 * fs + 1); %#ok<AGROW>
end
end

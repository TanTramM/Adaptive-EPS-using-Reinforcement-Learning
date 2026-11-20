function seg = load_kit_tr(fileName, dataDir)
%LOAD_KIT_TR Read one KIT dynamic file for the road-feedback-torque check (KeHoach_KiemChung.md 1.10). Same preprocessing as load_kit
%   (interpolate onto the a_y_ra time axis, block average 50 -> 20 Hz, 3 Hz zero-phase Butterworth, segments v >= 4 m/s and >= 5 s),
%   plus the tie rod forces and the measured side-slip signals. load_kit.m is NOT modified.
%   Output fields: name, t, v, delta, r, ay (CoG), vr, warm, Fl, Fr, vy (v_y_cor_mps), bcog (beta_cog_mps), yawacc, ok20 (v >= 20 km/h).
scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
if nargin < 2 || isempty(dataDir)
    dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
end
lr = 1.437;
need = {'delta_stm_rad', 'v_x_cor_mps', 'w_z_cor_radps', 'a_y_ra_mps2', 'F_trl_N', 'F_trr_N', 'v_y_cor_mps'};   % beta_cog_mps is optional (absent in a_1, a_2)
S = load(fullfile(dataDir, fileName), 'data'); x = S.data; clear S
hasB = isfield(x, 'beta_cog_mps');
seg = struct('name', {}, 't', {}, 'v', {}, 'delta', {}, 'r', {}, 'ay', {}, 'vr', {}, 'warm', {}, 'Fl', {}, 'Fr', {}, 'vy', {}, 'bcog', {}, 'yawacc', {}, 'ok20', {});
if ~all(isfield(x, need)), return; end
t = x.a_y_ra_mps2.Time(:);
blk = 50; fs = 20; fc = 3;
n = floor(numel(t) / blk) * blk;
sig = zeros(n / blk, numel(need) + 1);
if hasB, need{end+1} = 'beta_cog_mps'; end
for k = 1:numel(need)
    ts = x.(need{k});
    y = interp1(ts.Time(:), ts.Data(:), t(1:n), 'linear', 'extrap');
    sig(:, k) = mean(reshape(y, blk, []), 1)';
end
clear x t
[bf, af] = butter(4, fc / (fs / 2));
valid = sig(:, 2) >= 4;
dd = diff([0; valid; 0]);
i0 = find(dd == 1); i1 = find(dd == -1) - 1;
for k = 1:numel(i0)
    if (i1(k) - i0(k) + 1) < 5 * fs, continue; end
    j = i0(k):i1(k);
    f = @(c) filtfilt(bf, af, sig(j, c));
    sd = f(1); sv = f(2); sr = f(3); sa = f(4); Fl = f(5); Fr = f(6); vy = f(7); if hasB, bc = f(8); else, bc = NaN(size(vy)); end
    yawacc = gradient(sr, 1 / fs);
    seg(end+1) = struct('name', fileName, 't', (0:numel(j)-1)' / fs, 'v', sv, 'delta', sd, 'r', sr, 'ay', sa + lr * yawacc, 'vr', sv .* sr, ...
        'warm', fs + 1, 'Fl', Fl, 'Fr', Fr, 'vy', vy, 'bcog', bc, 'yawacc', yawacc, 'ok20', sv >= 20 / 3.6); %#ok<AGROW>
end
end

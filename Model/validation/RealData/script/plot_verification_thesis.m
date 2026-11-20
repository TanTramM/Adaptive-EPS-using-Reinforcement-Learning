%PLOT_VERIFICATION_THESIS Figures with Vietnamese labels for the thesis section on verification against measured vehicles (Part 1).
%   Uses the results already computed (no new identification): KIT with the dataset parameters (variant A0, KIT_segments.mat cache) and the
%   Golf with the locked identified parameters (RealData_ident_golf.mat). Output in Result/Verification/RealData/:
%     Hinh_KiemChung_KIT.png    one KIT test run: steering angle, a_y and yaw rate, measured and model (A0)
%     Hinh_KiemChung_Golf.png   the Golf test segment with the largest turn: same three panels
%     Hinh_KiemChung_TanXa.png  measured against model a_y, KIT (A0, main group) and Golf (test files)
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); plot_verification_thesis

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman', 'defaultAxesFontSize', 11);

% ---- KIT, variant A0 (dataset parameters, nothing identified)
K = load(fullfile(outDir, 'KIT_segments.mat'), 'segs'); segs = K.segs;
run(fullfile(dataDir, 'parameter.m'));
pK = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', 9.81, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
isMain = ismember({segs.group}, {'asphalt', 'cobble'});
simK = cell(numel(segs), 1);
for i = find(isMain)
    q = pK; q.mu = segs(i).mu; [g, a] = sim_cum23(segs(i).delta, segs(i).v, 0.05, q, 10); simK{i} = [g, a];
end
c4 = find(strcmp({segs.name}, 'dynamic_driving_asphalt_a_4.mat'));          % longest segment of this run, first 1 s (warm-up) not shown
[~, k4] = max(arrayfun(@(q) numel(q.v), segs(c4))); i4 = c4(k4); s = segs(i4); z = simK{i4};
w = (s.warm:numel(s.v))'; tt = s.t(w) - s.t(w(1));
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 15]);
subplot(3, 1, 1); plot(tt, s.delta(w) * 180/pi, 'k', 'LineWidth', 1); ylabel('Góc lái hiệu dụng (độ)'); grid on;
subplot(3, 1, 2); plot(tt, s.ay(w), 'k', tt, z(w, 2), 'r--', 'LineWidth', 1); ylabel('a_y (m/s^2)'); legend('Đo', 'Mô hình', 'Location', 'best'); grid on;
subplot(3, 1, 3); plot(tt, s.r(w) * 180/pi, 'k', tt, z(w, 1) * 180/pi, 'r--', 'LineWidth', 1); ylabel('Vận tốc góc yaw (độ/s)'); xlabel('Thời gian (s)'); grid on;
exportgraphics(f, fullfile(outDir, 'Hinh_KiemChung_KIT.png'), 'Resolution', 200); close(f);

% ---- Golf, locked identified parameters, test files
I = load(fullfile(outDir, 'RealData_ident_golf.mat')); pG = I.p; d0 = I.delta0;
gseg = [load_jkk('Dr002_2022-03-08_62A_M7A.mat'), load_jkk('Dr003_2022-05-09_62A_M7A.mat')];
simG = cell(numel(gseg), 1);
for i = 1:numel(gseg), [g, a] = sim_cum23(gseg(i).delta - d0, gseg(i).v, 0.05, pG); simG{i} = [g, a]; end
[~, is] = max(arrayfun(@(q) max(abs(q.vr)), gseg)); s = gseg(is); z = simG{is}; [~, ip] = max(abs(s.vr));
w = max(1, ip - 400):min(numel(s.v), ip + 400); tt = s.t(w) - s.t(w(1));
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 15]);
subplot(3, 1, 1); plot(tt, (s.delta(w) - d0) * 180/pi, 'k', 'LineWidth', 1); ylabel('Góc bánh trước (độ)'); grid on;
subplot(3, 1, 2); plot(tt, s.ay(w), 'k', tt, z(w, 2), 'r--', 'LineWidth', 1); ylabel('a_y (m/s^2)'); legend('Đo', 'Mô hình', 'Location', 'best'); grid on;
subplot(3, 1, 3); plot(tt, s.r(w) * 180/pi, 'k', tt, z(w, 1) * 180/pi, 'r--', 'LineWidth', 1); ylabel('Vận tốc góc yaw (độ/s)'); xlabel('Thời gian (s)'); grid on;
exportgraphics(f, fullfile(outDir, 'Hinh_KiemChung_Golf.png'), 'Resolution', 200); close(f);

% ---- scatter of a_y, both vehicles
amK = []; asK = [];
for i = find(isMain), j = (segs(i).warm:numel(segs(i).v))'; j = j(1:4:end); amK = [amK; segs(i).ay(j)]; asK = [asK; simK{i}(j, 2)]; end %#ok<AGROW>
amG = []; asG = [];
for i = 1:numel(gseg), j = (gseg(i).warm:numel(gseg(i).v))'; j = j(gseg(i).ok(j)); j = j(1:4:end); amG = [amG; gseg(i).ay(j)]; asG = [asG; simG{i}(j, 2)]; end %#ok<AGROW>
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 8]);
subplot(1, 2, 1); plot(amK, asK, '.', 'MarkerSize', 3); hold on; plot([-12 12], [-12 12], 'k'); axis equal; grid on; xlim([-12.5 12.5]); ylim([-12.5 12.5]);
xlabel('a_y đo (m/s^2)'); ylabel('a_y mô hình (m/s^2)'); title('(a) IONIQ 5');
subplot(1, 2, 2); plot(amG, asG, '.', 'MarkerSize', 3); hold on; plot([-5 5], [-5 5], 'k'); axis equal; grid on; xlim([-5 5]); ylim([-5 5]);
xlabel('a_y đo (m/s^2)'); ylabel('a_y mô hình (m/s^2)'); title('(b) Golf VII');
exportgraphics(f, fullfile(outDir, 'Hinh_KiemChung_TanXa.png'), 'Resolution', 200); close(f);
fprintf('figures written to %s\n', outDir);

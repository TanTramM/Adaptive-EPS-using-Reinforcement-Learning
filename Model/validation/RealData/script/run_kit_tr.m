%RUN_KIT_TR Part 1c (KeHoach_KiemChung.md 1.10): check the road feedback torque (thesis Eq. (2.10)-(2.11)) against the tie rod forces of the KIT dataset.
%   Measured wheel-side torque  M_w = 0.175*(F_trl - F_trr)   (i_Ftr_to_Mw of parameter.m)
%   Front-axle force from motion F_yf = (m*l_r*a_y,cog + I_z*yawacc)/L   (no tire model)
%   Models on M_w:   TH  thesis      e = e_c + max(0, t_0*(1 - C_af*|tan a_f|/(3*mu*F_zf)))      2 free numbers (e_c, t_0), mu from parameter.m
%                    K   constant    e = e                                                      1 free number (the variant the thesis dropped)
%                    L   linear      e = a - b*|tan a_f|, no clipping, no mu                    2 free numbers
%   Inputs:  T0 = alpha_f and F_yf from the measurements (alpha_f via v_y of the Correvit moved to the CoG with lever 0.958 + 1.437 m of parameter.m)
%            T1 = alpha_f and F_yf from the A0 simulation (inputs: road-wheel angle and speed only)
%   Fit set: asphalt_a_1,3,5,7,9 (T0 inputs). Test set: asphalt_a_2,4,6,8 and cobble_1 (same split as TheoDoi 9.4). Only v >= 20 km/h, first 1 s of a segment dropped.
%   Run:  run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); run_kit_tr

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
run(fullfile(dataDir, 'parameter.m'));
P = params.vehicle; Caf = params.tire.C_f; iF = params.steering.i_Ftr_to_Mw;
L = P.l; Fzf = P.m * 9.81 * P.l_r / L; leverCor = abs(params.tf.trvec_cor_ra(1)) + params.tf.trvec_ra_cog(1);
pK = struct('m', P.m, 'lf', P.l_f, 'lr', P.l_r, 'Iz', P.I, 'g', 9.81, 'Caf', Caf, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
trainF = strcat('dynamic_driving_asphalt_a_', {'1', '3', '5', '7', '9'}, '.mat');
testF = [strcat('dynamic_driving_asphalt_a_', {'2', '4', '6', '8'}, '.mat'), {'dynamic_driving_cobble_1.mat'}];
allF = [trainF, testF]; isTrain = [true(1, numel(trainF)), false(1, numel(testF))];

% ---- collect samples (v >= 20 km/h, after warm-up); each row one 20 Hz sample
S = struct('seg', [], 'file', [], 'train', [], 'cob', [], 'mu', [], 'Mw', [], 'Fyf0', [], 'af0', [], 'Fyf1', [], 'af1', []);
rows = cell(0, 1); sid = 0;
for i = 1:numel(allF)
    s = load_kit_tr(allF{i});
    cob = ~isempty(strfind(allF{i}, 'cobble')); mu = params.mu.asphalt_a * ~cob + params.mu.cobblestone * cob;
    for q = 1:numel(s)
        q0 = pK; q0.mu = mu;
        [g1, ay1, b1] = sim_cum23(s(q).delta, s(q).v, 0.05, q0, 10);
        yawacc1 = gradient(g1, 0.05);
        w = (s(q).warm:numel(s(q).v))'; w = w(s(q).ok20(w));
        if isempty(w), continue; end
        sid = sid + 1;
        Fyf0 = (P.m * P.l_r * s(q).ay(w) + P.I * s(q).yawacc(w)) / L;
        beta0 = atan((s(q).vy(w) + leverCor * s(q).r(w)) ./ s(q).v(w));
        af0 = s(q).delta(w) - beta0 - P.l_f * s(q).r(w) ./ s(q).v(w);
        Fyf1 = (P.m * P.l_r * ay1(w) + P.I * yawacc1(w)) / L;
        af1 = s(q).delta(w) - b1(w) - P.l_f * g1(w) ./ s(q).v(w);
        Mw = iF * (s(q).Fl(w) - s(q).Fr(w));
        n = numel(w);
        rows{end+1, 1} = [repmat([sid, i, isTrain(i), cob, mu], n, 1), Mw, Fyf0, af0, Fyf1, af1]; %#ok<AGROW>
    end
end
D = vertcat(rows{:});   % cols: seg, file, train, cob, mu, Mw, Fyf0, af0, Fyf1, af1
fprintf('samples: fit %d (%.0f s), test %d (%.0f s: asphalt %.0f s, cobble %.0f s)\n', nnz(D(:,3)==1), nnz(D(:,3)==1)/20, nnz(D(:,3)==0), nnz(D(:,3)==0)/20, nnz(D(:,3)==0 & D(:,4)==0)/20, nnz(D(:,3)==0 & D(:,4)==1)/20);

% ---- model pieces (tp function of alpha, mu)
g = @(af, mu) max(0, 1 - Caf * abs(tan(af)) ./ (3 * mu * Fzf));      % t_p / t_0
tr = D(:,3) == 1; te = ~tr;
Fy = D(:,7); af = D(:,8); mu = D(:,5); Mw = D(:,6);
% fit on the fit set with T0 inputs; non-negative least squares (lengths cannot be negative)
A_th = [Fy(tr), Fy(tr) .* g(af(tr), mu(tr))];    th = lsqnonneg(A_th, Mw(tr));          % [e_c; t_0]
A_k = Fy(tr);                                    kk = lsqnonneg(A_k, Mw(tr));           % e
A_l = [Fy(tr), -Fy(tr) .* abs(tan(af(tr)))];     ll = lsqnonneg(A_l, Mw(tr));           % [a; b]
fprintf('fit: TH e_c %.4f m  t_0 %.4f m (sum %.4f) | K e %.4f m | L a %.4f m  b %.4f m\n', th(1), th(2), sum(th), kk, ll(1), ll(2));
fprintf('thesis values: e_c 0.023  t_0 0.025 (sum 0.048)\n');
model = @(name, Fyv, afv, muv) ...
    (strcmp(name, 'TH') * (Fyv .* (th(1) + th(2) * g(afv, muv))) + strcmp(name, 'K') * (kk * Fyv) + strcmp(name, 'L') * (Fyv .* (ll(1) - ll(2) * abs(tan(afv)))));
% reference: thesis numbers (e_c 0.023, t_0 0.025) with no fit
thesisNum = @(Fyv, afv, muv) Fyv .* (0.023 + 0.025 * g(afv, muv));

% ---- metrics on the test set
names = {'TH', 'K', 'L'}; inp = {'T0', 'T1'};
M = table(); r = 0;
segT = D(te, 1); cobT = D(te, 4);
sets = {'all', 'asphalt', 'cobble'};
for a = 1:numel(inp)
    if a == 1, Fyv = D(:,7); afv = D(:,8); else, Fyv = D(:,9); afv = D(:,10); end
    for m = 0:numel(names)
        if m == 0, pred = thesisNum(Fyv, afv, mu); nm = 'TH_thesis_numbers'; else, pred = model(names{m}, Fyv, afv, mu); nm = names{m}; end
        for z = 1:3
            sel = te; if z == 2, sel = te & D(:,4) == 0; elseif z == 3, sel = te & D(:,4) == 1; end
            e = pred(sel) - Mw(sel);
            r = r + 1;
            M.input{r, 1} = inp{a}; M.model{r, 1} = nm; M.set{r, 1} = sets{z}; M.seconds(r, 1) = nnz(sel) / 20;
            M.rms_Mw(r, 1) = rms(Mw(sel)); M.rms_err(r, 1) = rms(e); M.nrmse_pct(r, 1) = 100 * rms(e) / rms(Mw(sel)); M.bias(r, 1) = mean(e);
            M.corr(r, 1) = corr(pred(sel), Mw(sel));
            % bootstrap over segments (200 draws)
            sg = unique(D(sel, 1)); nb = zeros(200, 1); rs = RandStream('mt19937ar', 'Seed', 1);
            for b = 1:200
                pick = sg(randi(rs, numel(sg), numel(sg), 1)); num = 0; den = 0; cnt = 0;
                for u = 1:numel(pick), ii = D(:,1) == pick(u) & sel; num = num + sum((pred(ii) - Mw(ii)).^2); den = den + sum(Mw(ii).^2); cnt = cnt + nnz(ii); end
                nb(b) = 100 * sqrt(num / cnt) / sqrt(den / cnt);
            end
            M.ci_lo(r, 1) = prctile(nb, 2.5); M.ci_hi(r, 1) = prctile(nb, 97.5);
        end
    end
end
writetable(M, fullfile(outDir, 'KIT_Tr_metrics_kit.csv'));
disp(M(:, {'input', 'model', 'set', 'seconds', 'rms_Mw', 'rms_err', 'nrmse_pct', 'ci_lo', 'ci_hi', 'bias', 'corr'}));

% ---- bands of normalised slip s = |tan a_f| / tan a_sl (measured alpha), arm = M_w/F_yf for |F_yf| >= 300 N
tsl = 3 * mu * Fzf / Caf; s = abs(tan(D(:,8))) ./ tsl;
edges = [0 0.25 0.5 1 Inf]; B = table(); r = 0;
for z = 2:3
    for b = 1:4
        sel = te & D(:,4) == (z == 3) & s >= edges(b) & s < edges(b+1);
        k = sel & abs(Fy) >= 300;
        r = r + 1; B.surface{r, 1} = sets{z}; B.band{r, 1} = sprintf('%g-%g', edges(b), edges(b+1)); B.seconds(r, 1) = nnz(sel) / 20; B.n_arm(r, 1) = nnz(k);
        if nnz(k) > 20
            B.arm_meas_median(r, 1) = median(Mw(k) ./ Fy(k));
            B.arm_TH_median(r, 1) = median(model('TH', Fy(k), D(k,8), mu(k)) ./ Fy(k));
            B.arm_K(r, 1) = kk; B.arm_L_median(r, 1) = median(model('L', Fy(k), D(k,8), mu(k)) ./ Fy(k));
            for m = 1:3, B.(['rms_err_' names{m}])(r, 1) = rms(model(names{m}, Fy(sel), D(sel,8), mu(sel)) - Mw(sel)); end
        else
            B.arm_meas_median(r, 1) = NaN; B.arm_TH_median(r, 1) = NaN; B.arm_K(r, 1) = kk; B.arm_L_median(r, 1) = NaN;
            for m = 1:3, B.(['rms_err_' names{m}])(r, 1) = NaN; end
        end
    end
end
writetable(B, fullfile(outDir, 'KIT_Tr_bands_kit.csv')); disp(B);
F = table({'e_c'; 't_0'; 'e_K'; 'a_L'; 'b_L'}, [th(1); th(2); kk; ll(1); ll(2)], 'VariableNames', {'name', 'value_m'});
writetable(F, fullfile(outDir, 'KIT_Tr_fit_kit.csv'));
save(fullfile(outDir, 'KIT_Tr_data_kit.mat'), 'D', 'th', 'kk', 'll', 'Fzf', 'Caf');

% ---- arm vs normalised slip, TEST files only (the fit files are not plotted against the line fitted on them), T0 inputs
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 8]);
ed = 0:0.1:1.4; ctr = (ed(1:end-1) + ed(2:end)) / 2; hold on;
sty = {'o', 'k'; 's', [0.85 0.33 0.1]};
for z = 1:2
    sel0 = te & D(:,4) == (z - 1) & abs(Fy) >= 300; med = nan(size(ctr)); cnt = zeros(size(ctr));
    for b = 1:numel(ctr), k = sel0 & s >= ed(b) & s < ed(b+1); cnt(b) = nnz(k); if cnt(b) >= 30, med(b) = median(Mw(k) ./ Fy(k)); end, end
    plot(ctr, med, sty{z,1}, 'Color', sty{z,2}, 'MarkerFaceColor', sty{z,2}, 'MarkerSize', 4);
end
xs = linspace(0, 1.4, 200); plot(xs, th(1) + th(2) * max(0, 1 - xs), 'b-', 'LineWidth', 1.3); plot([0 1.4], [kk kk], 'g--', 'LineWidth', 1.2);
plot(xs, 0.023 + 0.025 * max(0, 1 - xs), ':', 'Color', [0.4 0.4 0.4], 'LineWidth', 1.5);     % thesis numbers e_c = 0.023, t_0 = 0.025 m
grid on; xlabel('Độ trượt chuẩn hóa |tan\alpha_f| / tan\alpha_{sl}'); ylabel('Cánh tay đòn M_w / F_{yf} (m)'); ylim([0 0.3]);
legend('Đo, nhựa (\mu = 1.1)', 'Đo, đá lát (\mu = 0.7)', 'Mô hình luận văn, khớp e_c, t_0', 'Cánh tay đòn hằng (khớp)', 'Số của luận văn (e_c = 23, t_0 = 25 mm)', 'Location', 'northeast');
set(gca, 'FontName', 'Times New Roman', 'FontSize', 10);
exportgraphics(f, fullfile(outDir, 'Hinh_KiemChung_Tr_canhtay.png'), 'Resolution', 200); close(f);

% ---- time plot on the longest test segment (T0, T1, K)
st = unique(D(te, 1)); [~, ix] = max(arrayfun(@(u) nnz(D(:,1) == u), st)); k = D(:,1) == st(ix); tt = (0:nnz(k)-1)' / 20;
f = figure('Visible', 'off', 'Units', 'centimeters', 'Position', [2 2 16 8]);
plot(tt, Mw(k), 'k', tt, model('TH', D(k,7), D(k,8), mu(k)), 'r--', tt, model('TH', D(k,9), D(k,10), mu(k)), 'b-.', tt, model('K', D(k,7), D(k,8), mu(k)), 'g:', 'LineWidth', 1);
grid on; xlabel('Thời gian (s)'); ylabel('M_w (N·m)'); legend('Đo', 'Mô hình luận văn, đầu vào đo (T0)', 'Mô hình luận văn, đầu vào mô phỏng (T1)', 'Cánh tay đòn hằng (T0)', 'Location', 'best');
set(gca, 'FontName', 'Times New Roman', 'FontSize', 10);
exportgraphics(f, fullfile(outDir, 'Hinh_KiemChung_Tr_thoigian.png'), 'Resolution', 200); close(f);
fprintf('done\n');

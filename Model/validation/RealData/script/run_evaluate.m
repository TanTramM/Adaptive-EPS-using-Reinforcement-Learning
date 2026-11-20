%RUN_EVALUATE Step 5-7 of P1: evaluate the LOCKED identified model on the test files (protocol TheoDoi_KiemChung.md 4.4 and 4.5).
%   Needs Result/Verification/RealData/RealData_ident_golf.mat from run_identify. Does not change the model or the thresholds.
%   Output in Result/Verification/RealData/: RealData_metrics_golf.csv, RealData_iso_golf.csv, RealData_summary_golf.txt, three .png figures.

scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
I = load(fullfile(outDir, 'RealData_ident_golf.mat'));
p = I.p; delta0 = I.delta0;
testFiles = {'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};      % fixed by the protocol
dt = 0.05; edges = [0 1 2 3 Inf]; bandName = {'<0.1 g', '0.1-0.2 g', '0.2-0.3 g', '>0.3 g'}; nb = 4;
test = [];
for i = 1:numel(testFiles), test = [test, load_jkk(testFiles{i})]; end %#ok<AGROW>
pl = p; pl.linear = true;                                    % linear bicycle baseline with the same C_alpha

% ---- simulations and per-segment sums per band
nseg = numel(test);
A = zeros(nseg, nb, 9);         % [n, sse_ay(model, lin, kin), ssm_ay, sse_r(model, lin, kin), ssm_r]
sim = struct('g', {}, 'a', {}, 'al', {}, 'ak', {}, 'gk', {}, 'gl', {});
for i = 1:nseg
    s = test(i); d = s.delta - delta0;
    [g, a] = sim_cum23(d, s.v, dt, p);
    [gl, al] = sim_cum23(d, s.v, dt, pl);
    ak = s.v.^2 .* d / p.L; gk = s.v .* d / p.L;              % kinematic baseline
    sim(i) = struct('g', g, 'a', a, 'al', al, 'ak', ak, 'gk', gk, 'gl', gl);
    j = (s.warm:numel(s.v))'; j = j(s.ok(j));
    b = discretize(abs(s.vr(j)), edges);
    for k = 1:nb
        q = j(b == k);
        A(i, k, :) = [numel(q), sum((a(q)-s.ay(q)).^2), sum((al(q)-s.ay(q)).^2), sum((ak(q)-s.ay(q)).^2), sum(s.ay(q).^2), ...
                      sum((g(q)-s.r(q)).^2), sum((gl(q)-s.r(q)).^2), sum((gk(q)-s.r(q)).^2), sum(s.r(q).^2)];
    end
end
% A(:,:,5) is sum ay^2 -> reorder naming: columns 2:4 model/lin/kin sse of ay, 5 ssm ay, 6:8 sse r, 9 ssm r
tot = squeeze(sum(A, 1));                                                   % nb x 9
nr = @(num, den) sqrt(num ./ den);
sec = tot(:, 1) * dt;
M = table(bandName(:), sec, nr(tot(:,2), tot(:,5)) * 100, nr(tot(:,3), tot(:,5)) * 100, nr(tot(:,4), tot(:,5)) * 100, ...
          nr(tot(:,6), tot(:,9)) * 100, nr(tot(:,7), tot(:,9)) * 100, nr(tot(:,8), tot(:,9)) * 100, ...
          'VariableNames', {'band', 'seconds', 'NRMSE_ay_model_pct', 'NRMSE_ay_linear_pct', 'NRMSE_ay_kinematic_pct', 'NRMSE_yaw_model_pct', 'NRMSE_yaw_linear_pct', 'NRMSE_yaw_kinematic_pct'});

% ---- bootstrap over segments (1000 resamples, fixed seed) for the 0.1-0.2 g band and the all-band NRMSE
rng(2026); B = 1000; ci = zeros(2, 3);
bs = zeros(B, 3);
for r = 1:B
    idx = randi(nseg, nseg, 1);
    T2 = squeeze(sum(A(idx, 2, :), 1));                                     % band 2 sums
    bs(r, :) = [sqrt(T2(2)/T2(5)), sqrt(T2(4)/T2(5)), sqrt(T2(2)/T2(5)) / sqrt(T2(4)/T2(5))] ;
end
ci(1, :) = prctile(bs, 2.5) ; ci(2, :) = prctile(bs, 97.5);

% ---- ISO 19364 style check on quasi-steady points
[dg, vg, AY] = steady_map(p);
F = griddedInterpolant({dg, vg}, AY, 'linear', 'none');
dfine = linspace(dg(1), dg(end), 801)';
pts = [];
for i = 1:nseg
    s = test(i); n = numel(s.v);
    sd = movstd(s.delta * 180/pi, 20); sv = movstd(s.v, 20);
    cand = (s.warm + 10:20:n - 10)';
    cand = cand(s.ok(cand) & sd(cand) < 0.1 & sv(cand) < 0.3 & abs(s.delta(cand) - delta0) < dg(end) & s.v(cand) < vg(end));
    for c = cand'
        X = s.ay(c); Y = s.delta(c) - delta0; vv = s.v(c);
        ac = F(dfine, vv * ones(size(dfine)));
        exX = 0.1 + 0.06 * abs(X); exY = (5 / p.nst) * pi/180 + 0.03 * abs(Y);
        dmin = min(sqrt(((X - ac) / exX).^2 + ((Y - dfine) / exY).^2), [], 'omitnan');
        pts(end+1, :) = [X, Y, vv, dmin, abs(s.vr(c))]; %#ok<AGROW>
    end
end
pass = pts(:, 4) <= 1; band = discretize(pts(:, 5), edges);
isoRows = cell(nb + 1, 1);
for k = 1:nb
    m = band == k; isoRows{k} = {bandName{k}, nnz(m), 100 * mean(pass(m))};
end
low = abs(pts(:, 1)) <= 0.3 * 9.81;
isoRows{nb+1} = {'all |ay|<=0.3 g', nnz(low), 100 * mean(pass(low))};
ISO = cell2table(vertcat(isoRows{:}), 'VariableNames', {'band', 'points', 'pass_pct'});

writetable(M, fullfile(outDir, 'RealData_metrics_golf.csv'));
writetable(ISO, fullfile(outDir, 'RealData_iso_golf.csv'));

% ---- thresholds of the protocol (4.5)
T1 = M.NRMSE_ay_model_pct(2) <= 15;
T2 = M.NRMSE_ay_model_pct(2) <= 0.5 * M.NRMSE_ay_kinematic_pct(2);
T3 = I.Kus >= 1 && I.Kus <= 4;
T4 = ISO.pass_pct(nb+1) >= 90;
fid = fopen(fullfile(outDir, 'RealData_summary_golf.txt'), 'w');
pr = @(varargin) [fprintf(varargin{:}), fprintf(fid, varargin{:})];
pr('P1 evaluation on the test files (locked parameters)\n');
pr('Identified: C_alpha_f %.0f, C_alpha_r %.0f N/rad per axle, delta0 %.4f deg, K_us %.2f deg/g\n', p.Caf, p.Car, delta0*180/pi, I.Kus);
pr('\n'); pr('%s\n', evalc('disp(M)'));
pr('Band 0.1-0.2 g, bootstrap 95%% CI over segments: NRMSE ay model %.1f-%.1f %%, kinematic %.1f-%.1f %%, ratio %.2f-%.2f\n', 100*ci(1,1), 100*ci(2,1), 100*ci(1,2), 100*ci(2,2), ci(1,3), ci(2,3));
pr('\nISO-style quasi-steady check:\n%s\n', evalc('disp(ISO)'));
pr('Thresholds: T1 (NRMSE ay 0.1-0.2 g <= 15%%): %s | T2 (<= 0.5 x kinematic): %s | T3 (K_us in 1-4 deg/g): %s | T4 (ISO-style >= 90%%, |ay|<=0.3 g): %s\n', pf(T1), pf(T2), pf(T3), pf(T4));
fclose(fid);

% ---- figures
[~, is] = max(arrayfun(@(q) max(abs(q.vr)), test)); s = test(is); [~, ip] = max(abs(s.vr));
w = max(1, ip - 400):min(numel(s.v), ip + 400); tt = s.t(w) - s.t(w(1));
f = figure('Visible', 'off', 'Position', [100 100 1100 800]);
subplot(3, 1, 1); plot(tt, s.delta(w) * 180/pi, 'k'); ylabel('road-wheel angle [deg]'); grid on; title(sprintf('Test segment %s', strrep(s.name, '_', '\_')));
subplot(3, 1, 2); plot(tt, s.ay(w), 'k', tt, sim(is).a(w), 'r', tt, sim(is).ak(w), 'b:'); ylabel('a_y [m/s^2]'); legend('measured', 'model', 'kinematic'); grid on;
subplot(3, 1, 3); plot(tt, s.r(w), 'k', tt, sim(is).g(w), 'r', tt, sim(is).gk(w), 'b:'); ylabel('yaw rate [rad/s]'); xlabel('t [s]'); grid on;
exportgraphics(f, fullfile(outDir, 'RealData_ay_time_golf.png'), 'Resolution', 110); close(f);

am = []; as_ = []; vrr = [];
for i = 1:nseg
    s = test(i); j = (s.warm:numel(s.v))'; j = j(s.ok(j)); j = j(1:4:end);
    am = [am; s.ay(j)]; as_ = [as_; sim(i).a(j)]; vrr = [vrr; abs(s.vr(j))]; %#ok<AGROW>
end
f = figure('Visible', 'off', 'Position', [100 100 700 650]);
scatter(am, as_, 4, min(vrr, 3), 'filled'); hold on; plot([-4 4], [-4 4], 'k'); grid on; axis equal; xlim([-4.5 4.5]); ylim([-4.5 4.5]);
xlabel('measured a_y [m/s^2]'); ylabel('model a_y [m/s^2]'); colorbar; title('Test files, colour = |v r| (capped at 3)');
exportgraphics(f, fullfile(outDir, 'RealData_scatter_golf.png'), 'Resolution', 110); close(f);

f = figure('Visible', 'off', 'Position', [100 100 800 650]);
plot(pts(pass, 1), pts(pass, 2) * 180/pi, 'g.', pts(~pass, 1), pts(~pass, 2) * 180/pi, 'r.'); hold on;
for vv = [15 25]
    plot(F(dfine, vv * ones(size(dfine))), dfine * 180/pi, 'k');
end
grid on; xlabel('measured a_y [m/s^2]'); ylabel('road-wheel angle - offset [deg]');
title('Quasi-steady test points; black = model steady state at 15 and 25 m/s');
exportgraphics(f, fullfile(outDir, 'RealData_iso_cross_golf.png'), 'Resolution', 110); close(f);
fprintf('figures and tables in %s\n', outDir);

function s = pf(t), if t, s = 'PASS'; else, s = 'FAIL'; end, end

function [dg, vg, AY] = steady_map(p)
% steady-state a_y of the model on a grid of road-wheel angle and speed (fsolve, continuation from delta = 0)
dg = (-0.12:0.004:0.12)'; vg = (8:2:40)'; AY = zeros(numel(dg), numel(vg));
opt = optimoptions('fsolve', 'Display', 'off', 'FunctionTolerance', 1e-12, 'StepTolerance', 1e-12);
Fzf = p.m * p.g * p.lr / p.L; Fzr = p.m * p.g * p.lf / p.L;
mf = @(a, Ca, Fz) p.mu*Fz * sin(p.C * atan((Ca/(p.C*p.mu*Fz))*a - p.E*((Ca/(p.C*p.mu*Fz))*a - atan((Ca/(p.C*p.mu*Fz))*a))));
i0 = find(abs(dg) < 1e-12);
for jv = 1:numel(vg)
    v = vg(jv);
    for dirn = [1 -1]
        x = [0; 0];
        order = i0:dirn:(dirn > 0) * numel(dg) + (dirn < 0) * 1;
        for i = order
            d = dg(i);
            fun = @(x) [ (mf(d - x(1) - p.lf*x(2)/v, p.Caf, Fzf) + mf(-x(1) + p.lr*x(2)/v, p.Car, Fzr)) / (p.m * v) - x(2);
                         (p.lf * mf(d - x(1) - p.lf*x(2)/v, p.Caf, Fzf) - p.lr * mf(-x(1) + p.lr*x(2)/v, p.Car, Fzr)) / (p.Iz) ];
            x = fsolve(fun, x, opt);
            AY(i, jv) = v * x(2);
        end
    end
end
end

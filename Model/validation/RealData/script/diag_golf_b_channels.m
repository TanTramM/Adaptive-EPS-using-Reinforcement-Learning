% Read-only diagnostic: consistency of the measured channels (a_y, v*r, delta) inside the way-B mask.
function diag_golf_b_channels(repoDir)
%   Run:  diag_golf_b_channels(repoDir) with setup_paths and this folder on the path (about 15 min, two single-channel fits). Output printed; copy in GolfB_channels.txt.
files = {'Dr001_2022-03-08_62A_M7A.mat', 'Dr002_2022-03-08_M6A.mat', 'Dr003_2022-05-09_M6A.mat', 'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
L = 2.63; g = 9.81; V = [20 100] / 3.6;
fprintf('file | slope ay/vr (0.1-0.4 g) | corr | best lag ay vs vr [ms, + = ay late] | straight: median delta0 [deg], mean ay-vr | Kus from vr, Kus from ay [deg/g] | zeros left in r\n');
for f = 1:numel(files)
    s = load_jkk(files{f}, [], 'vcut', V(1), 'fc', 0);
    X = []; lags = -10:10; C = zeros(size(lags)); N = C;
    for i = 1:numel(s)
        q = s(i); m = q.ok & q.v >= V(1) & q.v <= V(2) & abs(q.vr) <= 0.4 * g; m(1:q.warm-1) = false;
        X = [X; q.v(m), q.delta(m), q.r(m), q.ay(m), q.vr(m)]; %#ok<AGROW>
        n = numel(q.v);
        for k = 1:numel(lags)
            a = (1:n)' + lags(k); in = m & a >= 1 & a <= n & abs(q.vr) >= 0.1 * g;
            C(k) = C(k) + sum((q.ay(a(in)) - q.vr(in)).^2); N(k) = N(k) + nnz(in);
        end
    end
    v = X(:,1); d = X(:,2); r = X(:,3); ay = X(:,4); vr = X(:,5);
    t = abs(vr) >= 0.1 * g; st = abs(vr) < 0.3;
    slope = sum(ay(t) .* vr(t)) / sum(vr(t).^2); cc = corrcoef(ay(t), vr(t));
    e = C ./ N; [~, kb] = min(e);
    if kb > 1 && kb < numel(lags), c = polyfit(lags(kb-1:kb+1), e(kb-1:kb+1), 2); lag = -c(2) / (2 * c(1)) * 50; else, lag = lags(kb) * 50; end
    d0 = median(d(st) - L * r(st) ./ v(st));
    % steady-state steering law delta - d0 = L*r/v + K*a  fitted by least squares with a = v*r and with a = measured a_y
    y = d(t) - d0 - L * r(t) ./ v(t);
    K1 = sum(y .* vr(t)) / sum(vr(t).^2); K2 = sum(y .* ay(t)) / sum(ay(t).^2);
    fprintf('%-30s | %.3f | %.3f | %6.0f | %+.4f, %+.3f | %.2f, %.2f | %d\n', files{f}, slope, cc(1,2), lag, d0 * 180 / pi, mean(ay(st) - vr(st)), ...
        K1 * g * 180 / pi, K2 * g * 180 / pi, nnz(r == 0));
end
% fit on one channel only (training set of S0)
tr = [load_jkk(files{1}, [], 'vcut', V(1), 'fc', 0), load_jkk(files{2}, [], 'vcut', V(1), 'fc', 0), load_jkk(files{3}, [], 'vcut', V(1), 'fc', 0)];
for i = 1:numel(tr), tr(i).ok = tr(i).ok & tr(i).v >= V(1) & tr(i).v <= V(2) & abs(tr(i).vr) <= 0.4 * g; end
for ch = [1 2]
    p0 = golf_params();
    x = lsqnonlin(@(x) res(x, tr, p0, ch), [1.2 1.2 0], [0.3 0.3 -1], [4 4 1], optimoptions('lsqnonlin', 'Display', 'off', 'FunctionTolerance', 1e-8, 'MaxIterations', 40));
    Caf = x(1) * 1e5; Car = x(2) * 1e5; K = (p0.m / p0.L) * (p0.lr / Caf - p0.lf / Car) * g * 180 / pi;
    nm = {'a_y only', 'yaw only'};
    fprintf('S0 fit on %s: Caf %.0f Car %.0f delta0 %.4f deg K_us %.2f deg/g\n', nm{ch}, Caf, Car, x(3), K);
end
end

function e = res(x, tr, p0, ch)
q = p0; q.Caf = x(1) * 1e5; q.Car = x(2) * 1e5; e = [];
for i = 1:numel(tr)
    s = tr(i); [gam, a] = sim_cum23(s.delta - x(3) * pi / 180, s.v, 0.05, q, 4);
    j = (s.warm:numel(s.v))'; j = j(s.ok(j));
    if ch == 1, e = [e; a(j) - s.ay(j)]; else, e = [e; gam(j) - s.r(j)]; end %#ok<AGROW>
end
end

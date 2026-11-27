function [p, delta0, info] = identify_cum23(train, p0, nsub)
%IDENTIFY_CUM23 Identify C_alpha_f, C_alpha_r (N/rad per axle) and the road-wheel angle offset delta0 of the Golf on the training segments.
%
%   [p, delta0, info] = identify_cum23(train, p0)
%   [p, delta0, info] = identify_cum23(train, p0, nsub)      nsub = RK4 sub-steps per sample (default 1)
%
%   Objective (protocol, TheoDoi_KiemChung.md 4.3): sum of squared residuals of a_y and yaw rate, each divided by the RMS of the measured
%   signal on the training set; the first 2 s of every segment and lost yaw samples are not scored; RK4 step 0.05 s (one step per sample).
%   Bounds: C_alpha 30 000 to 400 000 N/rad, delta0 +-1 deg; start 120 000, 120 000, 0. Uses lsqnonlin (Optimization Toolbox).

dt = 0.05;
if nargin < 3 || isempty(nsub), nsub = 1; end
[ay_rms, r_rms] = measured_rms(train);
x0 = [p0.Caf, p0.Car, 0] ./ [1e5, 1e5, 1];                  % scaled: C_alpha in 1e5 N/rad, delta0 in deg
lb = [0.3, 0.3, -1]; ub = [4, 4, 1];
opts = optimoptions('lsqnonlin', 'Display', 'iter', 'FunctionTolerance', 1e-8, 'StepTolerance', 1e-8, 'MaxIterations', 40);
[xs, resn, ~, flag, out] = lsqnonlin(@(x) resid(x), x0, lb, ub, opts);
p = p0; p.Caf = xs(1) * 1e5; p.Car = xs(2) * 1e5;
delta0 = xs(3) * pi / 180;
info = struct('exitflag', flag, 'resnorm', resn, 'iterations', out.iterations, 'ay_rms', ay_rms, 'r_rms', r_rms, 'nsamples', count(train));

    function res = resid(x)
        q = p0; q.Caf = x(1) * 1e5; q.Car = x(2) * 1e5; d0 = x(3) * pi / 180;
        res = zeros(2 * count(train), 1); k = 0;
        for i = 1:numel(train)
            s = train(i);
            [g, a] = sim_cum23(s.delta - d0, s.v, dt, q, nsub);
            j = (s.warm:numel(s.v))'; j = j(s.ok(j));
            n = numel(j);
            res(k+1:k+n) = (a(j) - s.ay(j)) / ay_rms;
            res(k+n+1:k+2*n) = (g(j) - s.r(j)) / r_rms;
            k = k + 2 * n;
        end
        res = res(1:k);
    end
end

function [ay_rms, r_rms] = measured_rms(segs)
    sa = 0; sr = 0; n = 0;
    for i = 1:numel(segs)
        s = segs(i); j = (s.warm:numel(s.v))'; j = j(s.ok(j));
        sa = sa + sum(s.ay(j).^2); sr = sr + sum(s.r(j).^2); n = n + numel(j);
    end
    ay_rms = sqrt(sa / n); r_rms = sqrt(sr / n);
end

function n = count(segs)
    n = 0;
    for i = 1:numel(segs)
        s = segs(i); j = (s.warm:numel(s.v))'; n = n + nnz(s.ok(j));
    end
end

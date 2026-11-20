function [gamma, ay, beta] = sim_cum23(delta, v, dt, p, nsub, x0)
%SIM_CUM23 Cluster 2 (Magic Formula tires) + Cluster 3 (2-DOF bicycle) of the thesis plant in plain MATLAB, for fast identification.
%
%   [gamma, ay, beta] = sim_cum23(delta, v, dt, p)
%   [gamma, ay, beta] = sim_cum23(delta, v, dt, p, nsub, x0)
%
%   delta  road-wheel angle [rad] (column, sampled every dt), v speed [m/s] (column, > 0)
%   dt     sample time of the inputs [s]
%   p      struct with fields m, lf, lr, Iz, g, Caf, Car (N/rad per axle), C, E, mu
%          optional p.linear = true      linear bicycle model (baseline only, never used by the thesis plant)
%          optional p.sigma  > 0         tire relaxation length [m]: each lateral force follows its steady value through a first-order lag
%                                        dF/dt = (v/sigma) * (F_ss - F)   (a variant of the thesis plant, NOT part of it; see KeHoach_KiemChung.md)
%   nsub   RK4 sub-steps per sample (default 1); the inputs are linearly interpolated between samples
%   x0     initial state [beta; gamma] (default zeros); with p.sigma the lagged forces start at their steady values
%
%   Equations (identical to Tires.mdl and Bike2DOF.mdl without lag, checked by test_sim_cum23.m):
%     alpha_f = delta - beta - lf*gamma/v          alpha_r = -beta + lr*gamma/v
%     F_y = D*sin(C*atan(B*a - E*(B*a - atan(B*a))))   with D = mu*F_z, B = C_alpha/(C*D)
%     beta_dot = -gamma + (F_yf + F_yr)/(m*v)      gamma_dot = (lf*F_yf - lr*F_yr)/Iz      a_y = (F_yf + F_yr)/m
%   Sign convention: positive delta (left) gives positive a_y and positive yaw rate.
%   The thesis plant derives delta from theta2/n_st; here the measured road-wheel angle is the input.

if nargin < 5 || isempty(nsub), nsub = 1; end
if nargin < 6 || isempty(x0), x0 = [0; 0]; end
delta = delta(:); v = v(:); N = numel(delta);
assert(numel(v) == N, 'delta and v must have the same length');
assert(all(v > 0), 'sim_cum23: v must be positive');
Fzf = p.m * p.g * p.lr / (p.lf + p.lr);
Fzr = p.m * p.g * p.lf / (p.lf + p.lr);
lag = isfield(p, 'sigma') && ~isempty(p.sigma) && p.sigma > 0;
h = dt / nsub;
x = zeros(2 + 2 * lag, 1); x(1:2) = x0(:);
if lag                                              % lagged forces start at the steady values of the first sample
    x(3) = mf(delta(1) - x(1) - p.lf * x(2) / v(1), p.Caf, Fzf);
    x(4) = mf(-x(1) + p.lr * x(2) / v(1), p.Car, Fzr);
end
beta = zeros(N, 1); gamma = zeros(N, 1); ay = zeros(N, 1);
for k = 1:N
    beta(k) = x(1); gamma(k) = x(2);
    [~, ay(k)] = rhs(x, delta(k), v(k));
    if k == N, break; end
    d0 = delta(k); d1 = delta(k+1); v0 = v(k); v1 = v(k+1);
    for j = 0:nsub-1
        fa = j / nsub; fm = (j + 0.5) / nsub; fb = (j + 1) / nsub;
        da = d0 + (d1 - d0) * fa; dm = d0 + (d1 - d0) * fm; db = d0 + (d1 - d0) * fb;
        va = v0 + (v1 - v0) * fa; vm = v0 + (v1 - v0) * fm; vb = v0 + (v1 - v0) * fb;
        k1 = rhs(x, da, va);
        k2 = rhs(x + 0.5 * h * k1, dm, vm);
        k3 = rhs(x + 0.5 * h * k2, dm, vm);
        k4 = rhs(x + h * k3, db, vb);
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4);
    end
end

    function [dx, a] = rhs(xs, d, vv)
        af = d - xs(1) - p.lf * xs(2) / vv;
        ar = -xs(1) + p.lr * xs(2) / vv;
        Fyf = mf(af, p.Caf, Fzf);
        Fyr = mf(ar, p.Car, Fzr);
        if lag
            dF = (vv / p.sigma) * [Fyf - xs(3); Fyr - xs(4)];
            Fyf = xs(3); Fyr = xs(4);
        else
            dF = zeros(0, 1);
        end
        dx = [-xs(2) + (Fyf + Fyr) / (p.m * vv); (p.lf * Fyf - p.lr * Fyr) / p.Iz; dF];
        a = (Fyf + Fyr) / p.m;
    end

    function F = mf(a, Ca, Fz)
        if isfield(p, 'linear') && p.linear     % linear bicycle model (baseline only; never used by the thesis plant)
            F = Ca * a;
            return;
        end
        D = p.mu * Fz;
        B = Ca / (p.C * D);
        Ba = B * a;
        F = D * sin(p.C * atan(Ba - p.E * (Ba - atan(Ba))));
    end
end

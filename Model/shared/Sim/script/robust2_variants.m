function out = robust2_variants(name)
%ROBUST2_VARIANTS Single source of the vehicle-parameter variants of K3 (Documents/Shared/kehoach/KeHoach_DoNhay_K2K3.md, sections 3.2, 5.9, 6).
%
%   names = robust2_variants()           {'nom', 'load_full'}
%   A     = robust2_variants(name)       {var, value; ...} base-workspace assignments. Call AFTER load_<ctrl> (nominal values in the base
%                                        workspace), assign A in the base workspace, then run load_derived (F_zf, F_zr follow m, l_f, l_r).
%   P     = robust2_variants('payload')  struct with the payload items and the tyre constants used below (for robust2_check and the report)
%
%   robust2_variants('sweep') returns the eight trail variants of section 7 of the plan (04/12/2026): the pneumatic trail t_0
%   (t0_*) or the caster trail e_c = e_p0 - t_0 (ec_*) is scaled by -50, -25, +25, +50 %, one quantity at a time:
%       t0_*:  t_0' = f t_0,  e_p0' = e_c + t_0'          ec_*:  e_p0' = f e_c + t_0,  t_0 unchanged
%   Everything else, every table and every controller parameter stays nominal.
%
%   Only one variant was approved (user, 02/12/2026, K3-2): load_full = 5 occupants of 75 kg (EU Reg. 1230/2012, Annex I Part A, 2.6.2:
%   75 kg per passenger located at the R point), front row (2) at x = 1.10 m and rear row (3) at x = 2.00 m behind the front axle
%   (assumption of the thesis), no luggage. The wheelbase L = l_f + l_r is kept. With the payload items (dm_k at x_k):
%       m'   = m + sum(dm_k)
%       l_f' = (m l_f + sum(dm_k x_k)) / m',   l_r' = L - l_f'
%       Iz'  = Iz + m (l_f' - l_f)^2 + sum(dm_k (x_k - l_f')^2)          (parallel axis, payload as point masses)
%       C'   = C * K(F_z') / K(F_z) per axle, F_z = static load per wheel (axle load / 2)
%       K(F_z) = sin(pKy4 * atan(F_z / (pKy2 * F_z0)))                     (Pacejka, Tyre and Vehicle Dynamics, Eq. (4.E25), camber 0;
%                                                                          pKy2 = 2.130, pKy4 = 2, F_z0 = 4000 N from Table A3.1, 205/60R15)
%   The ratio keeps the nominal vehicle exactly at the values of Table 3.2. Not changed: K, n_st, C, E, c, g, t_0, e_p0 (so e_c), J_col,
%   C_col, T_f, motor_wm, and every table (T_d,ref, T_a,max, controller maps).

P.items = [150, 1.10; 225, 2.00];     % [mass kg, x m behind the front axle]: 2 x 75 kg front row, 3 x 75 kg rear row
P.pKy2 = 2.130; P.pKy4 = 2; P.Fz0 = 4000;
sweep = {'t0_m50', 't0_m25', 't0_p25', 't0_p50', 'ec_m50', 'ec_m25', 'ec_p25', 'ec_p50'};
if nargin == 0, out = {'nom', 'load_full'}; return; end
switch name
    case 'payload', out = P; return;
    case 'sweep', out = sweep; return;
    case sweep
        f = 1 + str2double(name(5:6)) / 100;
        if name(4) == 'm', f = 2 - f; end
        t0 = evalin('base', 't_0'); ec = evalin('base', 'e_p0') - t0;
        if name(1) == 't', out = {'t_0', f * t0; 'e_p0', ec + f * t0};
        else, out = {'e_p0', f * ec + t0}; end
        return;
    case 'nom', out = cell(0, 2); return;
    case 'load_full'
    otherwise, error('robust2_variants: unknown variant %s', name);
end
b = @(v) evalin('base', v);
m = b('m'); lf = b('l_f'); lr = b('l_r'); Iz = b('Iz'); g = b('g'); L = lf + lr;
dm = P.items(:, 1); x = P.items(:, 2);
m2 = m + sum(dm);
lf2 = (m * lf + sum(dm .* x)) / m2; lr2 = L - lf2;
Iz2 = Iz + m * (lf2 - lf)^2 + sum(dm .* (x - lf2).^2);
K = @(Fz) sin(P.pKy4 * atan(Fz / (P.pKy2 * P.Fz0)));
Ff = m * g * lr / L / 2;  Fr = m * g * lf / L / 2;
Ff2 = m2 * g * lr2 / L / 2; Fr2 = m2 * g * lf2 / L / 2;
out = {'m', m2; 'l_f', lf2; 'l_r', lr2; 'Iz', Iz2; ...
       'C_alpha_f', b('C_alpha_f') * K(Ff2) / K(Ff); 'C_r', b('C_r') * K(Fr2) / K(Fr)};
end

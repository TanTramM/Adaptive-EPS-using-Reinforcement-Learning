function [eEff, Mw] = tr_thesis(af, Fyf, mu, Caf, Fzf, ec, t0)
%TR_THESIS Road feedback torque of the thesis plant at the WHEEL side (thesis Eq. (2.10)-(2.11), Tires.mdl block T_r), without the 1/n_st.
%   t_p   = max(0, t_0 - t_0*C_alpha_f*|tan(alpha_f)|/(3*mu*F_zf))      pneumatic trail, shrinks with slip angle and with mu
%   e_eff = e_c + t_p                                                    effective lever arm (caster e_c is fixed)
%   M_w   = e_eff * F_yf                                                 torque about the kingpin axis from the front-axle lateral force
%   Tires.mdl outputs T_r = M_w / n_st. mu may be a scalar or the same size as af.
tp = max(0, t0 - t0 .* Caf .* abs(tan(af)) ./ (3 .* mu .* Fzf));
eEff = ec + tp;
Mw = eEff .* Fyf;
end

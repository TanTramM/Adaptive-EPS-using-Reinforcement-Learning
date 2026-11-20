function p = golf_params(varargin)
%GOLF_PARAMS Assumed (not identified) parameters of the Golf VII for sim_cum23, fixed by the P1 protocol
%   (Documents/Thesis/Verification/TheoDoi_KiemChung.md section 4.3).
%
%   p = golf_params()                        baseline
%   p = golf_params('m', 1518, 'lfL', 0.40, 'Iz_factor', 0.8)   sensitivity variants
%
%   m = 1380 kg (curb mass about 1257 kg from the handoff, plus driver and equipment; NOT checked at the source),
%   L = 2.63 m, l_f = lfL*L with lfL = 0.45, l_r = L - l_f, Iz = Iz_factor*m*l_f*l_r, n_st = 15.6 (only for the ISO tolerance conversion).
%   Tire shape from the thesis: C = 1.3, E = -1, mu = 1. C_alpha (per axle) is a placeholder here; it is identified by identify_cum23.

ip = inputParser;
addParameter(ip, 'm', 1380); addParameter(ip, 'L', 2.63); addParameter(ip, 'lfL', 0.45); addParameter(ip, 'Iz_factor', 1.0);
parse(ip, varargin{:});
a = ip.Results;
p.m = a.m; p.L = a.L; p.lf = a.lfL * a.L; p.lr = a.L - p.lf;
p.Iz = a.Iz_factor * p.m * p.lf * p.lr;
p.g = 9.81; p.C = 1.3; p.E = -1; p.mu = 1; p.nst = 15.6;
p.Caf = 120000; p.Car = 120000;
end

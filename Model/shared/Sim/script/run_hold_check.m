function run_hold_check()
%RUN_HOLD_CHECK Map on the worst CALIB window (30 km/h, 0.30 g) with a LONG hold: does e_rel fall to the static value of section 3.2?
%
%   The CALIB case (make_cases('CALIB')) is cut at t = 20 s, the end of the 0.3 g level of the 30 km/h block (ramp 17 to 18 s, checked by asserts), and the last
%   state (steering angle, speed 30 km/h, mu 0.8) is held until t = 32 s. The windows of 1 s are then taken at h = 0, 1, ..., 13 s after the end of the ramp
%   (h = 1 is the CALIB window static_v30_a0.3 and must reproduce the CALIB value). Map only, nominal T_f = 2 N.m and the control T_f = 0, ideal sensors, and
%   nominal with the noisy seed 99990 (the first seed of the common set).
%
%   Writes only into Result/Compare/Friction/Hold/. No model, parameter or shared script is changed.
%   Why: Documents/Thesis/PhanBien_LuanVan.md item A2 (the 26 % of Table 4.4 is a transient of the column under dry friction, not a steady error).
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
addpath(fullfile(modelDir, 'shared')); setup_paths;
addpath(fullfile(modelDir, 'VDB', 'Blocks', 'script'));

use_sim_tmp();
cache = 'D:\sim_cache\hold'; if ~isfolder(cache), mkdir(cache); end
Simulink.fileGenControl('set', 'CacheFolder', cache, 'CodeGenFolder', cache, 'createDir', true);
tmp = 'D:\sim_tmp\hold'; if ~isfolder(tmp), mkdir(tmp); end
setenv('TEMP', tmp); setenv('TMP', tmp);
freeC = java.io.File('C:\').getFreeSpace() / 2^30;
assert(freeC >= 10, 'run_hold_check: drive C has %.1f GB (< 10 GB)', freeC);

outDir = fullfile(repoDir, 'Result', 'Compare', 'Friction', 'Hold');
if ~isfolder(outDir), mkdir(outDir); end

% ---- the case: CALIB up to the end of the 0.3 g level of the 30 km/h block, then a constant hold
C = make_cases('CALIB');
tRampEnd = 18; tCut = 20; tEnd = 32;
iA = round(19.5 * 1000) + 1;
assert(abs(C.v(iA) * 3.6 - 30) < 1e-6, 'run_hold_check: speed at 19.5 s is %.3f km/h, not 30', C.v(iA) * 3.6);
assert(abs(C.ayTarget(iA) - 0.3) < 1e-6, 'run_hold_check: target a_y at 19.5 s is %.4f g, not 0.3', C.ayTarget(iA));
assert(abs(C.mu(iA) - 0.8) < 1e-12, 'run_hold_check: mu is not 0.8');
lab = {C.win.label}; k = find(startsWith(lab, 'static_v30_') & contains(lab, '0p3') , 1);
assert(~isempty(k) && abs(C.win(k).t0 - 19) < 1e-9 && abs(C.win(k).t1 - 20) < 1e-9, 'run_hold_check: window static_v30 at 0.3 g is not [19, 20] s');
% steering angle must be constant from the end of the ramp
j0 = round(tRampEnd * 1000) + 1; j1 = round(tCut * 1000) + 1;
assert(max(abs(C.theta1(j0:j1) - C.theta1(j1))) < 1e-9, 'run_hold_check: theta1 is not constant on [18, 20] s');
assert(abs(C.theta1(round(17.5 * 1000) + 1) - C.theta1(j1)) > 1e-3, 'run_hold_check: theta1 is already constant at 17.5 s (ramp end is not 18 s)');
t = (0:0.001:tEnd)';
n1 = j1;
S.t = t;
S.theta1 = [C.theta1(1:n1); C.theta1(n1) * ones(numel(t) - n1, 1)];
S.v = [C.v(1:n1); C.v(n1) * ones(numel(t) - n1, 1)];
S.mu = [C.mu(1:n1); 0.8 * ones(numel(t) - n1, 1)];
S.ayTarget = [C.ayTarget(1:n1); C.ayTarget(n1) * ones(numel(t) - n1, 1)];

variants = {'nom_ideal', 'Tf0_ideal', 'nom_s99990'};
rows = {}; sig = struct();
for iv = 1:numel(variants)
    var = variants{iv};
    evalin('base', 'load_map;');
    assert(abs(evalin('base', 'T_f') - 2) < 1e-12, 'run_hold_check: nominal T_f is not 2 N.m');
    if startsWith(var, 'Tf0'), vars = struct('T_f', 0); else, vars = []; end
    if endsWith(var, 'ideal'), seed = []; else, seed = 99990; end
    t0 = tic;
    L = run_custom('Model_Map', S, seed, vars);
    Simulink.sdi.clear;
    fprintf('%s done in %.0f s\n', var, toc(t0));
    sig.(var) = L;
    for h = 0:13
        a = tRampEnd + h; b = a + 1;
        m = L.t >= a & L.t < b;
        eT = mean(L.e_T(m)); tr = mean(abs(L.T_d_ref(m)));
        rows(end+1, :) = {var, h, a, b, eT, tr, 100 * eT / tr, mean(L.T_s(m)), mean(L.T_a(m))}; %#ok<AGROW>
    end
end
T = cell2table(rows, 'VariableNames', {'Variant', 'h_s', 't0', 't1', 'mean_eT_Nm', 'mean_abs_Tref_Nm', 'erel_signed_pct', 'mean_Ts_Nm', 'mean_Ta_Nm'});
writetable(T, fullfile(outDir, 'Map_hold_windows.csv'));

% decimated signals of the nominal ideal run and the T_f = 0 run for the figure and for the thesis script
D = table(sig.nom_ideal.t(1:10:end), sig.nom_ideal.T_s(1:10:end), sig.nom_ideal.T_d_ref(1:10:end), sig.Tf0_ideal.T_s(1:10:end), ...
    'VariableNames', {'t', 'T_s_nom', 'T_ref_nom', 'T_s_Tf0'});
writetable(D, fullfile(outDir, 'Map_hold_sig_ideal.csv'));

% summary text
fid = fopen(fullfile(outDir, 'Map_hold_summary.txt'), 'w');
fprintf(fid, 'Map, 30 km/h, 0.30 g, mu 0.8: signed relative deviation of the mean T_s from T_ref in 1 s windows after the end of the ramp [%%]\n');
fprintf(fid, 'h (s after ramp end, window [h, h+1])   %s\n', sprintf('%7d', 0:13));
for iv = 1:numel(variants)
    r = T(strcmp(T.Variant, variants{iv}), :);
    fprintf(fid, '%-24s  %s\n', variants{iv}, sprintf('%7.2f', r.erel_signed_pct));
end
fclose(fid);
type(fullfile(outDir, 'Map_hold_summary.txt'));
try close_system('Model_Map', 0); catch, end
end

function L = run_custom(mdl, S, runSeed, vars)
% same as calib_run.m but for a given case S and without scoring
assignin('base', 'sc_theta1', [S.t S.theta1]);
assignin('base', 'sc_v',      [S.t S.v]);
assignin('base', 'sc_mu',     [S.t S.mu]);
if ~bdIsLoaded(mdl), load_system(mdl); end
in = Simulink.SimulationInput(mdl);
in = in.setModelParameter('StopTime', sprintf('%.15g', S.t(end)));
in = in.setModelParameter('Timeout', 300);
in = in.setVariable('motor_wm', evalin('base', 'motor_wm'));
V = sensor_noise_vars(runSeed);
fn = fieldnames(V);
for k = 1:numel(fn), in = in.setVariable(fn{k}, V.(fn{k})); end
if ~isempty(vars)
    fn = fieldnames(vars);
    for k = 1:numel(fn), in = in.setVariable(fn{k}, vars.(fn{k})); end
end
so = sim(in);
L.t = S.t;
for nm = {'T_s', 'T_d_ref', 'e_T', 'T_a', 'T_a_cmd'}
    ts = so.get(['log_' nm{1}]);
    [tu, iu] = unique(ts.Time, 'last');
    L.(nm{1}) = interp1(tu, squeeze(ts.Data(iu)), S.t, 'linear', 'extrap');
end
end

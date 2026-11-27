%DIAG_KIT_VALID Why is the IONIQ 5 error LARGER inside |delta| <= 10 deg (run_kit_valid)? Diagnostic only, not a thesis result.
%   Hypotheses checked on the same samples (A0 = thesis plant with the dataset parameters, plus the kinematic model):
%     H1 steering rate: small-angle samples are the zero crossings of fast slaloms -> error grows with |d delta/dt|
%     H2 speed: for the same a_y a small angle means a higher speed, where the tire (not geometry) decides -> bin by speed
%     H3 gain: the model over/under-predicts a_y systematically (slope of measured on model, least squares through 0)
%     H4 timing: best time shift of the model (+-0.5 s) inside and outside
%   Output: printed tables and Result/Verification/RealData/KIT_diag_valid10.csv
scriptDir = fileparts(mfilename('fullpath'));
repoDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
dataDir = fullfile(repoDir, 'References', 'Dataset_KIT', '10.35097-44a91t97pmnha1k9', 'data', 'dataset');
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData');
dt = 0.05; nsub = 10; lim = 10 * pi / 180;
run(fullfile(dataDir, 'parameter.m'));
p0 = struct('m', params.vehicle.m, 'lf', params.vehicle.l_f, 'lr', params.vehicle.l_r, 'Iz', params.vehicle.I, 'g', 9.81, ...
    'Caf', params.tire.C_f, 'Car', params.tire.C_r, 'C', 1.3, 'E', -1, 'mu', 1.1);
L = params.vehicle.l;
files = [arrayfun(@(k) sprintf('dynamic_driving_asphalt_a_%d.mat', k), 1:9, 'UniformOutput', false), {'dynamic_driving_cobble_1.mat'}];
X = []; shifts = -10:10; SH = zeros(numel(shifts), 4);   % columns: sum e^2 inside, n inside, sum e^2 outside, n outside
for f = files
    s = load_kit_tr(f{1}, dataDir); mu = 1.1; if contains(f{1}, 'cobble'), mu = 0.7; end
    for i = 1:numel(s)
        q = s(i); p = p0; p.mu = mu;
        [~, a] = sim_cum23(q.delta, q.v, dt, p, nsub); ak = q.v.^2 .* q.delta / L;
        j = (q.warm:numel(q.v))'; drate = gradient(q.delta, dt);
        in = abs(q.delta(j)) <= lim;
        X = [X; in, q.v(j), abs(drate(j)) * 180 / pi, q.ay(j), a(j), ak(j), abs(q.delta(j)) * 180 / pi]; %#ok<AGROW>
        for k = 1:numel(shifts)                                % model shifted by shifts(k) samples, same scored window
            jj = j(j + shifts(k) >= 1 & j + shifts(k) <= numel(a)); e = a(jj + shifts(k)) - q.ay(jj); inn = abs(q.delta(jj)) <= lim;
            SH(k, :) = SH(k, :) + [sum(e(inn).^2), nnz(inn), sum(e(~inn).^2), nnz(~inn)];
        end
    end
end
in = X(:, 1) == 1; v = X(:, 2); dr = X(:, 3); ay = X(:, 4); am = X(:, 5); ak = X(:, 6); e = am - ay; ek = ak - ay;
rmsf = @(x) sqrt(mean(x.^2));
fprintf('samples: inside %d (%.0f s), outside %d (%.0f s)\n', nnz(in), nnz(in) * dt, nnz(~in), nnz(~in) * dt);
fprintf('median speed  inside %.1f m/s, outside %.1f m/s\n', median(v(in)), median(v(~in)));
fprintf('median |ddelta/dt| inside %.0f deg/s, outside %.0f deg/s\n', median(dr(in)), median(dr(~in)));
fprintf('RMS measured a_y inside %.2f, outside %.2f m/s2\n', rmsf(ay(in)), rmsf(ay(~in)));

rows = {};
% H1: steering-rate bins
eb = [0 10 30 60 Inf];
fprintf('\nH1 steering rate bins [deg/s] -> a_y error RMS m/s2 (model | kinematic) [seconds]\n');
for b = 1:4
    for side = [1 0]
        k = (in == side) & dr >= eb(b) & dr < eb(b+1);
        if nnz(k) < 20, continue; end
        fprintf('  rate %3g-%3g %-7s: %.2f | %.2f  [%.0f s]\n', eb(b), eb(b+1), ternary(side, 'inside', 'outside'), rmsf(e(k)), rmsf(ek(k)), nnz(k) * dt);
        rows(end+1, :) = {'H1_rate', sprintf('%g-%g', eb(b), eb(b+1)), ternary(side, 'inside', 'outside'), nnz(k) * dt, rmsf(ay(k)), rmsf(e(k)), rmsf(ek(k))}; %#ok<AGROW>
    end
end
% H2: speed bins
vb = [4 8 10 12 Inf];
fprintf('\nH2 speed bins [m/s] -> a_y error RMS m/s2 (model | kinematic) [seconds]\n');
for b = 1:4
    for side = [1 0]
        k = (in == side) & v >= vb(b) & v < vb(b+1);
        if nnz(k) < 20, continue; end
        fprintf('  v %2g-%3g %-7s: %.2f | %.2f  [%.0f s]  meas RMS %.2f\n', vb(b), vb(b+1), ternary(side, 'inside', 'outside'), rmsf(e(k)), rmsf(ek(k)), nnz(k) * dt, rmsf(ay(k)));
        rows(end+1, :) = {'H2_speed', sprintf('%g-%g', vb(b), vb(b+1)), ternary(side, 'inside', 'outside'), nnz(k) * dt, rmsf(ay(k)), rmsf(e(k)), rmsf(ek(k))}; %#ok<AGROW>
    end
end
% H3: gain (measured = g * model), and bias of error vs sign
fprintf('\nH3 least-squares gain measured/model (1 = no scale error): inside %.3f, outside %.3f; kinematic inside %.3f, outside %.3f\n', ...
    (am(in)' * ay(in)) / (am(in)' * am(in)), (am(~in)' * ay(~in)) / (am(~in)' * am(~in)), (ak(in)' * ay(in)) / (ak(in)' * ak(in)), (ak(~in)' * ay(~in)) / (ak(~in)' * ak(~in)));
eg = ay(in) - am(in) * ((am(in)' * ay(in)) / (am(in)' * am(in)));
fprintf('   inside error RMS after removing the gain: %.2f m/s2 (was %.2f)\n', rmsf(eg), rmsf(e(in)));
% H4: best shift
ri = sqrt(SH(:, 1) ./ SH(:, 2)); ro = sqrt(SH(:, 3) ./ SH(:, 4));
[mi, ki] = min(ri); [mo, ko] = min(ro);
fprintf('\nH4 time shift of the model: inside best %+.2f s (%.2f, at 0: %.2f), outside best %+.2f s (%.2f, at 0: %.2f)\n', ...
    shifts(ki) * dt, mi, ri(shifts == 0), shifts(ko) * dt, mo, ro(shifts == 0));
% steady small-angle samples (slow steering)
k = in & dr < 10;
fprintf('\ninside AND |ddelta/dt| < 10 deg/s: %.0f s, a_y error %.2f m/s2, NRMSE %.1f %%\n', nnz(k) * dt, rmsf(e(k)), 100 * rmsf(e(k)) / rmsf(ay(k)));
writetable(cell2table(rows, 'VariableNames', {'test', 'bin', 'side', 'seconds', 'ay_meas_rms', 'ay_err_model', 'ay_err_kinematic'}), fullfile(outDir, 'KIT_diag_valid10.csv'));

function r = ternary(c, a, b)
    if c, r = a; else, r = b; end
end

function run_golf_review()
%RUN_GOLF_REVIEW R6 of Documents/Shared/kehoach/KeHoach_ChayThem_PhanBien_eng.md: Golf VII identification when the two channels disagree in scale.
%   Same data, mask, splits S0-S3 and RK4 (NSUB = 4) as run_golf_b.m. Per split, two new identifications on the training files:
%     R6a  yaw-rate channel only         unknowns C_alpha_f, C_alpha_r, delta0
%     R6b  both channels, a_y scale ka   unknowns C_alpha_f, C_alpha_r, delta0, ka with a_y,measured ~ ka * a_y,model (ka in 0.6 .. 1.2)
%   Scored on the test files, pooled band 0.1 to 0.4 g (band 0.1-0.2 g and below 0.1 g too): fits R6a, R6b, the thesis parameters (R6c, plain),
%   the thesis parameters with the ka of R6b (R6c'), and the fit of run_golf_b (read from GolfB_ident.csv, for reference).
%   Outputs in Result/Verification/RealData/GolfB/Review/: GolfReview_ident.csv, GolfReview_<split>_metrics.csv, GolfReview_summary.txt (resumable per split).
%   Run: run('<repo>/Model/shared/setup_paths.m'); addpath('<repo>/Model/validation/RealData/script'); run_golf_review
scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(scriptDir)));
repoDir = fileparts(modelDir);
outDir = fullfile(repoDir, 'Result', 'Verification', 'RealData', 'GolfB', 'Review'); if ~isfolder(outDir), mkdir(outDir); end
refDir = fullfile(repoDir, 'Result', 'Verification', 'RealData', 'GolfB');
DT = 0.05; NSUB = 4; G = 9.81;
VMIN = 20 / 3.6; VMAX = 100 / 3.6; AYMAX = 0.4 * G;
files = {'Dr001_2022-03-08_62A_M7A.mat', 'Dr002_2022-03-08_M6A.mat', 'Dr003_2022-05-09_M6A.mat', ...
         'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
splits = struct('name', {'S0', 'S1', 'S2', 'S3'}, 'train', {[1 2 3], [4 2 3], [5 2 3], 5}, 'test', {[4 5], [1 5], [1 4], [1 2 3 4]});
edges = (0:0.1:0.4) * G;
logf = fullfile(outDir, 'GolfReview_summary.txt');
say = @(varargin) logline(logf, sprintf(varargin{:}));
say('R6 start %s', datestr(now, 'yyyy-mm-dd HH:MM:SS'));

data = cell(numel(files), 1);
for f = 1:numel(files)
    s = load_jkk(files{f}, [], 'vcut', VMIN, 'fc', 0);
    for i = 1:numel(s), s(i).ok = s(i).ok & s(i).v >= VMIN & s(i).v <= VMAX & abs(s(i).vr) <= AYMAX; end
    data{f} = s;
end
raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'params.json')));
pt = struct('m', raw.cum2.m.value, 'lf', raw.cum2.l_f.value, 'lr', raw.cum2.l_r.value, 'Iz', raw.cum3.Iz.value, 'g', G, ...
    'Caf', raw.cum2.C_alpha_f.value, 'Car', raw.cum2.C_r.value, 'C', raw.cum2.C.value, 'E', raw.cum2.E.value, 'mu', 1);
pt.L = pt.lf + pt.lr;
ref = readtable(fullfile(refDir, 'GolfB_ident.csv'));
kus = @(p) (p.m / p.L) * (p.lr / p.Caf - p.lf / p.Car) * G * 180 / pi;

for k = 1:numel(splits)
    sp = splits(k);
    fI = fullfile(outDir, sprintf('GolfReview_%s_ident.csv', sp.name));
    train = [data{sp.train}]; test = [data{sp.test}];
    p0 = golf_params();
    if isfile(fI)
        I = readtable(fI);
    else
        t0 = tic;
        [xa, ra] = fitModel(train, p0, NSUB, DT, 'yaw');
        say('%s R6a (yaw only): Caf %.0f Car %.0f delta0 %.4f deg resnorm %.5g (%.0f s)', sp.name, xa(1) * 1e5, xa(2) * 1e5, xa(3), ra, toc(t0)); t0 = tic;
        [xb, rb] = fitModel(train, p0, NSUB, DT, 'both');
        say('%s R6b (both + ka): Caf %.0f Car %.0f delta0 %.4f deg ka %.4f resnorm %.5g (%.0f s)', sp.name, xb(1) * 1e5, xb(2) * 1e5, xb(3), xb(4), rb, toc(t0));
        I = table({sp.name; sp.name}, {'R6a_yaw_only'; 'R6b_both_ka'}, [xa(1); xb(1)] * 1e5, [xa(2); xb(2)] * 1e5, [xa(3); xb(3)], [1; xb(4)], [ra; rb], ...
            'VariableNames', {'split', 'fit', 'C_alpha_f', 'C_alpha_r', 'delta0_deg', 'ka', 'resnorm'});
        writetable(I, fI);
    end
    % scoring on the test files
    fits = struct('name', {'R6a_yaw_only', 'R6b_both_ka', 'R6b_both_ka_unscaled', 'thesis', 'thesis_with_ka', 'runGolfB_fit'}, 'p', [], 'd0', 0, 'ka', 1);
    for q = 1:2
        p = p0; p.Caf = I.C_alpha_f(q); p.Car = I.C_alpha_r(q); fits(q).p = p; fits(q).d0 = I.delta0_deg(q) * pi / 180; fits(q).ka = I.ka(q);
    end
    fits(3).p = fits(2).p; fits(3).d0 = fits(2).d0; fits(3).ka = 1;
    rb0 = ref(strcmp(ref.split, sp.name), :);
    fits(6).p = p0; fits(6).p.Caf = rb0.C_alpha_f; fits(6).p.Car = rb0.C_alpha_r; fits(6).d0 = rb0.delta0_deg * pi / 180;
    fits(4).p = pt; fits(4).d0 = fits(6).d0; fits(5).p = pt; fits(5).d0 = fits(6).d0; fits(5).ka = I.ka(2);
    rows = {};
    for im = 1:numel(fits)
        S = zeros(4, 3); Sx = zeros(4, 3);       % per band: n, sum meas^2 (ay), sum meas^2 (yaw)  |  sum err_ay^2, sum err_yaw^2, sum model*meas_ay
        Sy = zeros(4, 2);                        % sum model*meas for ay and yaw (through-origin slope), sum model^2 for ay
        Sm = zeros(4, 2);
        for i = 1:numel(test)
            s = test(i); [g, a] = sim_cum23(s.delta - fits(im).d0, s.v, DT, fits(im).p, NSUB); a = fits(im).ka * a;
            j = (s.warm:numel(s.v))'; j = j(s.ok(j)); b = discretize(abs(s.vr(j)), edges);
            for ib = 1:4
                q = j(b == ib);
                S(ib, :) = S(ib, :) + [numel(q), sum(s.ay(q).^2), sum(s.r(q).^2)];
                Sx(ib, :) = Sx(ib, :) + [sum((a(q) - s.ay(q)).^2), sum((g(q) - s.r(q)).^2), sum(a(q) .* s.ay(q))];
                Sy(ib, :) = Sy(ib, :) + [sum(g(q) .* s.r(q)), sum(a(q).^2)];
                Sm(ib, :) = Sm(ib, :) + [sum(g(q).^2), 0];
            end
        end
        for bandName = {'below 0.1 g', '0.1-0.2 g', '0.1-0.4 g'}
            switch bandName{1}, case 'below 0.1 g', sel = 1; case '0.1-0.2 g', sel = 2; otherwise, sel = [2 3 4]; end
            T = sum(S(sel, :), 1); X = sum(Sx(sel, :), 1); Y = sum(Sy(sel, :), 1); M2 = sum(Sm(sel, :), 1);
            rows(end + 1, :) = {sp.name, fits(im).name, bandName{1}, T(1) * DT, 100 * sqrt(X(1) / T(2)), sqrt(X(1) / T(1)) / G, 100 * sqrt(X(2) / T(3)), ...
                X(3) / T(2), Y(2) == 0 || 1, Y(1) / T(3), 0}; %#ok<AGROW>
        end
    end
    % columns: slope of model on measurement through the origin for ay (sum model*meas / sum meas^2) and yaw (sum model*meas / sum meas^2)
    R = cell2table(rows(:, 1:8), 'VariableNames', {'split', 'fit', 'band', 'seconds', 'NRMSE_ay_pct', 'ay_err_rms_g', 'NRMSE_yaw_pct', 'slope_ay_model_on_meas'});
    R.slope_yaw_model_on_meas = cell2mat(rows(:, 10));
    writetable(R, fullfile(outDir, sprintf('GolfReview_%s_metrics.csv', sp.name)));
    pool = R(strcmp(R.band, '0.1-0.4 g'), :);
    for r = 1:height(pool)
        say('%s %-22s pooled 0.1-0.4 g: NRMSE ay %.1f %% (%.4f g) yaw %.1f %% slope ay %.3f yaw %.3f', sp.name, pool.fit{r}, pool.NRMSE_ay_pct(r), pool.ay_err_rms_g(r), pool.NRMSE_yaw_pct(r), ...
            pool.slope_ay_model_on_meas(r), pool.slope_yaw_model_on_meas(r));
    end
    say('%s Kus (deg/g): R6a %.2f, R6b %.2f, thesis %.2f', sp.name, kus(setCaf(p0, I.C_alpha_f(1), I.C_alpha_r(1))), kus(setCaf(p0, I.C_alpha_f(2), I.C_alpha_r(2))), kus(pt));
end
say('R6 finished %s', datestr(now, 'yyyy-mm-dd HH:MM:SS'));
end

function p = setCaf(p, a, b), p.Caf = a; p.Car = b; end

function [x, resn] = fitModel(train, p0, nsub, dt, mode)
    % scaled unknowns: [Caf Car] in 1e5 N/rad, delta0 in deg, and (mode 'both') ka
    [ay_rms, r_rms] = measuredRms(train);
    x0 = [p0.Caf / 1e5, p0.Car / 1e5, 0]; lb = [0.3, 0.3, -1]; ub = [4, 4, 1];
    if strcmp(mode, 'both'), x0 = [x0 1]; lb = [lb 0.6]; ub = [ub 1.2]; end
    opts = optimoptions('lsqnonlin', 'Display', 'off', 'FunctionTolerance', 1e-8, 'StepTolerance', 1e-8, 'MaxIterations', 40);
    [x, resn] = lsqnonlin(@resid, x0, lb, ub, opts);
    function res = resid(x)
        q = p0; q.Caf = x(1) * 1e5; q.Car = x(2) * 1e5; d0 = x(3) * pi / 180; ka = 1; if numel(x) > 3, ka = x(4); end
        res = zeros(0, 1);
        for i = 1:numel(train)
            s = train(i); [g, a] = sim_cum23(s.delta - d0, s.v, dt, q, nsub);
            j = (s.warm:numel(s.v))'; j = j(s.ok(j));
            if strcmp(mode, 'both'), res = [res; (ka * a(j) - s.ay(j)) / ay_rms; (g(j) - s.r(j)) / r_rms]; %#ok<AGROW>
            else, res = [res; (g(j) - s.r(j)) / r_rms]; end %#ok<AGROW>
        end
    end
end

function [ay_rms, r_rms] = measuredRms(segs)
    sa = 0; sr = 0; n = 0;
    for i = 1:numel(segs)
        s = segs(i); j = (s.warm:numel(s.v))'; j = j(s.ok(j));
        sa = sa + sum(s.ay(j).^2); sr = sr + sum(s.r(j).^2); n = n + numel(j);
    end
    ay_rms = sqrt(sa / n); r_rms = sqrt(sr / n);
end

function logline(file, txt)
    fid = fopen(file, 'a'); fprintf(fid, '%s\n', txt); fclose(fid); fprintf('%s\n', txt);
end

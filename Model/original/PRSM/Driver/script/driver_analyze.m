function driver_analyze(seed)
%DRIVER_ANALYZE Tables and figures of D4 to D7 (KeHoach_NguoiLai.txt) from Result/PRSM/Driver/Driver_runs_s<seed>.mat (made by run_driver_cases.m).
%   Definitions (fixed BEFORE the runs, D0(d) of the plan):
%     pose        course angle chi = int(a_y/v) dt, psi = int(gamma) dt, beta = chi - psi, X = int(v cos chi), Y = int(v sin chi) (a_y of the Plant in m/s^2;
%                 the Plant does not output X, Y, psi, so they are integrated from its true outputs, as the centre line is, equation D3)
%     e_y(t)      signed lateral distance (left positive) from the vehicle to the centre line X_tgt-Y_tgt
%     Delta_y     max_t |e_y(orig) - e_y(mu08)| of the SAME controller and hand set (the part of the drift that is due to mu)
%     rigid       RMS e_T over t >= 2 s of the whole short scene (as run_cases.m), model Model_<ctrl>
%     tie rule    tie when |A-B|/max(A,B) < 5 % in at least one of the two quantities; else same direction when the signs of (Map - MapPID) agree
%     oscillation theta1 is oscillating when the RMS of theta1 - movmean(theta1, 0.4 s) over t >= 2 s exceeds 0.002 rad (reported together with the number)
%     holds       hold segments = samples with |a_y target| >= 0.9 max|a_y target| of the scene
    if nargin < 1, seed = 99999; end
    scriptDir = fileparts(mfilename('fullpath')); driverDir = fileparts(scriptDir); modelDir = fileparts(fileparts(fileparts(driverDir)));
    driver_env('main');
    out = result_dir('Driver');
    s = load(fullfile(out, sprintf('Driver_runs_s%05d.mat', seed))); runs = s.runs;
    dc = make_driver_cases();
    ref = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'ref.json')));
    raw = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'driver.json')));
    sets = {'H_relaxed', 'W', 'H_tense'}; ctrls = {'Map', 'MapPID'}; scenes = {'stair', 'pud', 'lane'};
    Kh = cellfun(@(x) raw.sets.(x).K_h, sets);
    stag = sprintf('s%05d', seed);

    %% ---------- D4: hand force, target angle, centre line ----------
    f = figure('Visible', 'off', 'Position', [30 30 1500 850]);
    for i = 1:3
        Dk = dc(strcmp({dc.tag}, [scenes{i} '_orig']));
        subplot(3, 3, i); hold on;
        for si = 1:3, plot(Dk.t, hand_force(Dk, Kh(si)), 'LineWidth', 1); end
        grid on; ylabel('T_h [N.m]'); title(sprintf('%s: hand force T_h = T_{d,ref} + K_h \\theta_{1,tgt}', scenes{i}));
        if i == 1, legend('H relaxed K_h 4.17', 'W K_h 0', 'H tense K_h 78.63', 'Location', 'best'); end
        subplot(3, 3, 3 + i); plot(Dk.t, Dk.theta1_tgt, 'k', 'LineWidth', 1); grid on; ylabel('\theta_{1,tgt} [rad]');
        subplot(3, 3, 6 + i); plot(Dk.X_tgt, Dk.Y_tgt, 'k', 'LineWidth', 1); hold on;
        low = Dk.mu < 0.79; plot(Dk.X_tgt(low), Dk.Y_tgt(low), 'r.', 'MarkerSize', 4); axis equal; grid on; xlabel('X_{tgt} [m]'); ylabel('Y_{tgt} [m]');
        if i == 1, legend('centre line', 'mu < 0.8', 'Location', 'best'); end
    end
    exportgraphics(f, fullfile(out, 'Driver_D4_hand_force_centre_line.png'), 'Resolution', 120); close(f);

    %% ---------- derived quantities of every run ----------
    for k = 1:numel(runs)
        Dk = dc(strcmp({dc.tag}, runs(k).tag)); L = runs(k).L;
        runs(k).Dk = Dk; %#ok<AGROW>
        if ~strcmp(runs(k).set, 'rigid')
            chi = cumtrapz(L.t, L.a_y ./ L.v); psi = cumtrapz(L.t, L.gamma);
            P.chi = chi; P.psi = psi; P.beta = chi - psi; P.X = cumtrapz(L.t, L.v .* cos(chi)); P.Y = cumtrapz(L.t, L.v .* sin(chi));
            P.ey = lateral_offset(P.X, P.Y, Dk.X_tgt, Dk.Y_tgt);
            runs(k).P = P;
        end
    end
    get = @(c, st, tg) runs(strcmp({runs.key}, sprintf('%s|%s|%s', c, st, tg)));
    TaMax = @(v) interp1(ref.Ta_max.v_kmh(:), ref.Ta_max.Ta_max_Nm(:), v * 3.6, 'linear', 'extrap');

    %% ---------- tables: one row per (set, controller, scene) ----------
    rows = {};
    for si = 1:numel(sets)
        for c = 1:2
            for i = 1:3
                ro = get(ctrls{c}, sets{si}, [scenes{i} '_orig']); rm = get(ctrls{c}, sets{si}, [scenes{i} '_mu08']);
                rg = get(ctrls{c}, 'rigid', [scenes{i} '_orig']);
                if isempty(ro) || isempty(rm) || isempty(rg), continue; end
                t = ro.L.t; w = t >= 2; Dk = ro.Dk;
                hold_ = abs(Dk.ayTarget) >= 0.9 * max(abs(Dk.ayTarget));
                dy = max(abs(ro.P.ey - rm.P.ey));
                th0 = rm.L.theta1 - Dk.theta1_tgt;
                hf = sqrt(mean((ro.L.theta1(w) - movmean(ro.L.theta1(w), 400)).^2));
                hfm = sqrt(mean((rm.L.theta1(w) - movmean(rm.L.theta1(w), 400)).^2));
                dtl = t(2) - t(1); a = dtl / (1 / (2*pi*5) + dtl); hp = ro.L.T_a - filter(a, [1 -(1 - a)], ro.L.T_a);
                rows(end+1, :) = {sets{si}, Kh(si), ctrls{c}, scenes{i}, max(abs(ro.P.ey)), max(abs(rm.P.ey)), dy, max(abs(ro.L.theta1)), ...
                    max(abs(th0(hold_))), max(abs(th0)), 100 * mean(abs(ro.L.T_a(w)) >= 0.98 * TaMax(ro.L.v(w))), hf, hfm, hf > 0.002 || hfm > 0.002, ...
                    sqrt(mean(hp(w).^2)), sqrt(mean(ro.L.e_T(w).^2)), max(abs(ro.L.e_T(w))), sqrt(mean(rg.L.e_T(w).^2)), max(abs(rg.L.e_T(w)))}; %#ok<AGROW>
            end
        end
    end
    T = cell2table(rows, 'VariableNames', {'HandSet', 'K_h', 'Ctrl', 'Scene', 'MaxAbsEy_m', 'MaxAbsEy_mu08_m', 'DeltaY_m', 'Theta1Max_rad', ...
        'MaxTh1Err_hold_mu08_rad', 'MaxTh1Err_mu08_rad', 'TaAtLimit_pct', 'Theta1HF_rms_rad', 'Theta1HF_rms_mu08_rad', 'Oscillating', 'S_Ta_Nm', ...
        'RMS_eT_force_Nm', 'MaxAbs_eT_force_Nm', 'RMS_eT_rigid_Nm', 'MaxAbs_eT_rigid_Nm'});
    writetable(T, fullfile(out, sprintf('Driver_D5_D6_table_%s.csv', stag)));
    writetable(T(strcmp(T.HandSet, 'H_relaxed'), :), fullfile(out, sprintf('Driver_D5_table_%s.csv', stag)));

    %% ---------- Map - MapPID lateral gap and D7 ranking ----------
    r7 = {};
    for si = 1:numel(sets)
        for i = 1:3
            a = T(strcmp(T.HandSet, sets{si}) & strcmp(T.Ctrl, 'Map') & strcmp(T.Scene, scenes{i}), :);
            b = T(strcmp(T.HandSet, sets{si}) & strcmp(T.Ctrl, 'MapPID') & strcmp(T.Scene, scenes{i}), :);
            if isempty(a) || isempty(b), continue; end
            A1 = a.RMS_eT_rigid_Nm; B1 = b.RMS_eT_rigid_Nm; A2 = a.DeltaY_m; B2 = b.DeltaY_m;
            tie = abs(A1 - B1) / max(A1, B1) < 0.05 || abs(A2 - B2) / max(A2, B2) < 0.05;
            if tie, verdict = 'hoa'; elseif sign(A1 - B1) == sign(A2 - B2), verdict = 'cung chieu'; else, verdict = 'nguoc chieu'; end
            ro = get('Map', sets{si}, [scenes{i} '_orig']); rp = get('MapPID', sets{si}, [scenes{i} '_orig']);
            gap = max(abs(ro.P.ey - rp.P.ey));
            r7(end+1, :) = {sets{si}, Kh(si), scenes{i}, A1, B1, (A1 - B1) / max(A1, B1) * 100, A2, B2, (A2 - B2) / max(A2, B2) * 100, gap, verdict}; %#ok<AGROW>
        end
    end
    T7 = cell2table(r7, 'VariableNames', {'HandSet', 'K_h', 'Scene', 'RMS_eT_rigid_Map', 'RMS_eT_rigid_MapPID', 'RigidDiff_pct_of_max', ...
        'DeltaY_Map_m', 'DeltaY_MapPID_m', 'DeltaYDiff_pct_of_max', 'LateralGap_Map_vs_MapPID_m', 'Verdict'});
    writetable(T7, fullfile(out, sprintf('Driver_D7_ranking_%s.csv', stag)));
    disp(T7);

    %% ---------- pose csv of the main hand set ----------
    for k = 1:numel(runs)
        if ~strcmp(runs(k).set, 'H_relaxed'), continue; end
        L = runs(k).L; P = runs(k).P; Dk = runs(k).Dk;
        theta2 = cumtrapz(L.t, L.theta2_dot); i10 = 1:10:numel(L.t);
        Tp = table(L.t, P.X, P.Y, P.psi, P.beta, L.gamma, L.v, L.mu, L.theta1, theta2, L.a_y, L.T_s, L.T_d_ref, L.e_T, L.T_a, P.ey, Dk.X_tgt, Dk.Y_tgt, ...
            'VariableNames', {'t', 'X', 'Y', 'psi', 'beta', 'gamma', 'v', 'mu', 'theta1', 'theta2', 'a_y', 'T_s', 'T_d_ref', 'e_T', 'T_a', 'e_y', 'X_tgt', 'Y_tgt'});
        sc = strsplit(runs(k).tag, '_');
        writetable(Tp(i10, :), fullfile(out, sprintf('%s_DRIVER%s_pose_%s_%s.csv', runs(k).ctrl, sc{1}, sc{2}, stag)));
    end

    %% ---------- D5 figures ----------
    col = struct('Map', [0.85 0.33 0.1], 'MapPID', [0 0.45 0.74]);
    for i = 1:3
        ro = get('Map', 'H_relaxed', [scenes{i} '_orig']); rp = get('MapPID', 'H_relaxed', [scenes{i} '_orig']);
        mo = get('Map', 'H_relaxed', [scenes{i} '_mu08']); mp = get('MapPID', 'H_relaxed', [scenes{i} '_mu08']);
        if isempty(ro) || isempty(rp), continue; end
        Dk = ro.Dk; t = Dk.t; low = Dk.mu < 0.79;
        f = figure('Visible', 'off', 'Position', [30 30 1400 1000]);
        tl = tiledlayout(5, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
        title(tl, sprintf('Scene %s, hand-force driver H relaxed (J %.3f, C %.2f, K %.2f), seed %d', scenes{i}, raw.sets.H_relaxed.J_h, raw.sets.H_relaxed.C_h, raw.sets.H_relaxed.K_h, seed));
        nexttile([2 1]); plot(Dk.X_tgt, Dk.Y_tgt, 'k:', 'LineWidth', 1); hold on;
        plot(ro.P.X, ro.P.Y, 'Color', col.Map, 'LineWidth', 1.2); plot(rp.P.X, rp.P.Y, 'Color', col.MapPID, 'LineWidth', 1.2);
        plot(ro.P.X(low), ro.P.Y(low), '.', 'Color', [0.8 0 0], 'MarkerSize', 6); axis equal; grid on; xlabel('X [m]'); ylabel('Y [m]');
        legend('centre line', 'Map', 'MapPID', 'low-mu part (Map)', 'Location', 'best'); title('path, top view');
        nexttile([2 1]); hold on; shade(t, low); plot(t, ro.P.ey, 'Color', col.Map, 'LineWidth', 1.2); plot(t, rp.P.ey, 'Color', col.MapPID, 'LineWidth', 1.2);
        if ~isempty(mo), plot(t, mo.P.ey, '--', 'Color', col.Map); end
        if ~isempty(mp), plot(t, mp.P.ey, '--', 'Color', col.MapPID); end
        grid on; ylabel('e_y [m]'); title('lateral offset from the centre line (dashed: mu 0.8 control)'); xlabel('t [s]');
        nexttile; hold on; shade(t, low); plot(t, Dk.theta1_tgt, 'k:'); plot(t, ro.L.theta1, 'Color', col.Map); plot(t, rp.L.theta1, 'Color', col.MapPID); grid on; ylabel('\theta_1 [rad]'); title('steering wheel angle');
        nexttile; hold on; shade(t, low); plot(t, Dk.ayTarget * 9.81, 'k:'); plot(t, ro.L.a_y, 'Color', col.Map); plot(t, rp.L.a_y, 'Color', col.MapPID); grid on; ylabel('a_y [m/s^2]'); title('lateral acceleration (dotted: target)');
        nexttile; hold on; shade(t, low); plot(t, ro.L.T_a, 'Color', col.Map); plot(t, rp.L.T_a, 'Color', col.MapPID); plot(t, TaMax(ro.L.v), 'k:'); grid on; ylabel('T_a [N.m]'); xlabel('t [s]'); title('assist torque (dotted: T_{a,max})');
        nexttile; hold on; shade(t, low); plot(t, ro.L.mu, 'k'); grid on; ylabel('\mu [-]'); xlabel('t [s]'); title('friction');
        nexttile; hold on; shade(t, low); plot(t, ro.L.T_s, 'Color', col.Map); plot(t, rp.L.T_s, 'Color', col.MapPID); plot(t, ro.L.T_d_ref, 'k:'); grid on; ylabel('T_s [N.m]'); xlabel('t [s]'); title('torsion bar torque (dotted: T_{d,ref})');
        exportgraphics(f, fullfile(out, sprintf('Map_vs_MapPID_DRIVER%s_path_%s.png', scenes{i}, stag)), 'Resolution', 120); close(f);
    end
    f = figure('Visible', 'off', 'Position', [30 30 1400 800]);
    for i = 1:3
        mo = get('Map', 'H_relaxed', [scenes{i} '_mu08']); mp = get('MapPID', 'H_relaxed', [scenes{i} '_mu08']);
        if isempty(mo) || isempty(mp), continue; end
        Dk = mo.Dk;
        subplot(3, 1, i); plot(Dk.t, mo.L.theta1 - Dk.theta1_tgt, 'Color', col.Map); hold on; plot(Dk.t, mp.L.theta1 - Dk.theta1_tgt, 'Color', col.MapPID); grid on;
        ylabel('\theta_1 - \theta_{1,tgt} [rad]'); title(sprintf('%s, mu 0.8 control: does the hand force T_h reproduce the target angle?', scenes{i})); legend('Map', 'MapPID', 'Location', 'best');
    end
    xlabel('t [s]'); exportgraphics(f, fullfile(out, sprintf('Map_vs_MapPID_DRIVER_theta1err_mu08_%s.png', stag)), 'Resolution', 120); close(f);

    %% ---------- D6 figure: RMS e_T and Delta_y against K_h ----------
    f = figure('Visible', 'off', 'Position', [30 30 1300 900]);
    xk = max(Kh, 0.5);                       % K_h = 0 is drawn at the left edge (x = 0.5)
    [xs, ord] = sort(xk);
    for i = 1:3
        subplot(3, 2, 2*i - 1); hold on;
        for c = 1:2
            v = nan(1, 3); rig = nan;
            for si = 1:3
                q = T(strcmp(T.HandSet, sets{si}) & strcmp(T.Ctrl, ctrls{c}) & strcmp(T.Scene, scenes{i}), :);
                if ~isempty(q), v(si) = q.RMS_eT_force_Nm; rig = q.RMS_eT_rigid_Nm; end
            end
            plot(xs, v(ord), '-o', 'Color', col.(ctrls{c}), 'LineWidth', 1.2);
            yline(rig, '--', 'Color', col.(ctrls{c}));
        end
        set(gca, 'XScale', 'log'); grid on; ylabel('RMS e_T [N.m]'); title(sprintf('%s: RMS e_T (dashed: rigid driver)', scenes{i})); xlim([0.4 120]); xticks([0.5 4.17 78.63]); xticklabels({'0', '4.17', '78.63'});
        subplot(3, 2, 2*i); hold on;
        for c = 1:2
            v = nan(1, 3);
            for si = 1:3
                q = T(strcmp(T.HandSet, sets{si}) & strcmp(T.Ctrl, ctrls{c}) & strcmp(T.Scene, scenes{i}), :);
                if ~isempty(q), v(si) = q.DeltaY_m; end
            end
            plot(xs, v(ord), '-o', 'Color', col.(ctrls{c}), 'LineWidth', 1.2);
        end
        set(gca, 'XScale', 'log'); grid on; ylabel('\Delta_y [m]'); title(sprintf('%s: lateral shift due to mu', scenes{i})); xlim([0.4 120]); xticks([0.5 4.17 78.63]); xticklabels({'0', '4.17', '78.63'});
        if i == 1, legend('Map', 'MapPID', 'Location', 'best'); end
        if i == 3, xlabel('K_h [N.m/rad] (0 at the left edge)'); subplot(3, 2, 5); xlabel('K_h [N.m/rad] (0 at the left edge)'); end
    end
    exportgraphics(f, fullfile(out, sprintf('Map_vs_MapPID_DRIVER_stiffness_%s.png', stag)), 'Resolution', 120); close(f);
    fprintf('driver_analyze: done, files in %s\n', out);
end

function shade(t, low)
% light red bands where mu is low
    yl = [-1e3 1e3]; d = diff([0; low(:); 0]); a = find(d == 1); b = find(d == -1) - 1;
    for j = 1:numel(a), p = patch([t(a(j)) t(b(j)) t(b(j)) t(a(j))], [yl(1) yl(1) yl(2) yl(2)], [1 0.85 0.85], 'EdgeColor', 'none', 'HandleVisibility', 'off'); set(p, 'YLimInclude', 'off'); end
    set(gca, 'Layer', 'bottom');
end

function ey = lateral_offset(X, Y, Xt, Yt)
% signed distance (left of the path positive) from each point (X, Y) to the polyline (Xt, Yt); points are taken every 10 ms and held between
    n = numel(X); idx = unique([1:10:n, n]); ey = nan(n, 1);
    Xs = Xt(1:5:end); Ys = Yt(1:5:end);
    for q = idx
        d2 = (Xs - X(q)).^2 + (Ys - Y(q)).^2; [~, m] = min(d2);
        best = inf; sgn = 1;
        for j = max(m - 1, 1):min(m, numel(Xs) - 1)
            p0 = [Xs(j) Ys(j)]; p1 = [Xs(j+1) Ys(j+1)]; seg = p1 - p0; L2 = max(seg * seg', eps);
            u = min(max(([X(q) Y(q)] - p0) * seg' / L2, 0), 1); pc = p0 + u * seg; dv = [X(q) Y(q)] - pc; dist = norm(dv);
            if dist < best, best = dist; sgn = sign(seg(1) * dv(2) - seg(2) * dv(1)); if sgn == 0, sgn = 1; end, end
        end
        ey(q) = sgn * best;
    end
    ey = fillmissing(ey, 'previous');
end

function matlab_assets()
%MATLAB_ASSETS Figures and numbers of the defence deck that are not in the thesis:
%   1. stability margins of the linearized loops, without and with the a_y -> T_ref path (question of the defence, not on a slide),
%   2. Bode plot of the open loop at the hardest operating point of MapPID      -> assets/bode_vong_ho.png   (backup slide),
%   3. screenshots of Model_MapPID                                              -> assets/simulink_*.png      (backup slide),
%   4. one run of Model_MapPID on STEADY, seed 99999, to check that the model opens and runs (nothing is saved).
%   Usage (MATLAB): run('<repo>/tools/ppt_baove/matlab_assets.m')
here = fileparts(mfilename('fullpath'));
repo = fileparts(fileparts(here));
modelDir = fullfile(repo, 'Model');
addpath(fullfile(modelDir, 'shared')); setup_paths;
assets = fullfile(here, 'assets');

margins_and_bode(modelDir, assets);
simulink_shots(modelDir, assets);
simulink_run(modelDir);
end

%% ---------------------------------------------------------------- margins
function margins_and_bode(modelDir, assets)
P = map_params(); Cal = calibrate_map_cached(); ops = map_op_points();
w = logspace(-1, 5, 3000)'; jw = 1i * w;
ref = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'ref.json')));
vbp = ref.fine.v_breakpoints_kmh(:); abp = ref.fine.ay_breakpoints_g(:) * 9.81; Tref = ref.fine.table_Nm';   % rows v, columns a_y
m = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'map.json')));    mp = m.design;
p = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'pid.json')));    pd = p.design;
x = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'mappid.json'))); xd = x.design;

names = {'Map', 'PID', 'MapPID'};
D = {struct('k', mp.Kmax, 'lead', mp.lead, 'lag', mp.lag, 'Kp', 0, 'Ki', 0, 'Kd', 0, 'Tf', 1e-3), ...
     struct('k', 0, 'lead', mp.lead, 'lag', mp.lag, 'Kp', pd.Kp, 'Ki', pd.Ki, 'Kd', pd.Kd, 'Tf', pd.Tf), ...
     struct('k', xd.Kmax, 'lead', xd.lead, 'lag', xd.lag, 'Kp', xd.Kp, 'Ki', xd.Ki, 'Kd', xd.Kd, 'Tf', xd.Tf)};

Td = 1e-3; wm = 2 * pi * 100; Tay = 0.01;
Gm = wm ./ (jw + wm) .* exp(-jw * Td);
Hay = (1 - exp(-jw * Tay)) ./ (jw * Tay);                % 10 ms zero-order hold of the a_y sensor
s = tf('s');
[nd, dd] = pade(Td, 3); Dly = tf(nd, dd);
[ny, dy] = pade(Tay / 2, 3); Day = tf(ny, dy);

n = numel(Cal.v_kmh) * size(ops, 1);
res = struct('PM', {Inf(1, 3), Inf(1, 3)}, 'GM', {Inf(1, 3), Inf(1, 3)}, 'wc', {zeros(1, 3), zeros(1, 3)}, ...
    'stable', {true(1, 3), true(1, 3)});                 % res(1): T_s loop only, res(2): with the a_y path
worst = struct('PM', Inf);
idx = 0;
for iv = 1:numel(Cal.v_kmh)
    for io = 1:size(ops, 1)
        idx = idx + 1;
        v = Cal.v_kmh(iv) / 3.6; ay = ops(io, 1) * P.g;
        G = map_plant_lin(P, v, ay, ops(io, 2));
        A = G.A; B = G.B; Cts = G.C;
        Cay = v * (A(3, :) + [0 0 0 1]);                 % a_y = v (beta_dot + gamma); B(3) = 0
        G2 = ss(A, B, [Cts; Cay], 0);
        r = squeeze(freqresp(G2, w)).';                  % [T_s, a_y]
        ka = slope_ref(vbp, abp, Tref, Cal.v_kmh(iv), ay);
        for c = 1:3
            d = D{c};
            H = (1 + jw / d.lead.z) ./ (1 + jw / d.lead.p) .* (1 + jw / d.lag.z1) ./ (1 + jw / d.lag.p1);
            Cpi = d.Kp + d.Ki ./ jw; Cd = d.Kd * jw ./ (d.Tf * jw + 1);
            kset = d.k * [0 0.25 0.5 0.75 1]; if d.k == 0, kset = 0; end
            for k = kset
                L1 = -Gm .* (k * H + Cpi + Cd) .* r(:, 1);
                L2 = -Gm .* ((k * H + Cpi + Cd) .* r(:, 1) - Cpi .* (ka * Hay) .* r(:, 2));
                if all(abs(L1) == 0), continue; end
                LL = {L1, L2};
                for j = 1:2
                    [pm, gm, wc, st] = margins_of(w, LL{j});
                    res(j).PM(c) = min(res(j).PM(c), pm); res(j).GM(c) = min(res(j).GM(c), gm);
                    res(j).wc(c) = max(res(j).wc(c), wc); res(j).stable(c) = res(j).stable(c) && st;
                end
                % independent check of the a_y loop: closed-loop poles with Pade delays
                Hs = (1 + s / d.lead.z) / (1 + s / d.lead.p) * (1 + s / d.lag.z1) / (1 + s / d.lag.p1);
                Ks = ss(k * Hs + d.Kd * s / (d.Tf * s + 1)) * [1 0];
                if d.Kp ~= 0 || d.Ki ~= 0
                    Ks = Ks + ss(d.Kp + d.Ki / s) * [ss(1), -ka * ss(Day)];
                end
                CL = feedback(G2, ss(tf(wm, [1 wm]) * Dly) * Ks, +1);
                if max(real(eig(CL.A))) >= 0, res(2).stable(c) = false; end
                if c == 3
                    pm = margins_of(w, L2 * 0 + L1);
                    if pm < worst.PM, worst = struct('PM', pm, 'v', Cal.v_kmh(iv), 'ay', ops(io, 1), 'mu', ops(io, 2), 'k', k, 'r', r); end
                end
            end
        end
    end
end
assert(idx == n);

fprintf('\n68 operating points, smallest margin over points and map slopes\n');
label = {'T_s loop only', 'with a_y path'};
for j = 1:2
    for c = 1:3
        fprintf('%-14s %-7s PM %6.2f deg | GM %5.2f | highest crossover %6.1f rad/s (%.1f Hz) | stable %d\n', ...
            label{j}, names{c}, res(j).PM(c), res(j).GM(c), res(j).wc(c), res(j).wc(c) / (2 * pi), res(j).stable(c));
    end
end
fprintf('hardest point of MapPID: v %g km/h, a_y %g g, mu %g, map slope %g\n', worst.v, worst.ay, worst.mu, worst.k);

plot_bode(w, jw, Gm, D, names, worst, fullfile(assets, 'bode_vong_ho.png'));
end

function k = slope_ref(vbp, abp, T, v_kmh, ay)
% slope dT_ref/da_y of the reference table (mean of the two sides on a breakpoint)
row = interp1(vbp, T, v_kmh);
h = 1e-4;
k = (interp1(abp, row, ay + h) - interp1(abp, row, max(ay - h, 0))) / (ay + h - max(ay - h, 0));
end

function [PM, GM, wc, stable] = margins_of(w, L)
% same crossover search as Model/original/Controllers/MapPID/script/mappid_margins.m
mag = abs(L);
ph = unwrap(angle(L)); ph = ph - 2 * pi * round(ph(1) / (2 * pi));
phw = unwrap(angle(1 + L));
stable = abs(phw(end) - phw(1)) < pi && mag(end) < 0.5;
s = mag - 1; s1 = s(1:end-1); s2 = s(2:end);
cross = s1 .* s2 < 0; f = s1 ./ (s1 - s2);
phc = ph(1:end-1) + f .* (ph(2:end) - ph(1:end-1));
pm = 180 + rad2deg(phc); pm(~cross) = Inf; PM = min(pm);
wc = max([0; w([cross; false])]);
q = ph + pi;
jj = (q(1:end-1) .* q(2:end) < 0) | ((ph(1:end-1) + 3 * pi) .* (ph(2:end) + 3 * pi) < 0);
gm = 1 ./ (0.5 * mag(1:end-1) + 0.5 * mag(2:end)); gm(~jj) = Inf; GM = min(gm);
end

function plot_bode(w, jw, Gm, D, names, worst, file)
col = [0 114 189; 217 83 25; 119 172 48] / 255;
f = figure('Visible', 'off', 'Color', 'w', 'Position', [50 50 980 640]);
tl = tiledlayout(f, 2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
ax1 = nexttile(tl); hold(ax1, 'on'); ax2 = nexttile(tl); hold(ax2, 'on');
hz = w / (2 * pi); h = gobjects(1, 3);
for c = 1:3
    d = D{c};
    H = (1 + jw / d.lead.z) ./ (1 + jw / d.lead.p) .* (1 + jw / d.lag.z1) ./ (1 + jw / d.lag.p1);
    C = d.Kp + d.Ki ./ jw + d.Kd * jw ./ (d.Tf * jw + 1);
    L = -Gm .* (d.k * H + C) .* worst.r(:, 1);
    mag = 20 * log10(abs(L));
    ph = unwrap(angle(L)); ph = rad2deg(ph - 2 * pi * round(ph(1) / (2 * pi)));
    h(c) = plot(ax1, hz, mag, 'Color', col(c, :), 'LineWidth', 2.2);
    plot(ax2, hz, ph, 'Color', col(c, :), 'LineWidth', 2.2);
    i = find(mag(1:end-1) .* mag(2:end) < 0, 1, 'last');
    plot(ax1, hz(i), 0, 'o', 'Color', col(c, :), 'MarkerFaceColor', col(c, :), 'MarkerSize', 8);
    plot(ax2, hz(i), ph(i), 'o', 'Color', col(c, :), 'MarkerFaceColor', col(c, :), 'MarkerSize', 8);
    fprintf('Bode point, %-7s: crossover %.1f Hz, PM %.1f deg\n', names{c}, hz(i), 180 + ph(i));
end
yline(ax1, 0, '--', 'Color', [0.4 0.4 0.4], 'LineWidth', 1);
yline(ax2, -180, '--', 'Color', [0.4 0.4 0.4], 'LineWidth', 1);
for ax = [ax1 ax2]
    set(ax, 'XScale', 'log', 'FontSize', 16, 'FontName', 'Calibri', 'Box', 'on', 'XLim', [0.1 200]);
    grid(ax, 'on');
end
ylabel(ax1, 'Độ lợi (dB)'); ylabel(ax2, 'Pha (độ)'); xlabel(ax2, 'Tần số (Hz)');
ylim(ax1, [-20 50]); ylim(ax2, [-270 0]); set(ax2, 'YTick', -270:90:0);
legend(ax1, h, names, 'Location', 'northeast', 'FontSize', 15);
exportgraphics(f, file, 'Resolution', 220);
close(f);
end

%% ---------------------------------------------------------------- Simulink
function simulink_shots(modelDir, assets)
% The blocks are re-placed in memory only (landscape layout for a slide); the model file is not saved.
mdl = 'Model_MapPID';
load_system(fullfile(modelDir, 'original', 'Controllers', 'MapPID', [mdl '.mdl']));
loop = [mdl '/Model_MapPID']; ctl = [loop '/MapPID'];
layout_controller(ctl);
layout_loop(loop);
print(['-s' loop], '-dpng', '-r220', fullfile(assets, 'simulink_vong_kin.png'));
print(['-s' ctl], '-dpng', '-r220', fullfile(assets, 'simulink_mappid.png'));
close_system(mdl, 0);
end

function layout_controller(sys)
set_font(sys);
tag(sys, 'From', 'T_s', 'Cal T_a_map', 20, 20);      tag(sys, 'From', 'v', 'Cal T_a_map', 20, 60);
put(sys, 'Cal T_a_map', 170, 20, 130, 66);           tag(sys, 'Goto', 'T_a_map', 'Cal T_a_map', 345, 41);
tag(sys, 'From', 'T_a_map', 'Cal u_map', 480, 41);   put(sys, 'Cal u_map', 620, 20, 130, 66);
tag(sys, 'Goto', 'u_map', 'Cal u_map', 800, 41);
tag(sys, 'From', 'v', 'Reference', 20, 140);         put(sys, 'a_y', 45, 182);
put(sys, 'Reference', 170, 135, 130, 66);            tag(sys, 'Goto', 'T_d_ref', 'Reference', 345, 156);
tag(sys, 'From', 'T_s', 'Sum_eT', 480, 140);         tag(sys, 'From', 'T_d_ref', 'Sum_eT', 480, 184);
put(sys, 'Sum_eT', 630, 158);                        tag(sys, 'Goto', 'e_T', 'Sum_eT', 700, 156);
const(sys, 'Prod_P', 20, 250, 110);                  tag(sys, 'From', 'e_T', 'Prod_P', 40, 290);
put(sys, 'Prod_P', 210, 262);                        tag(sys, 'Goto', 'u_P', 'Prod_P', 300, 265);
const(sys, 'Prod_Ki', 20, 350, 110);                 tag(sys, 'From', 'e_T', 'Prod_Ki', 40, 390);
put(sys, 'Prod_Ki', 210, 362);
put(sys, 'T_a_lim', 45, 460);                        tag(sys, 'From', 'T_a', 'Sum_aw', 40, 505);
put(sys, 'Sum_aw', 165, 472);                        const(sys, 'Prod_Kaw', 210, 430, 120);
put(sys, 'Prod_Kaw', 380, 440);
put(sys, 'Sum_dI', 480, 368);                        put(sys, 'Int_uI', 560, 358);
tag(sys, 'Goto', 'u_I', 'Int_uI', 660, 366);
tag(sys, 'From', 'T_s', 'UD_Ts', 20, 640);           put(sys, 'UD_Ts', 150, 635);
tag(sys, 'From', 'T_s', 'Sum_dTs', 150, 575);        put(sys, 'Sum_dTs', 270, 605);
const(sys, 'Prod_b', 270, 550, 300);                 put(sys, 'Prod_b', 610, 575);
put(sys, 'Sum_d', 720, 600);                         tag(sys, 'Goto', 'u_D', 'Sum_d', 800, 598);
put(sys, 'UD_d', 270, 705);                          const(sys, 'Prod_a', 270, 660, 300);
put(sys, 'Prod_a', 610, 680);
put(sys, 'T_s', 930, 35);                            tag(sys, 'Goto', 'T_s', 'T_s', 1010, 30);
put(sys, 'v', 930, 90);                              tag(sys, 'Goto', 'v', 'v', 1010, 85);
tag(sys, 'From', 'u_map', 'Sum_Ta', 880, 200);       tag(sys, 'From', 'u_P', 'Sum_Ta', 880, 260);
tag(sys, 'From', 'u_I', 'Sum_Ta', 880, 320);         tag(sys, 'From', 'u_D', 'Sum_Ta', 880, 380);
put(sys, 'Sum_Ta', 1050, 280, 36, 36);               tag(sys, 'Goto', 'T_a', 'Sum_Ta', 1130, 230);
put(sys, 'T_a', 1160, 291);
reroute(sys);
end

function layout_loop(sys)
set_font(sys);
put(sys, 'theta1', 20, 25);       tag(sys, 'Goto', 'theta1_true', 'theta1', 90, 20);
put(sys, 'v', 20, 75);            tag(sys, 'Goto', 'v_true', 'v', 90, 70);
tag(sys, 'From', 'theta1_true', 'Plant', 210, 17); tag(sys, 'From', 'T_a', 'Plant', 210, 57);
tag(sys, 'From', 'v_true', 'Plant', 210, 97);      put(sys, 'mu', 250, 141);
put(sys, 'Plant', 370, 10, 130, 160);
tag(sys, 'Goto', 'T_s_true', 'Plant', 545, 17);    tag(sys, 'Goto', 'a_y_true', 'Plant', 545, 57);
tag(sys, 'Goto', 'gamma_true', 'Plant', 545, 97);  tag(sys, 'Goto', 'theta2_dot_true', 'Plant', 545, 137);
in = {'T_s_true', 'theta1_true', 'theta2_dot_true', 'v_true', 'gamma_true', 'a_y_true'};
for i = 1:6, tag(sys, 'From', in{i}, 'Sensors', 720, 9 + 32 * (i - 1)); end
put(sys, 'Sensors', 860, 5, 170, 192);
tag(sys, 'Goto', 'T_s', 'Sensors', 1090, 9);       tag(sys, 'Goto', 'v', 'Sensors', 1090, 105);
tag(sys, 'Goto', 'a_y', 'Sensors', 1090, 169);
pc = get_param([sys '/Sensors'], 'PortConnectivity'); pos = get_param([sys '/Sensors'], 'PortHandles');
for i = 1:numel(pos.Outport)
    l = get_param(pos.Outport(i), 'Line'); d = get_param(l, 'DstBlockHandle');
    if strcmp(get_param(d(1), 'BlockType'), 'Terminator')
        q = get_param(pos.Outport(i), 'Position'); set_param(d(1), 'Position', [1100 q(2) - 8 1116 q(2) + 8], 'ShowName', 'off');
    end
end
tag(sys, 'From', 'T_s', 'MapPID', 20, 268);        tag(sys, 'From', 'v', 'MapPID', 20, 298);
tag(sys, 'From', 'a_y', 'MapPID', 20, 328);        tag(sys, 'From', 'T_a_lim', 'MapPID', 20, 358);
put(sys, 'MapPID', 170, 260, 130, 130);            tag(sys, 'Goto', 'T_a_cmd', 'MapPID', 350, 313);
tag(sys, 'From', 'T_a_cmd', 'Delay_ctrl', 480, 297); put(sys, 'Delay_ctrl', 610, 290, 40, 40);
tag(sys, 'From', 'T_a_max', 'Actuator', 580, 355);
put(sys, 'Actuator', 710, 285, 150, 110);          put(sys, 'Gain_act', 920, 290, 60, 40);
tag(sys, 'Goto', 'T_a', 'Gain_act', 1040, 298);    tag(sys, 'Goto', 'T_a_lim', 'Actuator', 920, 357);
tag(sys, 'From', 'v', 'AssistLimit', 20, 440);     put(sys, 'AssistLimit', 170, 425, 130, 54);
tag(sys, 'Goto', 'T_a_max', 'AssistLimit', 350, 440);
tag(sys, 'From', 'v_true', 'Reference_true', 20, 525); tag(sys, 'From', 'a_y_true', 'Reference_true', 20, 560);
put(sys, 'Reference_true', 170, 520, 130, 66);     tag(sys, 'Goto', 'T_d_ref', 'Reference_true', 350, 541);
tag(sys, 'From', 'T_s_true', 'Sum_eT_true', 480, 525); tag(sys, 'From', 'T_d_ref', 'Sum_eT_true', 480, 565);
put(sys, 'Sum_eT_true', 620, 535, 36, 40);         put(sys, 'e_T', 700, 548);
outs = {'T_s', 'T_s_true'; 'T_d_ref', 'T_d_ref'; 'T_a', 'T_a'; 'T_a_cmd', 'T_a_cmd'; ...
        'a_y', 'a_y_true'; 'T_s_meas', 'T_s'; 'a_y_meas', 'a_y'; 'v_meas', 'v'};
for i = 1:size(outs, 1)
    x = 810 + 210 * floor((i - 1) / 4); y = 450 + 40 * mod(i - 1, 4);
    tag(sys, 'From', outs{i, 2}, outs{i, 1}, x, y);
    put(sys, outs{i, 1}, x + 140, y + 5);
end
reroute(sys);
end

function set_font(sys)
b = find_system(sys, 'SearchDepth', 1, 'LookUnderMasks', 'all', 'Type', 'block');
for i = 1:numel(b)
    if ~strcmp(b{i}, sys), set_param(b{i}, 'FontSize', '14'); end
end
end

function put(sys, name, x, y, w, h)
blk = [sys '/' name]; p = get_param(blk, 'Position');
if nargin < 5, w = p(3) - p(1); h = p(4) - p(2); end
set_param(blk, 'Position', [x y x + w y + h]);
end

function tag(sys, type, name, peer, x, y)
% the Goto/From block of a tag that is wired to the block called peer
b = find_system(sys, 'SearchDepth', 1, 'LookUnderMasks', 'all', 'BlockType', type, 'GotoTag', name);
for i = 1:numel(b)
    pc = get_param(b{i}, 'PortConnectivity');
    if strcmp(type, 'From'), h = pc(1).DstBlock; else, h = pc(1).SrcBlock; end
    for k = 1:numel(h)
        if strcmp(get_param(h(k), 'Name'), peer)
            set_param(b{i}, 'Position', [x y x + 100 y + 24], 'ShowName', 'off');
            return
        end
    end
end
error('tag: no %s [%s] wired to %s in %s', type, name, peer, sys);
end

function const(sys, peer, x, y, w)
% the Constant block feeding the block called peer
b = find_system(sys, 'SearchDepth', 1, 'LookUnderMasks', 'all', 'BlockType', 'Constant');
for i = 1:numel(b)
    pc = get_param(b{i}, 'PortConnectivity');
    if strcmp(get_param(pc(1).DstBlock(1), 'Name'), peer)
        set_param(b{i}, 'Position', [x y x + w y + 30], 'ShowName', 'off');
        return
    end
end
error('const: nothing feeds %s', peer);
end

function reroute(sys)
% draw every connection again: the old segment points do not follow the moved blocks
b = find_system(sys, 'SearchDepth', 1, 'LookUnderMasks', 'all', 'Type', 'block');
b = setdiff(b, {sys}, 'stable');
pairs = zeros(0, 2);
for i = 1:numel(b)
    ph = get_param(b{i}, 'PortHandles');
    for k = 1:numel(ph.Inport)
        l = get_param(ph.Inport(k), 'Line');
        if l ~= -1, pairs(end+1, :) = [get_param(l, 'SrcPortHandle'), ph.Inport(k)]; end %#ok<AGROW>
    end
end
for i = 1:size(pairs, 1)
    l = get_param(pairs(i, 2), 'Line');
    if l ~= -1, delete_line(l); end
end
rest = find_system(sys, 'SearchDepth', 1, 'FindAll', 'on', 'LookUnderMasks', 'all', 'Type', 'line');
for i = 1:numel(rest)
    if ishandle(rest(i)), delete_line(rest(i)); end
end
for i = 1:size(pairs, 1)
    add_line(sys, pairs(i, 1), pairs(i, 2), 'autorouting', 'smart');
end
end

function simulink_run(modelDir)
% load_mappid is a script for the base workspace (it also clears its own modelDir)
evalin('base', sprintf('run(''%s'')', fullfile(modelDir, 'original', 'Controllers', 'MapPID', 'load_mappid.m')));
TC = make_cases('SSW'); S = TC(strcmp({TC.tag}, 'STEADY'));
mdl = 'Model_MapPID';
load_system(fullfile(modelDir, 'original', 'Controllers', 'MapPID', [mdl '.mdl']));
set_param(mdl, 'StopFcn', '');                            % only in memory: nothing is written to Result/
assignin('base', 'sc_theta1', [S.t S.theta1]);
assignin('base', 'sc_v', [S.t S.v]);
assignin('base', 'sc_mu', [S.t S.mu]);
in = Simulink.SimulationInput(mdl);
in = in.setModelParameter('StopTime', sprintf('%.15g', S.t(end)));
nv = sensor_noise_vars(99999); fn = fieldnames(nv);
for k = 1:numel(fn), in = in.setVariable(fn{k}, nv.(fn{k})); end
tic; so = sim(in); el = toc;
ts = so.get('log_e_T'); [tu, iu] = unique(ts.Time, 'last');
e = interp1(tu, squeeze(ts.Data(iu)), S.t, 'linear', 'extrap');
fprintf('Model_MapPID STEADY seed 99999: E_RMS %.4f N.m over t >= 2 s, %g s simulated in %.0f s\n', sqrt(mean(e(S.t >= 2).^2)), S.t(end), el);
close_system(mdl, 0);
Simulink.sdi.clear;
end

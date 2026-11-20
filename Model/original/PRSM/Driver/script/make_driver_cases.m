function D = make_driver_cases()
%MAKE_DRIVER_CASES The three scenes of plan C (Documents/Shared/KeHoach_NguoiLai.txt, D0(c) and D4) as separate short cases.
%
%   D = make_driver_cases()   struct array, 6 elements: scenes 'stair', 'pud' (of the case SLIP of make_cases('SSW')) and 'lane' (of the case
%                             WEAVE), each in two variants: 'orig' (mu as in the scoring case) and 'mu08' (mu = 0.8 all through, the control).
%
%   The scenes are CUT OUT of make_cases('SSW') at the times where chain() puts them (make_cases.m is not changed), so speed, a_y target, mu and
%   the windows are exactly those of the scoring cases. A scene starts on a straight line (a_y target 0, so T_h = 0), at the scene speed.
%   Fields of D(k): scene, variant, tag ('stair_orig' ...), t [s] (1 ms), v [m/s], mu, ayTarget [g], theta1_tgt [rad] (the angle of the rigid driver of
%   the scoring cases = steady angle on the dry road, equation of make_cases), Td_ref [N.m] (T_d,ref(v, a_y target), equation D2 with K_h = 0),
%   psi_tgt [rad], X_tgt, Y_tgt [m] (equation D3: the centre line of the road), win (windows of the scene, scene time).
%   The hand force of one hand set is T_h = Td_ref + K_h*theta1_tgt (hand_force.m).

scriptDir = fileparts(mfilename('fullpath'));
modelDir = fileparts(fileparts(fileparts(fileparts(scriptDir))));
addpath(fullfile(modelDir, 'shared')); setup_paths;
C = make_cases('SSW');
ref = jsondecode(fileread(fullfile(modelDir, 'shared', 'data', 'ref.json')));
g = 9.81;

% scene definitions: [case index, scene name, scene length, scene start]. The start is where chain() puts the scene: the end of the previous
% scene plus the gap 2 + max(4, 0.2*|speed change in km/h|) (see chain() in make_cases.m); checked below against the case itself.
SLIP = C(strcmp({C.tag}, 'SLIP')); WEAVE = C(strcmp({C.tag}, 'WEAVE'));
gap = @(vFrom, vTo) 2 + max(4, 0.2 * abs(vTo - vFrom));
offStair = 36.5 + gap(90, 60);                     % scene 'ramp' (36.5 s, ends at 90 km/h) comes first
offPud = offStair + 29.5 + gap(60, 80);
offLane = 23 + gap(95, 80);                         % scene 'ctr' (23 s, 95 km/h) comes first
def = {SLIP, 'stair', 29.5, offStair; SLIP, 'pud', 12, offPud; WEAVE, 'lane', 11, offLane};

D = struct('scene', {}, 'variant', {}, 'tag', {}, 't', {}, 'v', {}, 'mu', {}, 'ayTarget', {}, 'theta1_tgt', {}, 'Td_ref', {}, ...
    'psi_tgt', {}, 'X_tgt', {}, 'Y_tgt', {}, 'win', {});
for i = 1:size(def, 1)
    Cs = def{i, 1}; name = def{i, 2}; len = def{i, 3}; off = def{i, 4};
    in = Cs.t >= off - 1e-9 & Cs.t <= off + len + 1e-9;
    t = Cs.t(in) - off;
    assert(abs(t(end) - len) < 1e-6, 'scene %s: length %.3f s, expected %.3f s', name, t(end), len);
    % checks that the cut is at the scene start: a_y target 0, constant scene speed, scene first mu
    assert(abs(Cs.ayTarget(find(in, 1))) < 1e-6, 'scene %s: a_y target is not 0 at the cut', name);
    v = Cs.v(in); ay = Cs.ayTarget(in); mu = Cs.mu(in); th = Cs.theta1(in);
    switch name
        case 'stair', assert(abs(v(1) * 3.6 - 60) < 1e-6 && abs(mu(1) - 0.8) < 1e-9 && abs(min(mu) - 0.24) < 1e-9, 'stair cut is wrong');
        case 'pud',   assert(abs(v(1) * 3.6 - 80) < 1e-6 && abs(mu(1) - 0.8) < 1e-9, 'pud cut is wrong');
        case 'lane',  assert(abs(v(1) * 3.6 - 80) < 1e-6 && abs(mu(1) - 0.8) < 1e-9, 'lane cut is wrong');
    end
    assert(min(mu) < 0.8 - 1e-6, 'scene %s has no low-mu part (cut at the wrong place)', name);
    w = Cs.win(startsWith({Cs.win.label}, [name '_']));
    for j = 1:numel(w), w(j).t0 = w(j).t0 - off; w(j).t1 = w(j).t1 - off; end
    assert(~isempty(w) && all([w.t0] >= -1e-9) && all([w.t1] <= len + 1e-9), 'scene %s: windows are not inside the scene', name);
    % T_d,ref(v, a_y target): sign(a) * table(|a|, v) (make_cases.m / Reference.mdl)
    Td = sign(ay) .* interp2(ref.fine.ay_breakpoints_g(:)', ref.fine.v_breakpoints_kmh(:), ref.fine.table_Nm', min(abs(ay), ref.fine.ay_breakpoints_g(end)), min(max(v * 3.6, ref.fine.v_breakpoints_kmh(1)), ref.fine.v_breakpoints_kmh(end)), 'linear');
    % centre line (D3): course angle = int(a_y target / v)
    dt = t(2) - t(1);
    psi = cumtrapz(t, ay * g ./ v);
    X = cumtrapz(t, v .* cos(psi)); Y = cumtrapz(t, v .* sin(psi));
    for variant = {'orig', 'mu08'}
        k = numel(D) + 1;
        D(k).scene = name; D(k).variant = variant{1}; D(k).tag = [name '_' variant{1}];
        D(k).t = t; D(k).v = v; D(k).ayTarget = ay; D(k).theta1_tgt = th; D(k).Td_ref = Td;
        D(k).psi_tgt = psi; D(k).X_tgt = X; D(k).Y_tgt = Y; D(k).win = w;
        if strcmp(variant{1}, 'orig'), D(k).mu = mu; else, D(k).mu = 0.8 * ones(size(mu)); end
    end
end
end

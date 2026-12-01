function verify_pil_rt(files, port)
%VERIFY_PIL_RT  Check that the real-time mode computes the same numbers as the step-by-step mode: for each .mat of run_pil_rt, the
%   inputs the chip used tick by tick (input of PC step k_used) are sent again in the step-by-step mode, with T_a_lim formed as the
%   firmware forms it; the outputs must be equal bit for bit. Needs a run with no lost frame.
%
%   verify_pil_rt({'PIL_RT_MapPID_SLIP_main_s99999.mat'})
if nargin < 2, port = 'COM3'; end
pilDir = fileparts(fileparts(mfilename('fullpath')));
rtDir = fullfile(pilDir, 'results', 'rt');
addpath(fullfile(pilDir, 'matlab'), fullfile(pilDir, 'build'));
ids = struct('Map', 1, 'PID', 2, 'MapPID', 3);
out = fullfile(rtDir, 'PIL_RT_verify_s99999.csv');
if ischar(files), files = {files}; end
for i = 1:numel(files)
    D = load(fullfile(rtDir, files{i}));
    ctrl = D.row.Ctrl{1};
    tick = double(D.chip.tick);
    assert(isequal(tick(:).', 1:numel(tick)), '%s: frames missing, the sequence of inputs is not complete', files{i});
    ku = double(D.chip.k_used);
    n = numel(ku);
    u = D.pc.u(ku, :); x4 = double(D.pc.x4(ku));
    y = zeros(n, 1);
    pil_step('mode', 'pil', port); pil_step('begin', ids.(ctrl));
    t0 = tic; prev = single(0);
    for j = 1:n
        if D.satMode, u4 = double(prev + single(x4(j))); else, u4 = x4(j); end
        y(j) = pil_step('step', [u(j, 1:3) u4]);
        prev = single(y(j));
    end
    pil_step('end');
    d = abs(single(y) - D.chip.y);
    nd = sum(d ~= 0);
    fprintf('VERIFY %s: %d ticks, %d outputs differ, max |difference| %.3g N.m (%.0f s)\n', files{i}, n, nd, max(d), toc(t0));
    row = table(files(i), n, nd, double(max(d)), 'VariableNames', {'File', 'Ticks', 'Outputs_differ', 'MaxAbs_diff_Nm'});
    if isfile(out)
        old = readtable(out, 'Delimiter', ',');
        writetable([old(~strcmp(old.File, files{i}), :); row], out);
    else
        writetable(row, out);
    end
end
pil_serial('close');
disp('[VerifyPilRt] DONE');
end

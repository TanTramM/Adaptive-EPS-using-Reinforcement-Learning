% Board run of Model_<Ctrl>_PIL: 10 s closed loop per mode, cost per step. Scratch (PIL_SIM measurement).
pilDir = fullfile(fileparts(fileparts(mfilename('fullpath'))), 'PIL'); cd(pilDir); setup_pil;
repoDir = fileparts(pilDir); modelDir = fullfile(repoDir, 'Model');
tStop = 10; seed = 99999;
TC = make_cases(); S = TC(strcmp({TC.tag}, 'DRY'));
assignin('base', 'sc_theta1', [S.t S.theta1]); assignin('base', 'sc_v', [S.t S.v]); assignin('base', 'sc_mu', [S.t S.mu]);
nv = sensor_noise_vars(seed);
ctrls = {'Map', 'PID', 'MapPID'}; modes = {'sil_d', 'sil_s', 'pil'};
rows = {};
for ic = 1:3
    ctrl = ctrls{ic};
    evalin('base', sprintf('run(''%s'');', strrep(fullfile(modelDir, 'original', 'Controllers', ctrl, ['load_' lower(ctrl) '.m']), '\', '/')));
    mdl = build_pil_model(ctrl, true); load_system(mdl);
    Y = struct();
    for im = 1:3
        pil_step('mode', modes{im}, 'COM3');
        in = Simulink.SimulationInput(mdl);
        in = in.setModelParameter('StopTime', num2str(tStop));
        fn = fieldnames(nv); for k = 1:numel(fn), in = in.setVariable(fn{k}, nv.(fn{k})); end
        m0 = memory; tw = tic; sim(in); wall = toc(tw); m1 = memory;
        L = pil_step('log'); N = numel(L.T_a);
        Y.(modes{im}) = L.T_a;
        over = (L.tcall(end) - L.tcall(1)) / (N - 1) - mean(L.tin);
        rows(end + 1, :) = {ctrl, modes{im}, N, wall, 1e3 * wall / N, 1e6 * mean(L.tin), 1e6 * max(L.tin), 1e6 * over, ...
            mean(L.cycles), max(L.cycles), (m1.MemUsedMATLAB - m0.MemUsedMATLAB) / 1e6}; %#ok<SAGROW>
        fprintf('%-6s %-5s N=%d wall %.2fs  %.3f ms/step | in pil_step mean %.0f us max %.0f us | outside %.0f us | cyc mean %.0f max %.0f | dMem %.1f MB\n', ...
            ctrl, modes{im}, N, wall, 1e3 * wall / N, 1e6 * mean(L.tin), 1e6 * max(L.tin), 1e6 * over, mean(L.cycles), max(L.cycles), (m1.MemUsedMATLAB - m0.MemUsedMATLAB) / 1e6);
    end
    fprintf('   max|sil_d - sil_s| %.3g, max|sil_d - pil| %.3g, max|sil_s - pil| %.3g N.m\n', max(abs(Y.sil_d - Y.sil_s)), max(abs(Y.sil_d - Y.pil)), max(abs(Y.sil_s - Y.pil)));
    close_system(mdl, 0);
end
T = cell2table(rows, 'VariableNames', {'ctrl', 'mode', 'steps', 'wall_s', 'ms_per_step', 'in_call_mean_us', 'in_call_max_us', 'outside_us', 'cyc_mean', 'cyc_max', 'dMem_MB'});
writetable(T, fullfile(pilDir, 'results', 'PIL_bridge_cost_DRY10s_s99999.csv'));
pil_step('close');

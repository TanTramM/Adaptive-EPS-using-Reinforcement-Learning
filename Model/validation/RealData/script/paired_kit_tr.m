%PAIRED_KIT_TR Paired bootstrap over test segments of NRMSE(K) - NRMSE(TH) for the road feedback torque check (uses KIT_Tr_data_kit.mat from run_kit_tr).
%   Same segments are drawn for both models, so the difference is not blurred by the spread between segments. Seed 1, 2000 draws.
outDir = fullfile(fileparts(fileparts(fileparts(fileparts(fileparts(mfilename('fullpath')))))), 'Result', 'Verification', 'RealData');
S = load(fullfile(outDir, 'KIT_Tr_data_kit.mat')); D = S.D; th = S.th; kk = S.kk; ll = S.ll; Caf = S.Caf; Fzf = S.Fzf;
g = @(af, mu) max(0, 1 - Caf * abs(tan(af)) ./ (3 * mu * Fzf));
te = D(:,3) == 0 & D(:,4) == 0;      % asphalt test files (cobble is 9 s, one segment)
for inp = 1:2
    if inp == 1, Fy = D(:,7); af = D(:,8); else, Fy = D(:,9); af = D(:,10); end
    pTH = Fy .* (th(1) + th(2) * g(af, D(:,5))); pK = kk * Fy; pL = Fy .* (ll(1) - ll(2) * abs(tan(af))); Mw = D(:,6);
    sg = unique(D(te, 1)); rs = RandStream('mt19937ar', 'Seed', 1); dKT = zeros(2000, 1); dLT = zeros(2000, 1);
    for b = 1:2000
        pick = sg(randi(rs, numel(sg), numel(sg), 1)); sse = zeros(3, 1); den = 0;
        for u = 1:numel(pick)
            i = D(:,1) == pick(u) & te; sse = sse + [sum((pTH(i)-Mw(i)).^2); sum((pK(i)-Mw(i)).^2); sum((pL(i)-Mw(i)).^2)]; den = den + sum(Mw(i).^2);
        end
        n = sqrt(sse / den) * 100; dKT(b) = n(2) - n(1); dLT(b) = n(3) - n(1);
    end
    fprintf('input T%d, asphalt test: NRMSE(K) - NRMSE(TH) = %.1f points, 95%% interval [%.1f, %.1f]; NRMSE(L) - NRMSE(TH) = %.1f [%.1f, %.1f]; segments %d\n', ...
        inp - 1, median(dKT), prctile(dKT, 2.5), prctile(dKT, 97.5), median(dLT), prctile(dLT, 2.5), prctile(dLT, 97.5), numel(sg));
end

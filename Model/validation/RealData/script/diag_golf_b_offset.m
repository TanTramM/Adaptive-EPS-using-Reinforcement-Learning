% Read-only diagnostic: a_y = a*(v r) + b inside the way-B mask, per file (is the slope below 1 caused by a zero offset?).
function diag_golf_b_offset(repoDir)
%   Run:  diag_golf_b_offset(repoDir) with setup_paths and this folder on the path. Output printed; copy in GolfB_channels.txt.
files = {'Dr001_2022-03-08_62A_M7A.mat', 'Dr002_2022-03-08_M6A.mat', 'Dr003_2022-05-09_M6A.mat', 'Dr002_2022-03-08_62A_M7A.mat', 'Dr003_2022-05-09_62A_M7A.mat'};
g = 9.81; V = [20 100] / 3.6;
for f = 1:numel(files)
    s = load_jkk(files{f}, [], 'vcut', V(1), 'fc', 0); X = [];
    for i = 1:numel(s)
        q = s(i); m = q.ok & q.v >= V(1) & q.v <= V(2) & abs(q.vr) <= 0.4 * g; m(1:q.warm-1) = false;
        X = [X; q.ay(m), q.vr(m)]; %#ok<AGROW>
    end
    ay = X(:,1); vr = X(:,2); t = abs(vr) >= 0.1 * g;
    A = polyfit(vr(t), ay(t), 1); B = polyfit(vr, ay, 1);
    L = t & vr > 0; R = t & vr < 0;
    fprintf('%-30s | 0.1-0.4 g: ay = %.3f vr %+.3f | all: ay = %.3f vr %+.3f | left n %5d slope0 %.3f | right n %5d slope0 %.3f\n', files{f}, A(1), A(2), B(1), B(2), ...
        nnz(L), sum(ay(L).*vr(L))/sum(vr(L).^2), nnz(R), sum(ay(R).*vr(R))/sum(vr(R).^2));
end
end

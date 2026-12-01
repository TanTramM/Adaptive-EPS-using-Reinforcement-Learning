function rt_pace(t)
%RT_PACE  Software pacer: returns only when t seconds of wall clock have passed since the call with t = 0. No driver needed.
%   Called once per control period from a MATLAB Function block (coder.extrinsic). Busy-waits, so one CPU core stays loaded.
%   If the simulation is already late it returns at once and the loop catches up.
% Plan: PIL/docs/KeHoach_PIL.md section 11.0c, test G0.
persistent t0
if t == 0 || isempty(t0)
    t0 = tic;
    return;
end
while toc(t0) < t
end
end

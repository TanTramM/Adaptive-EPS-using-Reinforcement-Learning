# -*- coding: utf-8 -*-
"""Deviation of Map from T_ref in 1 s windows after the end of each STEADY hold ramp, and its decay towards the static value of section 3.2.

Input : Result/Controllers/Map/Cases_ssw/Map_STEADY_sig_s99999.csv  (columns t, theta1_rad, v_mps, mu, a_y_target_g, T_s, T_d_ref, e_T, T_a, a_y)
        Result/Controllers/Map/Design/Map_calibration_points.csv, Model/shared/data/map.json  (to rebuild the slope-limited map of (3.3))
Output: Result/Compare/Friction/Map_STEADY_decay.csv  and a printed summary (used by section 4.5 of the thesis, PhanBien_LuanVan.md item A2).
Run   : C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/make_friction_decay.py

The signed deviation is 100 mean(e_T)/mean|T_ref| x sign(T_ref) in the windows [0,1), [1,2), [2,3), [3,4) s after theta1 stops moving. The static value is the
solution of T_s + M(v, T_s) = T_r (3.7) with the map rebuilt by (3.3) from the calibration points of the design (the values 29.47, 8.81, 19.85 and 4.73 % of
section 5.2 are reproduced as a check). The excess over the static value is fitted by an exponential: tau = -1 s / ln(ratio of consecutive windows).
"""
import json
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIG = os.path.join(ROOT, 'Result', 'Controllers', 'Map', 'Cases_ssw', 'Map_STEADY_sig_s99999.csv')
CAL = os.path.join(ROOT, 'Result', 'Controllers', 'Map', 'Design', 'Map_calibration_points.csv')
MAPJ = os.path.join(ROOT, 'Model', 'shared', 'data', 'map.json')
OUT = os.path.join(ROOT, 'Result', 'Compare', 'Friction', 'Map_STEADY_decay.csv')

d = pd.read_csv(SIG)
t = d.t.values
th = d.theta1_rad.values
moving = np.r_[False, np.abs(np.diff(th)) / 0.01 > 1e-4]
segs = []
i = 0
n = len(t)
while i < n:
    if not moving[i] and abs(th[i]) > 0.02:
        j = i
        while j < n and not moving[j]:
            j += 1
        if t[j - 1] - t[i] > 2.5:
            segs.append((i, j - 1))
        i = j
    else:
        i += 1

cfg = json.load(open(MAPJ, encoding='utf-8'))['design']
K, Ts0 = cfg['Kmax'], cfg['Ts0']
P = pd.read_csv(CAL)


def static_error(vkmh, ay_g):
    """Static deviation [%] of Map from (3.7) with the slope-limited map (3.3); also the slope of the map there."""
    Q = P[np.isclose(P.v_kmh, vkmh)].sort_values('Ts_cal_Nm')
    ts, ta, ay = Q.Ts_cal_Nm.values, Q.Ta_cal_Nm.values, Q.ay_g.values
    Mb = [0.0]
    prev = Ts0
    for k in range(len(ts)):
        Mb.append(max(0.0, min(ta[k], Mb[-1] + K * (ts[k] - prev))))
        prev = ts[k]
    xs, ys = np.r_[0, Ts0, ts], np.r_[0, 0, Mb[1:]]
    i0 = int(np.argmin(abs(ay - ay_g)))
    Tr, Tref = ts[i0] + ta[i0], ts[i0]
    T = np.linspace(0, 6, 60001)
    Teq = T[int(np.argmin(abs(T + np.interp(T, xs, ys) - Tr)))]
    slope = (np.interp(Teq + 0.01, xs, ys) - np.interp(Teq - 0.01, xs, ys)) / 0.02
    return 100 * (Teq - Tref) / Tref, slope, Teq, ts[-1]


rows = []
for (i, j) in segs:
    ts0 = t[i]
    v = d.v_mps[i] * 3.6
    ay_end = d.a_y[j - 100:j].mean() / 9.81
    # nearest table level: the case sets a_y_target_g, use it
    ay_lvl = abs(d.a_y_target_g[j - 100:j].mean())
    vround = int(round(v))
    try:
        st, slope, teq, tlast = static_error(vround, ay_lvl) if vround % 5 == 0 else (np.nan, np.nan, np.nan, np.nan)
    except Exception:
        st, slope, teq, tlast = (np.nan, np.nan, np.nan, np.nan)
    sgn = np.sign(d.T_d_ref[j - 100:j].mean())
    row = {'t_start_s': ts0, 'v_kmh': v, 'ay_target_g': d.a_y_target_g[j - 100:j].mean(), 'Tref_end_Nm': abs(d.T_d_ref[j - 100:j].mean()),
           'static_pct': st * 1.0, 'map_slope_at_static': slope, 'Ts_static_Nm': teq, 'last_table_Ts_Nm': tlast}
    for k, (a, b) in enumerate([(0, 1), (1, 2), (2, 3), (3, 4)]):
        m = (t >= ts0 + a) & (t < ts0 + b) & (np.arange(n) <= j)
        row['dev_%d_%d_pct' % (a, b)] = 100 * d.e_T[m].mean() / np.abs(d.T_d_ref[m]).mean() * sgn
    rows.append(row)

R = pd.DataFrame(rows)
# the static value of section 5.2 is for the magnitude of the level; the sign of the deviation follows T_ref, so compare |.|
R['static_pct'] = R.static_pct.abs()
os.makedirs(os.path.dirname(OUT), exist_ok=True)
R.to_csv(OUT, index=False, float_format='%.4f')
pd.set_option('display.width', 220)
pd.set_option('display.max_columns', 30)
print(R.round(2).to_string(index=False))

print('\nExcess over the static value and decay per second (large-deviation windows):')
for _, r in R.iterrows():
    if r.static_pct is None or np.isnan(r.static_pct) or r.static_pct < 4:
        continue
    ex = [r['dev_%d_%d_pct' % ab] - r.static_pct for ab in [(0, 1), (1, 2), (2, 3), (3, 4)]]
    ratio = [ex[k + 1] / ex[k] for k in range(3)]
    tau = [(-1.0 / np.log(x)) if x > 0 else np.nan for x in ratio]
    print('v %.0f km/h, a_y %.3f g: static %.2f %%, excess %s, ratio %s, tau [s] %s' % (
        r.v_kmh, r.ay_target_g, r.static_pct, np.round(ex, 2), np.round(ratio, 2), np.round(tau, 2)))

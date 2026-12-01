"""Print every number of thesis section 5.2 from the result files in PIL/results/rt_ecu (real-time runs of the ECU mode) and
PIL/results/sweep (loop delay in MIL). Run from the repository root: python -I -X utf8 tools/make_tables_thesis_pil_ecu.py"""
import pandas as pd, numpy as np, scipy.io as sio

R = 'PIL/results/rt_ecu/'
s = pd.read_csv(R + 'PIL_RT_summary_s99999.csv')
v = pd.read_csv(R + 'PIL_RT_vs_MIL_s99999.csv')
q = pd.read_csv(R + 'PIL_RT_same_input_s99999.csv')
sil = pd.read_csv(R + 'PIL_ecu_sil_error.csv')
C, K = ['Map', 'PID', 'MapPID'], ['STEADY', 'SLIP', 'WEAVE']
m = s[s.Tag == 'main']
assert len(m) == 9 and len(s) == 15

print('== table timing (9 main runs, per controller)')
for c in C:
    x = m[m.Ctrl == c]
    print(f"{c}: ctrl mean {x.Ctrl_mean_us.mean():.1f} max {x.Ctrl_max_us.max():.1f} | resp max {x.Response_max_us.max():.1f} | "
          f"perdev max {x.PeriodDev_max_us.max():.2f} | cpu {x.CpuLoad_pct.mean():.1f} | D_T mean {x.DelayT_mean_ms.min():.2f}-{x.DelayT_mean_ms.max():.2f} "
          f"max {x.DelayT_max_ms.max():.0f} | D_E mean {x.DelayE_mean_ms.min():.2f}-{x.DelayE_mean_ms.max():.2f} max {x.DelayE_max_ms.max():.0f} | "
          f"late>1ms {x.PcLate_over1ms.sum()} of {x.PcSteps_scored.sum()} | late max {x.PcLate_max_ms.max():.2f}")
for n, x in [('main', m), ('all15', s)]:
    print(f"{n}: ticks {x.Chip_ticks.sum()} miss {x.Chip_deadline_miss.sum()} lost {x.Frames_lost.sum()} txdrop {x.Chip_tx_drop.sum()} "
          f"rxbad {x.Chip_rx_bad.sum()} pcbad {x.PC_bad_frames.sum()} | ts frames {x.Chip_ts_frames.sum()} esc {x.Chip_esc_frames.sum()} | "
          f"wall {x.Wall_first_to_last_s.min():.3f}-{x.Wall_first_to_last_s.max():.3f} | ppm {x.ChipVsPcClock_ppm.min():.1f}..{x.ChipVsPcClock_ppm.max():.1f} | "
          f"stale ts {x.Stale_ts_scored.sum()} esc {x.Stale_esc_scored.sum()} | reuse {x.Chip_reuse_pct.min():.1f}-{x.Chip_reuse_pct.max():.1f} "
          f"unused {x.Input_unused_pct.min():.1f}-{x.Input_unused_pct.max():.1f} | PC limit steps {x.PC_limit_steps.sum()} | "
          f"late>1ms {x.PcLate_over1ms.sum()}/{x.PcSteps_scored.sum()} max {x.PcLate_max_ms.max():.2f} | attempts {x.Attempt.sum()} | "
          f"cpu pc {x.PcCpuBefore_pct.min():.0f}-{x.PcCpuAfter_pct.max():.0f} | D_T max {x.DelayT_max_ms.max():.0f}")
    for col in ['Part_total_ms', 'Part_link_ms', 'Part_waitchip_ms', 'Part_chiprun_ms', 'Part_pcwait_ms', 'DelayT_mean_ms', 'DelayE_mean_ms']:
        print(f"   {col} {x[col].min():.3f}..{x[col].max():.3f} mean {x[col].mean():.3f}")

print('== table same input (chip single vs PC double on the samples the chip used; all 15 runs)')
for c in C:
    x, y = q[q.Ctrl == c], q[(q.Ctrl == c) & (q.Tag == 'main')]
    print(f"{c}: ticks {x.Ticks.sum()} limited {x.Limited_ticks.sum()} | max diff {x.MaxAbs_diff_double_Nm.max():.2e} | rms {x.RMS_diff_double_Nm.max():.2e} "
          f"| max|Ta| {x.MaxAbs_Ta_Nm.max():.1f} | <1mNm min {x.Below_1mNm_pct.min():.2f} % | ratio {100 * x.MaxAbs_diff_double_Nm.max() / x.MaxAbs_Ta_Nm.max():.4f} %")
    z = sil[sil.Ctrl == c]
    print(f"   open loop on MIL inputs: single {z.MaxErr_ecu_single_Nm.max():.2e} double {z.MaxErr_ecu_double_Nm.max():.2e}")
print('ticks all', q.Ticks.sum(), 'tamax err', sil.Tamax_err_single_Nm.max(), sil.Tamax_err_double_Nm.max())

print('== tables closed loop (main): case | ctrl | D_T | E_MIL E_RT dMIL dMILd | S_MIL S_RT dMIL dMILd')
for ca in K:
    for c in C:
        r = v[(v.Tag == 'main') & (v.Ctrl == c) & (v.Case == ca)].iloc[0]
        print(f"{ca} | {c} | {r.DelayT_mean_ms:.2f} | {r.E_MIL:.4f} | {r.E_RT:.4f} | {r.dE_RT_MIL_pct:+.2f} | {r.dE_RT_MILdelay_pct:+.2f} || "
              f"{r.S_MIL:.3f} | {r.S_RT:.3f} | {r.dS_RT_MIL_pct:+.1f} | {r.dS_RT_MILdelay_pct:+.1f}")
for n, x in [('main', v[v.Tag == 'main']), ('all15', v)]:
    for a in ['dE_RT_MIL_pct', 'dS_RT_MIL_pct', 'dE_RT_MILdelay_pct', 'dS_RT_MILdelay_pct', 'dE_MILdelay_MIL_pct']:
        print(f"{n} {a} {x[a].min():+.3f}..{x[a].max():+.3f}")
    print(n, 'rms dTa MIL', x.RMS_dTa_RT_MIL.min(), x.RMS_dTa_RT_MIL.max(), '-> delay', x.RMS_dTa_RT_MILdelay.min(), x.RMS_dTa_RT_MILdelay.max())
print('== ranking in each case (E and S): MIL | RT main/rep2/rep3')
for ca in K:
    for met in ['E', 'S']:
        out = []
        for tag in ['main', 'rep2', 'rep3']:
            x = v[(v.Case == ca) & (v.Tag == tag)]
            if len(x) == 0:
                continue
            if tag == 'main':
                o = x.sort_values(f'{met}_MIL'); out.append('MIL ' + '<'.join(o.Ctrl) + str([round(a, 4) for a in o[f'{met}_MIL']]))
                o = x.sort_values(f'{met}_MILdelay'); out.append('MILd ' + '<'.join(o.Ctrl))
            o = x.sort_values(f'{met}_RT'); out.append(tag + ' ' + '<'.join(o.Ctrl) + str([round(a, 4) for a in o[f'{met}_RT']]))
        print(ca, met, ' | '.join(out))
print('== SLIP repeats')
for c in C:
    x = v[(v.Ctrl == c) & (v.Case == 'SLIP')].sort_values('Tag')
    print(c, 'E', x.E_RT.round(5).tolist(), f"spread {100 * (x.E_RT.max() / x.E_RT.min() - 1):.2f} %", 'S', x.S_RT.round(5).tolist(),
          f"spread {100 * (x.S_RT.max() / x.S_RT.min() - 1):.2f} %", 'D', x.DelayT_mean_ms.round(2).tolist())

print('== share of PC steps in which the chip tick did not advance by exactly one, against dS of RT vs MIL with delay')
a, b = [], []
for _, r in v.iterrows():
    D = sio.loadmat(R + f'PIL_RT_{r.Ctrl}_{r.Case}_{r.Tag}_s99999.mat', squeeze_me=True, struct_as_record=False)
    d = np.diff(D['pc'].tick_used.astype(np.int64)[2000:])
    a.append(100 * np.mean(d != 1)); b.append(r.dS_RT_MILdelay_pct)
print('share %.1f..%.1f %%, correlation with dS %.2f' % (min(a), max(a), np.corrcoef(a, b)[0, 1]))
for _, r, sh in zip(range(len(v)), v.itertuples(), a):
    print(f"   {r.Ctrl} {r.Case} {r.Tag}: share {sh:.1f} dS {r.dS_RT_MILdelay_pct:+.2f} dE {r.dE_RT_MILdelay_pct:+.2f}")

A = pd.read_csv('PIL/results/sweep/PIL_sweep_change_s99999.csv')
print('== delay table (MIL): max over the three cases of dE | dS')
for d in [1, 2, 3, 5, 10]:
    row = [str(d)]
    for c in C:
        x = A[(A.Ctrl == c) & (A.Tag == f'dact{d}')]; assert len(x) == 3
        row += ['%.1f' % x.dE_pct.max(), '%.1f' % x.dS_pct.max()]
    print(' | '.join(row))

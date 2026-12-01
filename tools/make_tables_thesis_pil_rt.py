"""Print the numbers of the real-time tables and text of thesis section 5.2 (5.2.5, 5.2.6) from the result files in PIL/results/rt and
PIL/results/sweep. Run from the repository root: python -I -X utf8 tools/make_tables_thesis_pil_rt.py"""
import pandas as pd, numpy as np, json, os
R='PIL/results/'
s=pd.read_csv(R+'rt/PIL_RT_summary_s99999.csv')
v=pd.read_csv(R+'rt/PIL_RT_vs_MIL_s99999.csv')
m=s[s.Tag=='main']
print('== table timing (main, 3 cases per controller)')
for c in ['Map','PID','MapPID']:
    x=m[m.Ctrl==c]
    print(c,'ctrl mean %.2f max %.2f | resp max %.2f | perdev max %.2f | cpu %.2f | D mean %.2f-%.2f | D max %d | late>1ms %d of %d | late max %.2f | reuse %.2f-%.2f'%(x.Ctrl_mean_us.mean(),x.Ctrl_max_us.max(),x.Response_max_us.max(),x.PeriodDev_max_us.max(),x.CpuLoad_pct.mean(),x.Delay_mean_ms.min(),x.Delay_mean_ms.max(),x.Delay_max_ms.max(),x.PcLate_over1ms.sum(),(x.PC_steps-2000).sum(),x.PcLate_max_ms.max(),x.Chip_reuse_pct.min(),x.Chip_reuse_pct.max()))
print('main ticks',m.Chip_ticks.sum(),'miss',m.Chip_deadline_miss.sum(),'lost',m.Frames_lost.sum(),'ppm',m.ChipVsPcClock_ppm.min(),m.ChipVsPcClock_ppm.max(),'wall',m.Wall_first_to_last_s.min(),m.Wall_first_to_last_s.max())
print('all ticks',s.Chip_ticks.sum(),'miss',s.Chip_deadline_miss.sum(),'lost',s.Frames_lost.sum())
print('== table closed loop (main)')
for ca in ['STEADY','SLIP','WEAVE']:
    for c in ['Map','PID','MapPID']:
        r=v[(v.Tag=='main')&(v.Ctrl==c)&(v.Case==ca)].iloc[0]
        print('%s | %s | %.2f | %.4f | %.4f | %+.2f | %+.2f | %.4f | %.4f | %+.2f | %+.2f'%(ca,c,r.Delay_mean_ms,r.E_MIL,r.E_RT,r.dE_RT_MIL_pct,r.dE_RT_MILseq_pct,r.S_MIL,r.S_RT,r.dS_RT_MIL_pct,r.dS_RT_MILseq_pct))
for name,x in [('main',v[v.Tag=='main']),('all',v)]:
    print(name,'RT-MIL E %.3f..%.3f S %.3f..%.3f | RT-seq E %.3f..%.3f S %.3f..%.3f | RT-MILmeanD E %.3f..%.3f S %.3f..%.3f'%(x.dE_RT_MIL_pct.min(),x.dE_RT_MIL_pct.max(),x.dS_RT_MIL_pct.min(),x.dS_RT_MIL_pct.max(),x.dE_RT_MILseq_pct.min(),x.dE_RT_MILseq_pct.max(),x.dS_RT_MILseq_pct.min(),x.dS_RT_MILseq_pct.max(),x.dE_RT_MILdelay_pct.min(),x.dE_RT_MILdelay_pct.max(),x.dS_RT_MILdelay_pct.min(),x.dS_RT_MILdelay_pct.max()))
print('== SLIP repeats'); 
for c in ['Map','PID','MapPID']:
    x=v[(v.Ctrl==c)&(v.Case=='SLIP')&(v.SatMode==1)]
    print(c,'E',x.E_RT.round(5).tolist(),'spread %.2f%%'%(100*(x.E_RT.max()/x.E_RT.min()-1)),'S',x.S_RT.round(5).tolist(),'spread %.2f%%'%(100*(x.S_RT.max()/x.S_RT.min()-1)),'D',x.Delay_mean_ms.round(2).tolist())
print(v[v.SatMode==0][['Ctrl','Delay_mean_ms','dE_RT_MIL_pct','dS_RT_MIL_pct','dE_RT_MILseq_pct','dS_RT_MILseq_pct']])
base=pd.concat([pd.read_csv(R+f'ssw_mil/{c}_metrics_s99999.csv').assign(Ctrl=c) for c in ['Map','PID','MapPID']]); base=base[base.Window=='whole case']
mm=v[v.Tag=='main'].merge(base,on=['Ctrl','Case'])
print('ode3 MIL vs published: E max %.3f%% S max %.3f%%'%((100*(mm.E_MIL/mm.RMS_eT_Nm-1)).abs().max(),(100*(mm.S_MIL/mm.S_Nm-1)).abs().max()))
A=pd.read_csv(R+'sweep/PIL_sweep_change_s99999.csv')
print('== delay table: max over the three cases of dE | dS')
for d in [1,2,3,5,10]:
    row=[str(d)]
    for c in ['Map','PID','MapPID']:
        x=A[(A.Ctrl==c)&(A.Tag==f'dact{d}')]; assert len(x)==3
        row+=['%.1f'%x.dE_pct.max(),'%.1f'%x.dS_pct.max()]
    print(' | '.join(row), ' min dE %.2f dS %.2f'%(A[A.Tag==f'dact{d}'].dE_pct.min(),A[A.Tag==f'dact{d}'].dS_pct.min()))
print('== other factors: min..max over three cases')
for t in ['fm50','fm25','gain0.8','gain1.2','can20','can50','can100']:
    row=[t]
    for c in ['Map','PID','MapPID']:
        x=A[(A.Ctrl==c)&(A.Tag==t)]; row.append('%s E %+.1f..%+.1f S %+.1f..%+.1f'%(c,x.dE_pct.min(),x.dE_pct.max(),x.dS_pct.min(),x.dS_pct.max()))
    print(' | '.join(row))
ver=pd.read_csv(R+'rt/PIL_RT_verify_s99999.csv'); print(ver, ver.Ticks.sum())
ref=json.load(open('Model/shared/data/ref.json',encoding='utf-8'))['Ta_max']; print('Ta_max(45)',np.interp(45,ref['v_kmh'],ref['Ta_max_Nm']))

"""Sinh dòng Bảng 4.8 và Bảng 4.9 (độ nhạy theo giả thiết mô hình) cho chương 4 bản tiếng Việt.

Nguồn (chạy bằng Model/shared/Sim/script/run_review_checks.m):
  Result/Compare/Review/R4/R4_CALIB_c.csv      CALIB, c = 30, 300, 1000 s/rad, seed 99990-99994
  Result/Compare/Review/R3/R3_delay_CALIB_s99990.csv   CALIB, trễ lệnh 0-10 ms, seed 99990
  Result/Compare/Review/R4/R4_summary.csv       STEADY, SLIP, WEAVE, c = 300, 1000, seed 99995-99999
  Result/Compare/Review/R5/R5_summary.csv       STEADY, SLIP, WEAVE, trần phẳng 40 N·m (R5a), bỏ độ lõm 20-25 km/h (R5b)
Dòng danh định (c = 100, trần theo bảng) lấy từ Bảng 4.3, 4.5, 4.6 của luận văn nên không in ở đây.

Chạy: C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/make_table_ch4_sensitivity.py
"""
import csv
import os
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REV = os.path.join(ROOT, 'Result', 'Compare', 'Review')
CTRLS = ['Map', 'PID', 'MapPID']


def read(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def f3(x):
    """Ba chữ số có nghĩa kiểu bảng luận văn."""
    x = float(x)
    if abs(x) >= 10:
        return f'{x:.1f}'
    if abs(x) >= 1:
        return f'{x:.2f}'
    return f'{x:.3f}'


def sgn(x, nd=1):
    x = float(x)
    s = f'{abs(x):.{nd}f}'
    return ('+' if x >= 0 else '−') + s


def table_48():
    rows = read(os.path.join(REV, 'R4', 'R4_CALIB_c.csv'))
    print('Bảng 4.8 (CALIB): c, R trung bình 5 seed; e_rel,max lớn nhất trên 5 seed')
    for c in ['30', '300', '1000']:
        cells = []
        for k in CTRLS:
            g = [r for r in rows if r['ctrl'] == k and r['c'] == c]
            assert len(g) == 5, (k, c, len(g))
            assert all(r['finite'] == '1' for r in g)
            R = statistics.mean(float(r['R']) for r in g)
            e = max(float(r['erel']) for r in g)
            cells.append(f'{f3(R)}; {f3(e)}')
        print(f'$c={c}$ s/rad | $\\bar{{R}}$; $e_{{rel,max}}$ (%) | ' + ' | '.join(cells))
    d = read(os.path.join(REV, 'R3', 'R3_delay_CALIB_s99990.csv'))
    base = {k: [r for r in d if r['ctrl'] == k and r['delay_ms'] == '0'][0] for k in CTRLS}
    for ms in ['3', '6', '10']:
        cells = []
        for k in CTRLS:
            r = [x for x in d if x['ctrl'] == k and x['delay_ms'] == ms][0]
            rho = float(r['R']) / float(base[k]['R'])
            sr = float(r['S']) / float(base[k]['S'])
            cells.append(f'{rho:.2f}; {sr:.2f}')
        print(f'Trễ {ms} ms | $\\rho_{{delay}}$; $S/S_0$ | ' + ' | '.join(cells))
    print('Khoảng S MapPID so PID theo trễ (seed 99990):')
    for ms in ['0', '2', '3', '4', '6', '8', '10']:
        sp = float([x for x in d if x['ctrl'] == 'PID' and x['delay_ms'] == ms][0]['S'])
        sm = float([x for x in d if x['ctrl'] == 'MapPID' and x['delay_ms'] == ms][0]['S'])
        print(f'  {ms} ms: {100 * (sm / sp - 1):+.1f} %')


def table_49():
    print('Bảng 4.9 (ba kịch bản): E_RMS trung bình 5 seed, N·m; Δ MapPID so PID (%), số seed MapPID thấp hơn')
    names = {'c300': '$c=300$ s/rad', 'c1000': '$c=1000$ s/rad',
             'R5a': 'Trần phẳng 40 N·m', 'R5b': 'Bỏ độ lõm 20–25 km/h'}
    for src, variants in [('R4', ['c300', 'c1000']), ('R5', ['R5a', 'R5b'])]:
        rows = read(os.path.join(REV, src, f'{src}_summary.csv'))
        for v in variants:
            for case in ['STEADY', 'SLIP', 'WEAVE']:
                r = [x for x in rows if x['variant'] == v and x['case'] == case][0]
                print(f"{names[v]} | {case} | {float(r['ERMS_Map']):.3f} | {float(r['ERMS_PID']):.3f} | "
                      f"{float(r['ERMS_MapPID']):.3f} | {sgn(r['dERMS_MapPID_vs_PID_pct'])} "
                      f"({r['seeds_MapPID_lower']}/5)   [dS {sgn(r['dS_MapPID_vs_PID_pct'])} %, "
                      f"Map/MapPID {float(r['ratio_Map_over_MapPID']):.1f}]")


if __name__ == '__main__':
    table_48()
    print()
    table_49()

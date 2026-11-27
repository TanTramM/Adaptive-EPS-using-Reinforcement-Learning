# -*- coding: utf-8 -*-
"""Write Appendices A and B of the six-chapter thesis (v3) to Documents/Thesis/draft/v3/appA.txt and appB.txt.

The two tables are taken from the tables of the earlier version (Documents/Thesis/draft/v2/luanvan_v1.txt), exactly as tools/build_thesis_v2.py did
(68 CALIB windows grouped per speed block; E_RMS of the 17 parameter variants at seed 99999); only the wording and the section, figure and table
numbers follow the v3 layout (section 4.2.1 for CALIB, 4.3 and Table 4.5 for the three scenarios, section 4.8 and Figure 4.11 for the variants).
Appendix C is a hand-written file (draft/v3/appC.txt).
Run: C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/make_thesis_v3_appendix.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2 = os.path.join(ROOT, 'Documents', 'Thesis', 'draft', 'v2')
V3 = os.path.join(ROOT, 'Documents', 'Thesis', 'draft', 'v3')

old = open(os.path.join(V2, 'luanvan_v1.txt'), encoding='utf-8').read().split('\n')
iA = next(i for i, l in enumerate(old) if l.startswith('PHỤ LỤC A.'))
iB = next(i for i, l in enumerate(old) if l.startswith('PHỤ LỤC B.'))

# ---- Appendix A: the 68 CALIB windows grouped per speed block
rows = []
for l in old[iA:iB]:
    p = [x.strip() for x in l.split(' | ')]
    if len(p) == 4 and re.match(r'^(trans|static|sine|mu)_', p[0]):
        rows.append((p[0], float(p[1]), float(p[2]), p[3]))
assert len(rows) == 68, len(rows)
blocks = {}
for name, a, b, g in rows:
    m = re.search(r'_v(\d+)', name)
    v = int(m.group(1)) if m else 60
    blocks.setdefault(v, []).append((name, a, b, g))
tab = ['Khối vận tốc (km/h) | Từ (s) | Đến (s) | Mức giữ cua (g) | Đoạn sin (chu kỳ 2 s, 1 s) | Số cửa sổ']
for v in sorted(blocks):
    w = blocks[v]
    lev = sorted({re.search(r'apos(0p\d+)g', n).group(1).replace('p', '.') for n, _, _, _ in w if 'apos' in n})
    has_sin = any(n.startswith('sine') for n, _, _, _ in w)
    extra = ' (kèm đổi hệ số bám)' if any(n.startswith('mu_') for n, _, _, _ in w) else ''
    tab.append('%d | %g | %g | %s | %s | %d%s' % (v, min(x[1] for x in w), max(x[2] for x in w), ', '.join(lev), 'có' if has_sin else 'không', len(w), extra))
A = ['PHỤ LỤC A. CỬA SỔ CHẤM ĐIỂM', '', 'A.1. Các khối của CALIB', '',
     'Kịch bản CALIB (mục 4.2.1) có 68 cửa sổ chấm điểm, nằm trong chín khối vận tốc. Bảng A.1 cho thời điểm bắt đầu và kết thúc của các cửa sổ trong từng khối, '
     'các mức giữ cua có cửa sổ tĩnh (1 s cuối của mức) và cửa sổ vào (2 s đầu của mức), có đoạn sin hay không (hai cửa sổ cho chu kỳ 2 s và 1 s) và số cửa sổ. '
     'Khối 60 km/h còn có hai cửa sổ đổi hệ số bám (2 s sau mỗi lần đổi, $\\mu=0.8\\rightarrow0.35\\rightarrow0.8$). Các cửa sổ của STEADY, SLIP và WEAVE '
     '(31 cửa sổ: 11, 12 và 8) được mô tả ở Bảng 4.5 và mục 4.3; danh sách đầy đủ thời điểm của từng cửa sổ nằm trong hàm make_cases của mã nguồn (Phụ lục C).',
     '', '@@W 22 9 9 24 24 12', 'Bảng A.1: Các khối của CALIB và cửa sổ chấm điểm của từng khối.'] + tab + ['']
open(os.path.join(V3, 'appA.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(A))

# ---- Appendix B: E_RMS of the 17 variants (tables B.2 - B.4 of the earlier version)
var = {}
for ser, key in [('STEADY', 'Bảng B.2:'), ('SLIP', 'Bảng B.3:'), ('WEAVE', 'Bảng B.4:')]:
    k = next(i for i, l in enumerate(old) if l.startswith(key)) + 2
    while old[k].strip():
        p = [x.strip() for x in old[k].split(' | ')]
        var.setdefault(p[0], {})[ser] = p[1:4]
        k += 1
assert len(var) == 17, len(var)
B = ['PHỤ LỤC B. KẾT QUẢ BỔ SUNG', '', 'B.1. Sai số bám của các biến thể tham số xe ở seed 99999', '',
     'Các bảng B.1 đến B.3 cho $E_{RMS}$ (N·m) của ba bộ trong 17 biến thể của mục 4.8 (một nhóm tham số lệch −20 % hoặc +20 %), ở seed 99999, '
     'lần lượt cho STEADY, SLIP và WEAVE; đây là số liệu của Hình 4.11.']
for k, ser in enumerate(['STEADY', 'SLIP', 'WEAVE']):
    B += ['', '@@W 24 12 12 14', 'Bảng B.%d: $E_{RMS}$ (N·m) của ba bộ ở %s trong 17 biến thể, seed 99999.' % (k + 1, ser), 'Biến thể | Map | PID | MapPID']
    for name, d in var.items():
        B.append(' | '.join([name] + ['%.3f' % float(x) for x in d[ser]]))
B.append('')
open(os.path.join(V3, 'appB.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(B))
print('written appA.txt (%d lines) and appB.txt (%d lines)' % (len(A), len(B)))

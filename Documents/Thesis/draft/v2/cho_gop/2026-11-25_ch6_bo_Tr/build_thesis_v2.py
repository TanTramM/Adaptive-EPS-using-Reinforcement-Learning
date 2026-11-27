# -*- coding: utf-8 -*-
"""Assemble the shortened thesis (v2) from the parts in Documents/Thesis/draft/v2/ and the untouched parts of the previous luanvan.txt.

Inputs  : Documents/Thesis/draft/v2/ch1.txt, ch2.txt, ch3.txt, ch4.txt, ch5a.txt, ch5b.txt, ch6.txt (validation against measured vehicles, added 2026-11-20),
          ch7.txt (conclusion; was ch6)
          Documents/Thesis/draft/v2/luanvan_v1.txt (copy of the 115-page version: front matter, references, appendix tables, biography)
Output  : Documents/Thesis/luanvan.txt (overwritten; the v1 text stays in draft/v2/luanvan_v1.txt and in the Desktop backup)
Run     : C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/build_thesis_v2.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2 = os.path.join(ROOT, 'Documents', 'Thesis', 'draft', 'v2')
OUT = os.path.join(ROOT, 'Documents', 'Thesis', 'luanvan.txt')


def read(path):
    return open(path, encoding='utf-8').read()


old = read(os.path.join(V2, 'luanvan_v1.txt')).split('\n')
idx = {k: next(i for i, l in enumerate(old) if l.startswith(k)) for k in
       ['@@SECTION body', 'CHƯƠNG 1.', 'DANH MỤC CÔNG TRÌNH CÔNG BỐ', 'TÀI LIỆU THAM KHẢO', 'PHỤ LỤC A.', 'PHỤ LỤC B.', 'PHỤ LỤC C.',
        'LÝ LỊCH TRÍCH NGANG']}

# ---------------------------------------------------------------- front matter (notation list shortened)
front = old[:idx['@@SECTION body']]
DROP = {'$c$', '$\\Delta$', '$T_u$', '$\\sigma$', '$\\tau_{lag}$', '$a_{y,lim}$', '$a_{y,max}$', '$t_p$', '$e_{p0}$', '$e_{eff}$', '$w$',
        '$T_{s,f}$', '$u_{PID,ss}$', '$R_g$', '$\\rho_{gain}$, $\\rho_{delay}$', '$\\tau_m$', '$f_m$', '$F_{zf}$, $F_{zr}$',
        '$B_i$, $C$, $D_i$, $E$', '$t_0$', '$e_c$', '$g$', '$l_f$, $l_r$', '$T_{a,req}$', 'D1, D2, D3', 'K1, K2, K3'}
i0 = next(i for i, l in enumerate(front) if l.startswith('@@H DANH MỤC KÝ HIỆU'))
i1 = next(i for i, l in enumerate(front) if l.startswith('@@H DANH MỤC VIẾT TẮT'))
kept, dropped = [], []
for l in front[i0:]:       # notation list and list of abbreviations (D1-D3 and K1-K3 are in the latter)
    first = l.split(' | ')[0].strip() if ' | ' in l else None
    if first in DROP:
        dropped.append(first)
        continue
    kept.append(l)
lists = kept
ja = next(i for i, l in enumerate(lists) if l.startswith('@@H DANH MỤC VIẾT TẮT'))
sym_block, abbr_block = lists[:ja], lists[ja:]
abbr_block[0] = '@@H DANH MỤC TỪ VIẾT TẮT'
head = read(os.path.join(V2, 'front_head.txt')).rstrip('\n').split('\n')      # cover, confirmation page, assignment, thanks, summary, abstract, declaration, lists (2026-11-20, sample thesis)
front = head + [''] + abbr_block + sym_block                                    # abbreviations first, then the notation, as the sample puts abbreviations after the lists
print('notation rows dropped:', len(dropped), sorted(set(DROP) - set(dropped)))


# ---------------------------------------------------------------- front-matter patches for the validation chapter (2026-11-20)
def patch_line(lines, key, old, new):
    hit = [i for i, l in enumerate(lines) if key in l]
    assert len(hit) == 1, (key, len(hit))
    assert old in lines[hit[0]], (key, old[:60])
    lines[hit[0]] = lines[hit[0]].replace(old, new)


def insert_row(lines, before_prefix, rows, after=False):
    hit = [i for i, l in enumerate(lines) if l.startswith(before_prefix)]
    assert len(hit) == 1, (before_prefix, len(hit))
    k = hit[0] + (1 if after else 0)
    lines[k:k] = rows


insert_row(front, '$\\Delta(A,B)$ | ', [
    '$e_{RMS}$, NRMSE | Sai số hiệu dụng và sai số hiệu dụng chuẩn hóa của mô hình so với số đo (Chương 6) | như đại lượng đo, %',
    '$K_{us}$ | Hệ số không đủ lái của xe | độ/g'], after=True)
insert_row(front, 'JND | ', ['JKK | Trung tâm Nghiên cứu Công nghiệp Xe của Đại học Széchenyi István, nơi công bố bộ số đo của xe Golf'])
insert_row(front, 'JND | ', ['KIT | Viện Công nghệ Karlsruhe, nơi công bố bộ số đo của xe IONIQ 5'], after=True)
patch_line(front, '$e_{rel}$, $e_{rel,max}$ | ', 'Sai số xác lập tương đối của một cửa sổ', 'Sai lệch tương đối trong cửa sổ giữ cua')   # 2026-11-20, PhanBien A2
insert_row(front, 'PID | ', ['PIL | Processor-in-the-Loop, mã bộ điều khiển chạy trên vi điều khiển thật, đối tượng chạy trên máy tính'], after=True)   # 2026-11-25, mục 6.2
insert_row(front, 'PCHIP | ', ['NRMSE |Normalized Root Mean Square Error, sai số hiệu dụng chia cho giá trị hiệu dụng của số đo'])

# ---------------------------------------------------------------- body
body = []
for name in ['ch1', 'ch2', 'ch3', 'ch4', 'ch5a', 'ch5b', 'ch6', 'ch7']:
    body.append(read(os.path.join(V2, name + '.txt')).rstrip('\n') + '\n')

# ---------------------------------------------------------------- back matter
pubs = read(os.path.join(V2, 'pubs.txt')).rstrip('\n').split('\n') + ['']
refs = old[idx['TÀI LIỆU THAM KHẢO']:idx['PHỤ LỤC A.']]
# reference entries in IEEE style: refs_ieee.txt gives, for every old entry (identified by a key substring), the new text; "NEW n" lines are added entries
ieee, new_refs = {}, []
for l in read(os.path.join(V2, 'refs_ieee.txt')).split('\n'):
    if not l.strip() or l.startswith('#'):
        continue
    key, _, txt = l.partition(' || ')
    mn = re.match(r'^NEW (\d+)$', key)
    if mn:
        new_refs.append('[%s] %s' % (mn.group(1), txt))
    else:
        ieee[key] = txt
refs2 = []
for l in refs:
    mr = re.match(r'^\[(\d+)\] (.*)$', l)
    if not mr:
        refs2.append(l)
        continue
    hits = [k for k in ieee if k in mr.group(2)]
    assert len(hits) == 1, (l[:60], hits)
    refs2.append('[%s] %s' % (mr.group(1), ieee.pop(hits[0])))
assert not ieee, list(ieee)
refs = refs2
k28 = max(i for i, l in enumerate(refs) if l.startswith('[28] '))
refs[k28 + 1:k28 + 1] = new_refs
bio = read(os.path.join(V2, 'bio.txt')).rstrip('\n').split('\n')

# CALIB windows -> compact table per speed block
rows = []
for l in old[idx['PHỤ LỤC A.']:idx['PHỤ LỤC B.']]:
    p = [x.strip() for x in l.split(' | ')]
    if len(p) == 4 and re.match(r'^(trans|static|sine|mu)_', p[0]):
        rows.append((p[0], float(p[1]), float(p[2]), p[3]))
assert len(rows) == 68, len(rows)
blocks = {}
for name, a, b, g in rows:
    m = re.search(r'_v(\d+)', name)
    v = int(m.group(1)) if m else 60
    blocks.setdefault(v, []).append((name, a, b, g))
calib_tab = ['Khối vận tốc (km/h) | Từ (s) | Đến (s) | Mức giữ cua (g) | Đoạn sin (chu kỳ 2 s, 1 s) | Số cửa sổ']
for v in sorted(blocks):
    w = blocks[v]
    lev = sorted({re.search(r'apos(0p\d+)g', n).group(1).replace('p', '.') for n, _, _, _ in w if 'apos' in n})
    has_sin = any(n.startswith('sine') for n, _, _, _ in w)
    extra = ' (kèm đổi hệ số bám)' if any(n.startswith('mu_') for n, _, _, _ in w) else ''
    a = min(x[1] for x in w)
    b = max(x[2] for x in w)
    calib_tab.append('%d | %g | %g | %s | %s | %d%s' % (v, a, b, ', '.join(lev), 'có' if has_sin else 'không', len(w), extra))

slip_weave = [l for l in old[idx['PHỤ LỤC A.']:idx['PHỤ LỤC B.']] if l.startswith('SLIP | ') or l.startswith('WEAVE | ')]
steady = [l for l in old[idx['PHỤ LỤC A.']:idx['PHỤ LỤC B.']] if l.startswith('STEADY | ')]
assert len(slip_weave) == 20 and len(steady) == 11

# per-seed table (kept as is)
b1_start = next(i for i, l in enumerate(old) if l.startswith('Bảng B.1:'))
b1 = []
j = b1_start
while old[j].strip():
    b1.append(old[j])
    j += 1

# variants: combine B.2 - B.4
var = {}
for ser, key in [('STEADY', 'Bảng B.2:'), ('SLIP', 'Bảng B.3:'), ('WEAVE', 'Bảng B.4:')]:
    k = next(i for i, l in enumerate(old) if l.startswith(key))
    k += 2
    while old[k].strip():
        p = [x.strip() for x in old[k].split(' | ')]
        var.setdefault(p[0], {})[ser] = p[1:4]
        k += 1
var_tab = ['Biến thể | STEADY Map | STEADY PID | STEADY MapPID | SLIP Map | SLIP PID | SLIP MapPID | WEAVE Map | WEAVE PID | WEAVE MapPID']
for name, d in var.items():
    var_tab.append(' | '.join([name] + ['%.3f' % float(x) for x in d['STEADY'] + d['SLIP'] + d['WEAVE']]))
assert len(var_tab) == 18, len(var_tab)

C = []
C.append('PHỤ LỤC A. CỬA SỔ CHẤM ĐIỂM')
C.append('')
C.append('A.1. Các khối của CALIB')
C.append('')
C.append('Ca CALIB (mục 4.2) có 68 cửa sổ chấm điểm, nằm trong chín khối vận tốc. Bảng A.1 cho thời điểm bắt đầu và kết thúc của các cửa sổ trong từng khối, các mức giữ cua có cửa sổ tĩnh (1 s cuối của mức) và cửa sổ vào (2 s đầu của mức), có đoạn sin hay không (hai cửa sổ cho chu kỳ 2 s và 1 s) và số cửa sổ. Khối 60 km/h còn có hai cửa sổ đổi hệ số bám (2 s sau mỗi lần đổi, $\\mu=0.8\\rightarrow0.35\\rightarrow0.8$). Các cửa sổ của STEADY, SLIP và WEAVE (31 cửa sổ: 11, 12 và 8) được mô tả ở Bảng 5.1 và mục 5.1; danh sách đầy đủ thời điểm của từng cửa sổ nằm trong hàm make_cases của mã nguồn (phụ lục C).')
C.append('')
C.append('@@W 22 9 9 24 24 12')
C.append('Bảng A.1: Các khối của CALIB và cửa sổ chấm điểm của từng khối.')
C += calib_tab
C.append('')
C.append('PHỤ LỤC B. KẾT QUẢ BỔ SUNG')
C.append('')
C.append('B.1. Sai số bám của các biến thể tham số xe ở seed 99999')
C.append('')
C.append('Các bảng B.1 đến B.3 cho $E_{RMS}$ (N·m) của ba bộ trong 17 biến thể của mục 5.6 (một nhóm tham số lệch −20 % hoặc +20 %), ở seed 99999, lần lượt cho STEADY, SLIP và WEAVE; đây là số liệu của Hình 5.8.')
for k, ser in enumerate(['STEADY', 'SLIP', 'WEAVE']):
    C.append('')
    C.append('@@W 24 12 12 14')
    C.append('Bảng B.%d: $E_{RMS}$ (N·m) của ba bộ ở %s trong 17 biến thể, seed 99999.' % (k + 1, ser))
    C.append('Biến thể | Map | PID | MapPID')
    for name, d in var.items():
        C.append(' | '.join([name] + ['%.3f' % float(x) for x in d[ser]]))
C.append('')
C.append(read(os.path.join(V2, 'appC.txt')).rstrip('\n'))
C.append('')

notes = read(os.path.join(V2, 'ghi_chu_sau_END.txt')).rstrip('\n')

out = '\n'.join(front) + '\n@@SECTION body\n\n' + '\n'.join(body) + '\n' + '\n'.join(pubs).rstrip('\n') + '\n\n' + '\n'.join(refs).rstrip('\n') + '\n\n' \
      + '\n'.join(C) + '\n' + '\n'.join(bio).rstrip('\n') + '\n\n@@END\n\n' + notes + '\n'
open(OUT, 'w', encoding='utf-8', newline='\n').write(out)
print('written', OUT, len(out.split('\n')), 'lines')

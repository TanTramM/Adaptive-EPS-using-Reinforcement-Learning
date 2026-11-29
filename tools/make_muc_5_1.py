# -*- coding: utf-8 -*-
# Standalone thesis section 5.1 (validation of the vehicle model against measured data) from the source
# Documents/Thesis/Verification/muc_5_1_nguon.txt. The source uses the draft reference numbers of draft/v2/refs_ieee.txt (as draft/v3 does),
# so it can be appended to the six-chapter draft as it is; here they are mapped to the numbers expected after Chapter 4.
# Run:  python -I -X utf8 tools/make_muc_5_1.py
# then  python -I -X utf8 tools/txt2docx.py <txt> <docx> --thesis
# and   python -I -X utf8 tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, 'Documents', 'Thesis')
V = os.path.join(T, 'Verification')
MAP = {29: 27, 31: 28, 32: 29}       # chapters 1-3 give 1-24, chapter 4 adds 25 and 26, section 5.1 comes next
DATE = '27/11/2026'

src = io.open(os.path.join(V, 'muc_5_1_nguon.txt'), encoding='utf-8').read().rstrip('\n').split('\n')
out, cited = [], []
for line in src:
    def rep(m):
        old = int(m.group(1))
        if old not in cited:
            cited.append(old)
        return '[' + str(MAP[old])
    out.append(re.sub(r'\[(\d+)(?=[\],])', rep, line))
assert [MAP[n] for n in cited] == sorted(MAP[n] for n in cited), 'numbers are not in order of first appearance: %s' % cited

refs = {}
for line in io.open(os.path.join(T, 'draft', 'v2', 'refs_ieee.txt'), encoding='utf-8').read().split('\n'):
    m = re.match(r'^NEW (\d+) \|\| (.*)$', line)
    if m:
        refs[int(m.group(1))] = m.group(2).strip()

note = ('[Bản lẻ mục 5.1, ngày %s, chưa gộp vào luận văn. Số mục, phương trình và bảng ngoài mục 5.1 theo bản sáu chương; số tài liệu '
        'tham khảo là số dự kiến khi gộp sau Chương 4, và danh mục cuối file chỉ gồm các tài liệu mục này dẫn.]') % DATE
doc = [out[0], '', note, ''] + out[1:] + ['', 'TÀI LIỆU THAM KHẢO', ''] + ['[%d] %s' % (MAP[n], refs[n]) for n in cited] + ['']
io.open(os.path.join(V, 'muc_5_1_xacthuc.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(doc))

# consistency inside the section: every Bảng/Hình/(5.n) cited exists and every defined one is cited
body = '\n'.join(out)
for kind, dpat, rpat in (('Bảng', r'^Bảng (5\.\d+):', r'Bảng (5\.\d+)'), ('Hình', r'^\[Hình (5\.\d+):', r'Hình (5\.\d+)'),
                         ('PT', r'^\((5\.\d+)\)\s', r'\((5\.\d+)\)')):
    defined = set(re.findall(dpat, body, re.M))
    used = set()
    for line in out:
        if re.match(dpat, line) or line.startswith('[ '):
            continue
        used |= set(re.findall(rpat, line))
    print(kind, 'defined', sorted(defined), '| cited but missing', sorted(used - defined), '| never cited', sorted(defined - used))
print('cited refs (draft -> shown)', ', '.join('%d->%d' % (n, MAP[n]) for n in cited))
for m in re.finditer(r'(mục|Bảng) ([234]\.\d+(\.\d+)?)', body):
    print('outside reference:', m.group(0))
print('outside equations:', sorted(set(re.findall(r'\(([23]\.\d+)\)', body))))

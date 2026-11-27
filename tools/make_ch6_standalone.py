# -*- coding: utf-8 -*-
# Standalone Chapter 6 from the staged source Documents/Thesis/draft/v2/cho_gop/2026-11-25_ch6_bo_Tr/ch6.txt
# (draft reference numbers -> thesis numbers). Works from any machine (paths relative to the repository root).
# Run:  python -I -X utf8 tools/make_ch6_standalone.py
# then  python -I -X utf8 tools/txt2docx.py <txt> <docx> --thesis
# and   python -I -X utf8 tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, 'Documents', 'Thesis')
S = os.path.join(T, 'draft', 'v2', 'cho_gop', '2026-11-25_ch6_bo_Tr')
MAP = {16: 17, 17: 18, 27: 31, 29: 28, 30: 27, 31: 29, 32: 30}       # renumber_thesis_refs.py output (unchanged since 2026-11-20)
DATE = '27/11/2026'

src = io.open(os.path.join(S, 'ch6.txt'), encoding='utf-8').read().rstrip('\n').split('\n')
out, cited = [], set()
for l in src:
    def rep(m):
        n = MAP[int(m.group(1))]
        cited.add(n)
        return '[' + str(n)
    out.append(re.sub(r'\[(\d+)(?=[\],])', rep, l))

L = io.open(os.path.join(T, 'luanvan.txt'), encoding='utf-8').read().split('\n')
r0 = L.index('TÀI LIỆU THAM KHẢO')
refs = {}
for l in L[r0 + 1:]:
    m = re.match(r'^\[(\d+)\] ', l)
    if m:
        refs[int(m.group(1))] = l
    elif l.startswith(('PHỤ LỤC', 'LÝ LỊCH', '@@SECTION')):
        break
assert cited <= set(refs), sorted(cited - set(refs))
note = ('[Bản lẻ của Chương 6, ngày %s, chưa gộp vào luận văn. Số mục, hình, bảng, phương trình và tài liệu tham khảo theo luận văn; '
        'các mục, phương trình và bảng ngoài Chương 6 được nhắc tới là của luận văn. Danh mục tài liệu cuối file chỉ gồm các tài liệu chương này dẫn.]') % DATE
doc = [out[0], '', note, ''] + out[1:] + ['', 'TÀI LIỆU THAM KHẢO', ''] + [refs[n] for n in sorted(cited)] + ['']
io.open(os.path.join(T, 'Verification', 'chuong6_xacthuc.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(doc))

# consistency inside the chapter: every Bảng/Hình/(6.n) cited exists and every defined one is cited
body = '\n'.join(out)
for kind, dpat, rpat in (('Bảng', r'^Bảng (6\.\d+):', r'Bảng (6\.\d+)'), ('Hình', r'^\[Hình (6\.\d+):', r'Hình (6\.\d+)'),
                         ('PT', r'^\((6\.\d+)\)\s', r'\((6\.\d+)\)')):
    defined = set(re.findall(dpat, body, re.M))
    used = set()
    for l in out:
        if re.match(dpat, l) or l.startswith('[ '):
            continue
        used |= set(re.findall(rpat, l))
    print(kind, 'defined', sorted(defined), '| cited but missing', sorted(used - defined), '| never cited', sorted(defined - used))
print('cited refs', sorted(cited))

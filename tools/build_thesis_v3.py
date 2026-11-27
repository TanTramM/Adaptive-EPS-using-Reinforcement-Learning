# -*- coding: utf-8 -*-
"""Assemble the restructured six-chapter thesis (v3) from its parts.

Inputs : Documents/Thesis/draft/v3/front_head.txt (title block and front matter), lists.txt (abbreviations and symbols), the chapters listed in CHAPTERS,
         and for the complete thesis pubs.txt, appA.txt, appB.txt (made by tools/make_thesis_v3_appendix.py), appC.txt and bio.txt.
Output : Documents/Thesis/draft/v3/luanvan_v3_C1-C<N>.txt when N < len(CHAPTERS) (front matter and the first N chapters only), and the complete thesis
         Documents/Thesis/draft/v3/luanvan_v3.txt for the default N = len(CHAPTERS): front matter, chapters 1-6, list of publications, the reference list,
         Appendices A-C and the biography. Citations are renumbered by order of first appearance in the body and the appendices (draft numbers of
         draft/v2/refs_ieee.txt -> numbers of this layout); the reference list is rebuilt from draft/v2/luanvan_v1.txt + refs_ieee.txt in the new order,
         and a reference that is never cited is left out and reported.
Run    : C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/build_thesis_v3.py [N]    (N = 3 rebuilds the Chapters 1-3 file)
         then tools/txt2docx.py <txt> <docx> --thesis and tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from renumber_thesis_refs import CITE, LEAD, SKIP, non_math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2 = os.path.join(ROOT, 'Documents', 'Thesis', 'draft', 'v2')
V3 = os.path.join(ROOT, 'Documents', 'Thesis', 'draft', 'v3')
CHAPTERS = ['ch1', 'ch2', 'ch3', 'ch4', 'ch5', 'ch6']
NL = chr(10)


def read(name):
    return open(os.path.join(V3, name), encoding='utf-8').read().rstrip(NL)


def renumber(lines):
    """Renumber the citation groups of the body lines by order of first appearance (equation lines and $math$ are skipped)."""
    order = []

    def ids(inner):
        for item in inner.split(';'):
            mm = LEAD.match(item)
            if mm:
                yield from (int(n) for n in re.findall(r'\d+', mm.group(2)))

    for line in lines:
        if not SKIP.match(line):
            for j, part in non_math(line):
                if not j % 2:
                    for m in CITE.finditer(part):
                        order += [n for n in ids(m.group(1)) if n not in order]
    new_of = {old: i + 1 for i, old in enumerate(order)}

    def fix(m):
        items = []
        for item in m.group(1).split(';'):
            mm = LEAD.match(item)
            if mm:
                item = mm.group(1) + re.sub(r'\d+', lambda x: str(new_of[int(x.group(0))]), mm.group(2)) + mm.group(3)
            items.append(item)
        return '[' + ';'.join(items) + ']'

    out = [line if SKIP.match(line) else ''.join(part if j % 2 else CITE.sub(fix, part) for j, part in non_math(line)) for line in lines]
    return out, new_of


def draft_references():
    """Draft number -> IEEE text, from the numbered list of luanvan_v1.txt and refs_ieee.txt (same rule as tools/build_thesis_v2.py)."""
    old = open(os.path.join(V2, 'luanvan_v1.txt'), encoding='utf-8').read().split(NL)
    i0 = next(i for i, l in enumerate(old) if l.startswith('TÀI LIỆU THAM KHẢO'))
    i1 = next(i for i, l in enumerate(old) if l.startswith('PHỤ LỤC A.'))
    ieee, extra = {}, {}
    for l in open(os.path.join(V2, 'refs_ieee.txt'), encoding='utf-8').read().split(NL):
        if not l.strip() or l.startswith('#'):
            continue
        key, _, txt = l.partition(' || ')
        mn = re.match(r'^NEW (\d+)$', key)
        if mn:
            extra[int(mn.group(1))] = txt
        else:
            ieee[key] = txt
    refs = {}
    for l in old[i0:i1]:
        mr = re.match(r'^\[(\d+)\] (.*)$', l)
        if mr:
            hits = [k for k in ieee if k in mr.group(2)]
            assert len(hits) == 1, (l[:60], hits)
            refs[int(mr.group(1))] = ieee.pop(hits[0])
    assert not ieee, list(ieee)
    refs.update(extra)
    return refs


def main():
    last = int(sys.argv[1]) if len(sys.argv) > 1 else len(CHAPTERS)
    complete = last == len(CHAPTERS)
    chapters = CHAPTERS[:last]
    out_path = os.path.join(V3, 'luanvan_v3.txt' if complete else 'luanvan_v3_C1-C%d.txt' % last)
    front = read('front_head.txt').split(NL) + [''] + read('lists.txt').split(NL)
    body = []
    for name in chapters:
        body += read(name + '.txt').split(NL) + ['']
    if complete:
        body += read('pubs.txt').split(NL) + ['', 'TÀI LIỆU THAM KHẢO', '', '@@REFS@@', '']
        for name in ['appA', 'appB', 'appC']:
            body += read(name + '.txt').split(NL) + ['']
        body += read('bio.txt').split(NL) + ['', '@@END']
    body, new_of = renumber(body)
    if complete:
        refs = draft_references()
        lines = ['[%d] %s' % (n, refs[o]) for o, n in sorted(new_of.items(), key=lambda t: t[1])]
        unused = sorted(set(refs) - set(new_of))
        body = [l2 for l in body for l2 in (lines if l == '@@REFS@@' else [l])]
        print('references: %d cited, left out (never cited): %s' % (len(lines), unused))
    out = NL.join(front) + NL + '@@SECTION body' + NL + NL + NL.join(body).rstrip(NL) + NL
    open(out_path, 'w', encoding='utf-8', newline=NL).write(out)
    print('draft -> new reference numbers:', ', '.join('%d->%d' % (o, n) for o, n in new_of.items()))
    print('written', out_path, len(out.split(NL)), 'lines')


if __name__ == '__main__':
    main()

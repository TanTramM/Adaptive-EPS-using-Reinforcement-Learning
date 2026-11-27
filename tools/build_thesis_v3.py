# -*- coding: utf-8 -*-
"""Assemble the restructured six-chapter thesis draft (v3) from the parts written so far.

Inputs : Documents/Thesis/draft/v3/front_head.txt (title block and front matter), lists.txt (abbreviations and symbols), and the chapters
         listed in CHAPTERS.
Output : Documents/Thesis/draft/v3/luanvan_v3_C1-C3.txt. Citations are renumbered by order of first appearance in the body (draft numbers
         of draft/v2/refs_ieee.txt -> numbers of this layout). Chapters 4-6, the reference list, the appendices and the biography are not
         part of this draft yet.
Run    : C:/Users/Admin/anaconda3/python.exe -I -X utf8 tools/build_thesis_v3.py
         then tools/txt2docx.py <txt> <docx> --thesis and tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from renumber_thesis_refs import CITE, LEAD, SKIP, non_math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V3 = os.path.join(ROOT, 'Documents', 'Thesis', 'draft', 'v3')
CHAPTERS = ['ch1', 'ch2', 'ch3']
OUT = os.path.join(V3, 'luanvan_v3_C1-C3.txt')


def read(name):
    return open(os.path.join(V3, name), encoding='utf-8').read().rstrip('\n')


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


def main():
    front = read('front_head.txt').split('\n') + [''] + read('lists.txt').split('\n')
    body = []
    for name in CHAPTERS:
        body += read(name + '.txt').split('\n') + ['']
    body, new_of = renumber(body)
    out = '\n'.join(front) + '\n@@SECTION body\n\n' + '\n'.join(body).rstrip('\n') + '\n'
    open(OUT, 'w', encoding='utf-8', newline='\n').write(out)
    print('draft -> new reference numbers:', ', '.join('%d->%d' % (o, n) for o, n in new_of.items()))
    print('written', OUT, len(out.split('\n')), 'lines')


if __name__ == '__main__':
    main()

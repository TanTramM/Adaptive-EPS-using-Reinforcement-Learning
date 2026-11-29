# -*- coding: utf-8 -*-
"""Assemble the thesis from Documents/Thesis/draft/ (one folder per part, single source of truth).

Layout : draft/others/others.txt            front matter, lists, publications, reference texts, appendices, biography ("@@PART <name>" blocks)
         draft/ch1 .. ch6/<name>.txt        one chapter per folder
         draft/ch5/ch5.txt                  may contain "@@INCLUDE ch5_1" lines, resolved from draft/ch5/ch5_1/ch5_1.txt
Output : Documents/Thesis/luanvan.txt       the whole thesis (then .docx and .pdf with --docs)
         draft/<folder>/<name>.docx, .pdf   each part on its own, with the final reference numbers (--docs)
Run    : C:/Users/ADMIN/anaconda3/python.exe -I -X utf8 tools/build_thesis.py [--docs] [--only ch1,ch5_1,luanvan]
Citations are written with draft numbers in the sources and renumbered by order of first appearance in the chapters, publications and appendices;
a reference that is never cited is left out and reported.
"""
import os
import re
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
from renumber_thesis_refs import CITE, LEAD, SKIP, non_math

ROOT = os.path.dirname(TOOLS)
THESIS = os.path.join(ROOT, 'Documents', 'Thesis')
DRAFT = os.path.join(THESIS, 'draft')
CHAPTERS = ['ch1', 'ch2', 'ch3', 'ch4', 'ch5', 'ch6']
SUBS = ['ch5_1', 'ch5_2']
NL = chr(10)


def read(path):
    return open(path, encoding='utf-8').read().replace('\r\n', NL).rstrip(NL)


def write(path, text):
    open(path, 'w', encoding='utf-8', newline=NL).write(text)


def folder_of(name):
    return os.path.join(DRAFT, 'ch5', name) if name in SUBS else os.path.join(DRAFT, name)


def chapter_lines(name):
    out = []
    for line in read(os.path.join(folder_of(name), name + '.txt')).split(NL):
        m = re.match(r'^@@INCLUDE (\w+)$', line)
        out += chapter_lines(m.group(1)) if m else [line]
    return out


def others_parts():
    parts, cur = {}, None
    for line in read(os.path.join(DRAFT, 'others', 'others.txt')).split(NL):
        m = re.match(r'^@@PART (\w+)$', line)
        if m:
            cur = m.group(1)
            parts[cur] = []
        else:
            assert cur is not None, 'others.txt must start with @@PART'
            parts[cur].append(line)
    return {k: NL.join(v).strip(NL).split(NL) for k, v in parts.items()}


def renumber(lines):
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


def assemble():
    """Return (front lines, {part name: renumbered body lines}, order of parts) of the whole thesis."""
    op = others_parts()
    front = op['front_head'] + [''] + op['lists']
    refs_text = {int(l.split(' || ')[0]): l.split(' || ', 1)[1] for l in op['refs'] if ' || ' in l}
    segments = [(c, chapter_lines(c) + ['']) for c in CHAPTERS]
    segments += [('pubs', op['pubs'] + ['', 'TÀI LIỆU THAM KHẢO', '', '@@REFS@@', '']),
                 ('appA', op['appA'] + ['']), ('appB', op['appB'] + ['']), ('bio', op['bio'] + ['', '@@END'])]
    body, new_of = renumber([l for _, seg in segments for l in seg])
    ref_lines = ['[%d] %s' % (n, refs_text[o]) for o, n in sorted(new_of.items(), key=lambda t: t[1])]
    print('references: %d cited, left out (never cited): %s' % (len(ref_lines), sorted(set(refs_text) - set(new_of))))
    parts, pos = {}, 0
    for name, seg in segments:
        chunk = body[pos:pos + len(seg)]
        pos += len(seg)
        parts[name] = [l2 for l in chunk for l2 in (ref_lines if l == '@@REFS@@' else [l])]
    return front, parts, [n for n, _ in segments], new_of


def render(txt, docx, pdf, full):
    py = sys.executable
    subprocess.run([py, '-I', '-X', 'utf8', os.path.join(TOOLS, 'txt2docx.py'), txt, docx, '--thesis'], check=True)
    args = [py, '-I', '-X', 'utf8', os.path.join(TOOLS, 'docx2pdf_word.py'), docx, pdf]
    if full:
        args += ['--txt', txt, '--fields', '--save-docx']
    subprocess.run(args, check=True)


def main():
    docs = '--docs' in sys.argv
    only = None
    if '--only' in sys.argv:
        only = sys.argv[sys.argv.index('--only') + 1].split(',')
    front, parts, order, new_of = assemble()
    body = [l for n in order for l in parts[n]]
    full_txt = os.path.join(THESIS, 'luanvan.txt')
    write(full_txt, NL.join(front) + NL + '@@SECTION body' + NL + NL + NL.join(body).rstrip(NL) + NL)
    print('written', full_txt)
    if not docs:
        return
    import tempfile
    tmp = tempfile.mkdtemp(prefix='thesis_')
    standalone = {c: parts[c] for c in CHAPTERS}
    # sub-sections of chapter 5: cut them out of the renumbered chapter, so their numbers match the whole thesis
    ch5 = parts['ch5']
    i1 = next(i for i, l in enumerate(ch5) if l.startswith('5.1. '))
    i2 = next(i for i, l in enumerate(ch5) if l.startswith('5.2. '))
    i3 = next(i for i, l in enumerate(ch5) if l.startswith('5.3. '))
    standalone['ch5_1'] = ch5[i1:i2]
    standalone['ch5_2'] = ch5[i2:i3]
    others = front + ['@@SECTION body', ''] + [l for n in order if n not in CHAPTERS for l in parts[n]]
    todo = [(n, standalone[n]) for n in CHAPTERS[:5] + SUBS + CHAPTERS[5:]] + [('others', others)]
    for name, lines in todo:
        if only and name not in only:
            continue
        t = os.path.join(tmp, name + '.txt')
        write(t, NL.join(lines).rstrip(NL) + NL)
        d = folder_of(name)
        render(t, os.path.join(d, name + '.docx'), os.path.join(d, name + '.pdf'), False)
    if not only or 'luanvan' in only:
        render(full_txt, os.path.join(THESIS, 'luanvan.docx'), os.path.join(THESIS, 'luanvan.pdf'), True)


if __name__ == '__main__':
    main()

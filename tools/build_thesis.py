# -*- coding: utf-8 -*-
"""Assemble the thesis from Documents/Thesis/draft/ (one folder per part, single source of truth).

Layout : draft/others/others.txt            front matter, lists, publications, reference texts, appendices, biography ("@@PART <name>" blocks)
         draft/ch1 .. ch5/<name>_mix.txt    one chapter per folder (see SOURCES); sentence tags such as <12> or <38a> in single angle
                                            quotes are review marks and are removed here
Output : Documents/Thesis/luanvan.txt       the whole thesis (then .docx and .pdf with --docs)
         draft/others/others.docx, .pdf     the front and back matter on its own (--docs --only others)
Run    : C:/Users/ADMIN/anaconda3/python.exe -I -X utf8 tools/build_thesis.py [--docs] [--only others,luanvan]
The assignment sheet (the "NHIEM VU LUAN VAN" page of others.txt) is left out; the author inserts the signed sheet by hand.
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
SOURCES = {'ch1': 'ch1_mix', 'ch2': 'ch2_mix', 'ch3': 'ch3_mix', 'ch4': 'ch4_mix', 'ch5': 'ch5_mix', 'ch6': 'ch6_mix'}   # chapter -> file used in draft/<chapter>/
CHAPTERS = list(SOURCES)
TAG = re.compile('‹\d+[a-z]?› ?')
NL = chr(10)


def read(path):
    return open(path, encoding='utf-8').read().replace('\r\n', NL).rstrip(NL)


def write(path, text):
    open(path, 'w', encoding='utf-8', newline=NL).write(text)


def folder_of(name):
    return os.path.join(DRAFT, name)


def chapter_lines(name):
    text = read(os.path.join(folder_of(name), SOURCES[name] + '.txt'))
    return TAG.sub('', text).split(NL)


def drop_assignment(lines):
    """Remove the assignment sheet: from the page break before its two-column header up to the next section."""
    title = next(i for i, l in enumerate(lines) if l.startswith('@@CB16 NHI'))
    first = max(i for i in range(title) if lines[i] == '@@PAGEBREAK')
    last = next(i for i in range(title, len(lines)) if lines[i].startswith('@@SECTION'))
    return lines[:first] + lines[last:]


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
    front = drop_assignment(op['front_head']) + [''] + op['lists']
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
    if only and 'others' in only:
        tmp = tempfile.mkdtemp(prefix='thesis_')
        t = os.path.join(tmp, 'others.txt')
        others = front + ['@@SECTION body', ''] + [l for n in order if n not in CHAPTERS for l in parts[n]]
        write(t, NL.join(others).rstrip(NL) + NL)
        render(t, os.path.join(folder_of('others'), 'others.docx'), os.path.join(folder_of('others'), 'others.pdf'), False)
    if not only or 'luanvan' in only:
        render(full_txt, os.path.join(THESIS, 'luanvan.docx'), os.path.join(THESIS, 'luanvan.pdf'), True)


if __name__ == '__main__':
    main()

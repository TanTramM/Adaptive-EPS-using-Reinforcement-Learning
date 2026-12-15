"""Code graph of what the thesis actually uses (Documents/Thesis/viet/luanvan.txt), built with graphify. No LLM calls.

Kept: the ENTRIES scripts (they produce the thesis figures, tables and numbers) plus every file they reach.
One graph per view: Map, PID, MapPID, PIL, and Interface (real block wiring of the three closed-loop models).

graphify has no MATLAB parser, so .m/.mdl/.slx/.json links are found here by name matching;
.py/.c/.h/.sh/.ps1 go through graphify's own AST extractor.
Run from the repo root: python tools/graphify_code.py  ->  graphify-out/<view>/graph.html
"""
import re
import subprocess
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from os.path import commonprefix
from pathlib import Path

from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.export import to_html, to_json
from graphify.extract import extract
from graphify.report import generate

AST_EXT = {'.py', '.c', '.h', '.sh', '.ps1'}
MODEL_EXT = {'.mdl', '.slx'}
CONTROLLERS = ('Map', 'PID', 'MapPID')
SKIP = ('PIL/f411/Drivers/', 'PIL/results/', 'tools/handoff')  # vendor code, outputs
# dropped from the thesis (VDB, driver model, PIDLag) and unit tests
DROPPED = re.compile(r'^Model/VDB/|/Driver/|/PIDLag/|/test_(?!ctrl_ecu|pil_ecu)'
                     r'|make_fig_thesis_ch5_b|make_fig_thesis_ch[23]\.m|Model_Map_mod')  # figures no longer in the thesis
# shortcut: hand-kept list, update it when the thesis gains or loses a result
ENTRIES = re.compile('|'.join([
    # models and controllers of chapters 2-3
    r'^Model/original/.*/(build_\w+|load_\w+|make_\w+|calibrate_map|design_leadlag)\.m$',
    r'^Model/original/.*\.(mdl|slx)$', r'^Model/shared/Sim/script/build_closed_loop\.m$',
    # chapter 4: parameter search, scoring cases, friction, trail sensitivity, review checks
    r'/(run_map2_grid|select_map2_pareto|run_pid_grid|select_pid_pareto|run_mappid_grid|select_mappid_pareto)\.m$',
    r'/(compare_pareto_common|export_ssw_signals|run_friction_check|run_review_checks|run_hold_check)\.m$',
    r'/(robust2_run|robust2_summarize_sweep|robust2_check)\.m$',
    # chapter 5: Golf VII data, PIL in ECU mode on the STM32F411
    r'/(run_golf_b|run_golf_review)\.m$',
    r'^PIL/matlab/(run_pil_ecu|analyze_pil_ecu|check_pil_ecu_board|export_ctrl_params|build_rt_mex|test_ctrl_ecu|test_pil_ecu_mil)\.m$',
    r'^PIL/(c|f411/Core)/', r'^PIL/models/', r'^PIL/setup_pil\.m$',
    # figures, tables and document build
    r'^tools/(make_fig_thesis_(ch2\.py|ch2_leadlag|ch2_trail\.m|ch2_eqs_drawio|ch3_diagrams|ch3_mapsteps|ch4\.m|ch4_resp|pil_ecu|5_1)'
    r'|make_table_ch4_sensitivity|make_tables_thesis_pil_ecu|make_fig_stm32_photo|build_thesis|txt2docx)',
]))


def collect():
    root = Path(__file__).resolve().parent.parent
    listed = subprocess.run(['git', '-c', 'core.quotepath=off', 'ls-files', '-co', '--exclude-standard',
                             'Model', 'PIL', 'tools'],
                            cwd=root, capture_output=True, text=True, encoding='utf-8', check=True).stdout.splitlines()
    files = [f for f in listed if not f.startswith(SKIP) and (root / f).is_file()]
    ast_files = [f for f in files if Path(f).suffix in AST_EXT]
    own = [f for f in files if Path(f).suffix in MODEL_EXT | {'.m'}
           or (f.endswith('.json') and f.startswith('Model/shared/data/'))]

    data = extract([root / f for f in ast_files], root=root, cache_root=root)

    ids = {}
    for f in ast_files:  # reuse the AST file node so MATLAB links and AST links meet
        for n in data['nodes']:
            if str(n.get('source_file', '')).replace('\\', '/') == f and n['label'] == Path(f).name:
                ids[f] = n['id']
    for f in own:
        ids[f] = 'ml_' + re.sub(r'\W', '_', f)
        data['nodes'].append({'id': ids[f], 'label': Path(f).name, 'file_type': 'code', 'source_file': f})

    functions, models, datafiles = defaultdict(list), defaultdict(list), defaultdict(list)
    for f in own:
        p = Path(f)
        if p.suffix == '.m':
            functions[p.stem].append(f)
        elif p.suffix == '.json':
            datafiles[p.name].append(f)
        else:
            models[p.stem].append(f)

    for f in files:
        if f not in ids or Path(f).suffix in MODEL_EXT | {'.json'}:
            continue
        text = (root / f).read_text(encoding='utf-8', errors='replace')
        if f.endswith('.m'):
            text = re.sub(r'(?m)^\s*%.*$|(?<=;)\s*%.*$', '', text)
        words = set(re.findall(r'\b[A-Za-z]\w*\b', text))
        strings = set(re.findall(r"['\"]([\w.]+)['\"]", text))
        found = [('calls', functions[w]) for w in words & functions.keys()]
        # 'Map' or 'PID' alone is usually a controller name, not the model: for names without "_"
        # require an extension or a load_system/open_system call
        opened = set(re.findall(r"(?:load_system|open_system)\(\s*['\"](\w+)['\"]", text))
        found += [('references', v) for k, v in models.items()
                  if {k + '.mdl', k + '.slx'} & strings or k in opened or ('_' in k and k in strings)]
        found += [('reads', datafiles[s]) for s in strings & datafiles.keys()]
        for relation, targets in found:
            # shortcut: same name in several folders -> closest path wins, no MATLAB path order
            target = max(targets, key=lambda t: len(commonprefix([t, f])))
            if target != f:
                data['edges'].append({'source': ids[f], 'target': ids[target], 'relation': relation,
                                      'confidence': 'INFERRED', 'source_file': f, 'weight': 1.0})

    return root, files, data, ids


def closure(files, data, entries):
    """Entry files plus everything they reach."""
    src = {n['id']: str(n.get('source_file') or '').replace('\\', '/') for n in data['nodes']}
    uses = defaultdict(set)
    for e in data['edges']:
        a, b = src.get(e['source']), src.get(e['target'])
        if a and b and a != b:
            uses[a].add(b)
    todo, keep = list(entries), set()
    while todo:
        f = todo.pop()
        if f not in keep:
            keep.add(f)
            todo += [t for t in uses[f] if t in files and not DROPPED.search(t)]
    nodes = [n for n in data['nodes'] if src[n['id']] in keep]
    alive = {n['id'] for n in nodes}
    edges = [e for e in data['edges'] if e['source'] in alive and e['target'] in alive]
    return keep, {**data, 'nodes': nodes, 'edges': edges}


def model_systems(path):
    """XML parts of a text-format .mdl, keyed by system name."""
    parts = re.split(r'__MWOPC_PART_BEGIN__ (\S+)\r?\n', path.read_text(encoding='utf-8', errors='replace'))
    return {Path(name).stem: ET.fromstring(body.strip()) for name, body in zip(parts[1::2], parts[2::2])
            if re.fullmatch(r'/simulink/systems/system_\w+\.xml', name)}


def prop(element, name):
    return next((p.text for p in element.findall('P') if p.get('Name') == name), None)


def port_names(systems, block, kind):
    ref = block.find('System')
    if ref is None:
        return {}
    ports = [b for b in systems[ref.get('Ref')].findall('Block') if b.get('BlockType') == kind]
    return {int(prop(b, 'Port') or 1): b.get('Name') for b in ports}


def wiring(systems):
    """(source block, output port, destination block, input port) of the closed loop."""
    loop = max(systems.values(), key=lambda s: sum(b.get('BlockType') == 'SubSystem' for b in s.findall('Block')))
    blocks = {b.get('SID'): b for b in loop.findall('Block')}
    links = []
    for line in loop.findall('Line'):
        source = next(p.text for p in line.findall('P') if p.get('Name') == 'Src')
        for p in line.iter('P'):
            if p.get('Name') == 'Dst':
                links.append((source.split('#'), p.text.split('#')))
    goto = {prop(blocks[d[0]], 'GotoTag'): s for s, d in links if blocks[d[0]].get('BlockType') == 'Goto'}
    feeds = {d[0]: s for s, d in links}
    for (sid, out), (did, inp) in links:
        # walk back through From tags and in-line blocks (delay, gain) to the real source block
        while blocks[sid].get('BlockType') not in ('SubSystem', 'Inport'):
            if blocks[sid].get('BlockType') == 'From':
                sid, out = goto[prop(blocks[sid], 'GotoTag')]
            elif sid in feeds:
                sid, out = feeds[sid]
            else:
                break
        s, d = blocks[sid], blocks[did]
        if d.get('BlockType') != 'SubSystem':
            continue  # logging and Goto blocks
        o, i = int(out.split(':')[1]), int(inp.split(':')[1])
        yield (s.get('Name'), port_names(systems, s, 'Outport').get(o, s.get('Name')),
               d.get('Name'), port_names(systems, d, 'Inport').get(i, str(i)))


def interface(root):
    nodes, edges, rows = {}, {}, defaultdict(set)
    for ctrl in CONTROLLERS:
        model = f'Model/original/Controllers/{ctrl}/Model_{ctrl}.mdl'

        def node(key, label):
            nodes.setdefault(key, {'id': key, 'label': label, 'file_type': 'code', 'source_file': model})
            return key

        def edge(a, b, relation):
            edges[a, b] = {'source': a, 'target': b, 'relation': relation, 'confidence': 'EXTRACTED',
                           'source_file': model, 'weight': 1.0}

        for sblock, sport, dblock, dport in wiring(model_systems(root / model)):
            signal = node(f'sig_{sblock}_{sport}', sport)
            if sblock != sport:  # a model input is its own signal
                edge(node(f'blk_{sblock}', f'[{sblock}]'), signal, 'outputs')
            edge(signal, node(f'blk_{dblock}', f'[{dblock}]'), f'input {dport}')
            rows[dblock].add(f'{dport} <- {sblock}.{sport}' if sblock != sport else f'{dport} <- model input {sport}')
    assert all(c in rows and any(f'<- {c}.' in v for v in rows['Actuator']) for c in CONTROLLERS), 'wiring not found'
    table = '# Interface of the closed-loop models\n\n| Block | Inputs (port <- source) |\n|---|---|\n'
    table += ''.join(f'| {b} | {"; ".join(sorted(v))} |\n' for b, v in sorted(rows.items()))
    return {'nodes': list(nodes.values()), 'edges': list(edges.values())}, table


def export(root, view, data, report_extra, files):
    out = root / 'graphify-out' / view
    out.mkdir(parents=True, exist_ok=True)
    G = build_from_json(data, root=root, directed=True)
    communities = cluster(G)
    labels = {}
    for cid, members in communities.items():
        paths = [str(G.nodes[n].get('source_file') or '').replace('\\', '/') for n in members]
        folder = Counter(str(Path(p).parent.as_posix()) for p in paths if p).most_common(1)
        labels[cid] = folder[0][0] if folder else f'Community {cid}'
    cohesion = score_all(G, communities)
    detection = {'total_files': len(files), 'total_words': 0, 'warning': None, 'files': {'code': files}}
    report = generate(G, communities, cohesion, labels, god_nodes(G), surprising_connections(G, communities),
                      detection, {'input': 0, 'output': 0}, str(root),
                      suggested_questions=suggest_questions(G, communities, labels))
    report += report_extra
    (out / 'GRAPH_REPORT.md').write_text(report, encoding='utf-8')
    to_json(G, communities, str(out / 'graph.json'), force=True, community_labels=labels)
    to_html(G, communities, str(out / 'graph.html'), community_labels=labels)
    (out / 'files_used.txt').write_text('\n'.join(sorted(files)) + '\n', encoding='utf-8')
    print(f'{view}: {len(files)} files, {G.number_of_nodes()} nodes, {G.number_of_edges()} edges')


def main():
    root, files, data, ids = collect()
    name = {v: k for k, v in ids.items()}
    entries = [f for f in files if ENTRIES.search(f) and not DROPPED.search(f)]
    views = {c: [f for f in entries if f.startswith(f'Model/original/Controllers/{c}/')] for c in CONTROLLERS}
    views['PIL'] = [f for f in entries if f.startswith('PIL/') or re.match(r'tools/\w*pil', f)]
    for view, start in views.items():
        keep, graph = closure(files, data, start)
        assert keep and not any(DROPPED.search(f) for f in keep), view
        used = Counter(e['target'] for e in graph['edges'] if str(e['target']).startswith('ml_'))
        # graphify's report ignores file-level nodes, which is all MATLAB has: list them here
        extra = '\n\n## MATLAB: most used files (number of files that use them)\n'
        extra += ''.join(f'- {n}: `{name[t]}`\n' for t, n in used.most_common(20))
        export(root, view, graph, extra, sorted(keep))
    graph, table = interface(root)
    export(root, 'Interface', graph, '\n\n' + table,
           [f'Model/original/Controllers/{c}/Model_{c}.mdl' for c in CONTROLLERS])
    (root / 'graphify-out' / 'Interface' / 'interface.md').write_text(table, encoding='utf-8')


if __name__ == '__main__':
    main()

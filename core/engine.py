"""AXIODU FPCM v0.3.1: deterministic classification of agent-supplied evidence.
Python 3.10+, standard library only. No access to chat or external sources.
"""
import argparse
import hashlib
import json
import sys
from copy import deepcopy
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import ExitStack

from report import md

LEVEL = {'high': 3, 'medium': 2, 'low': 1, 'unknown': 0}
FEAS_ORDER = {'possible': 0, 'impossible': 1, 'unknown': 2}
COVER = {'met', 'unmet', 'unknown'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def check_level(value, label):
    require(isinstance(value, str) and value in LEVEL, f'{label}: expected high, medium, low, or unknown')


def check_options(options, requirements, label):
    require(isinstance(options, list), f'{label}: expected list')
    ids = set()
    for o in options:
        require(isinstance(o, dict), f'{label}: option must be object')
        oid = o.get('id')
        require(nonempty(oid) and oid.strip() not in ids, f'{label}: missing or duplicate option id')
        ids.add(oid.strip())
        require(nonempty(o.get('description')) and nonempty(o.get('evidence')), f'{label}/{oid}: description and evidence required')
        feasibility = o.get('feasibility')
        require(isinstance(feasibility, str) and feasibility in FEAS_ORDER, f'{label}/{oid}: invalid feasibility')
        check_level(o.get('risk'), f'{label}/{oid} risk')
        c = o.get('coverage')
        require(isinstance(c, dict) and set(c) == set(requirements), f'{label}/{oid}: coverage must include every requirement exactly once')
        require(all(isinstance(v, str) and v in COVER for v in c.values()), f'{label}/{oid}: invalid coverage value')


def state(option):
    c = option['coverage'].values()
    if option['feasibility'] == 'impossible' or 'unmet' in c:
        return 'not_adequate'
    if option['feasibility'] == 'unknown' or 'unknown' in c:
        return 'unknown'
    return 'adequate'


def ordered(options):
    return sorted(options, key=lambda o: FEAS_ORDER[o['feasibility']])


def choose(options, *, preview=True):
    """Proposed v0.1.0 policy: prefer known lower risk; do not break ties arbitrarily."""
    eligible = [o for o in options if state(o) == 'adequate']
    if eligible and any(state(o) == 'unknown' for o in options):
        return None, 'unknown_competitor'
    known = [o for o in eligible if o['risk'] != 'unknown']
    if not known:
        return None, 'risk_unknown' if eligible else 'no_adequate_option'
    if not preview:
        if len(eligible) > 1:
            return None, 'selection_requires_approval'
        return known[0], 'sole_adequate_option'
    best = min(LEVEL[o['risk']] for o in known)
    candidates = [o for o in known if LEVEL[o['risk']] == best]
    if len(candidates) != 1:
        return None, 'equal_risk_options'
    if any(o['risk'] == 'unknown' for o in eligible):
        return None, 'risk_comparison_incomplete'
    return candidates[0], 'selected_by_proposed_policy'


def analyze(data, *, direct_only=False, preview=True):
    require(isinstance(data, dict) and isinstance(data.get('problems'), list), 'problems list required')
    require(nonempty(data.get('scope')), 'scope is required')
    seen = set()
    rows = []
    for p in data['problems']:
        require(isinstance(p, dict), 'problem must be object')
        pid = p.get('id')
        require(nonempty(pid) and pid.strip() not in seen, 'missing or duplicate problem id')
        seen.add(pid.strip())
        require(nonempty(p.get('description')) and nonempty(p.get('evidence')), f'{pid}: description and evidence required')
        check_level(p.get('priority'), f'{pid} priority')
        req = p.get('requirements')
        require(isinstance(req, list) and bool(req) and all(nonempty(x) for x in req) and len({item.strip() for item in req}) == len(req), f'{pid}: unique mandatory requirements required')
        direct = p.get('solutions')
        check_options(direct, req, f'{pid} solutions')
        exhausted = p.get('direct_search_exhausted')
        require(isinstance(exhausted, bool), f'{pid}: direct_search_exhausted must be boolean')
        exhaustion_evidence = p.get('exhaustion_evidence', '')
        require(isinstance(exhaustion_evidence, str), f'{pid}: exhaustion_evidence must be text')
        if exhausted:
            require(nonempty(exhaustion_evidence), f'{pid}: evidence of exhaustion required')
        direct = ordered(direct)
        status = [state(o) for o in direct]
        d = p.get('dilemma')
        if direct_only:
            require(d is None, f'{pid}: direct stage cannot contain dilemmas or alternatives')
        if d is not None:
            require(isinstance(d, dict) and nonempty(d.get('description')) and nonempty(d.get('evidence')),
                    f'{pid}: dilemma description and evidence required')
            check_level(d.get('priority'), f'{pid} dilemma priority')
            check_options(d.get('alternatives'), req, f'{pid} alternatives')
        selected, reason = None, 'awaiting_direct_assessment'
        active_alternatives = []
        if 'adequate' in status:
            route = 'problem_solved'
            if not direct_only:
                selected, reason = choose(direct, preview=preview)
        elif 'unknown' in status or not exhausted:
            route = 'pending'
        else:
            route = 'dilemma'
            if not direct_only:
                require(d is not None, f'{pid}: dilemma required after direct search exhaustion')
                active_alternatives = ordered(d['alternatives'])
                selected, reason = choose(active_alternatives, preview=preview)
        preliminary = None
        if reason == 'unknown_competitor':
            pool = direct if route == 'problem_solved' else active_alternatives
            adequate = [option['id'] for option in pool if state(option) == 'adequate']
            if len(adequate) == 1:
                preliminary = adequate[0]
        rows.append({'id':pid, 'description':p['description'], 'evidence':p['evidence'],
                     'priority':p['priority'], 'requirements':req, 'solutions':direct,
                     'direct_search_exhausted':exhausted,
                     'exhaustion_evidence':exhaustion_evidence,
                     'route':route, 'dilemma': {'description':d['description'], 'priority':d['priority'], 'evidence':d['evidence'], 'alternatives':active_alternatives} if route=='dilemma' and not direct_only else None,
                     'preliminary_candidate': preliminary, 'selection':selected, 'selection_reason':reason})
    rows.sort(key=lambda p: -LEVEL[p['priority']])
    dilemmas = sorted([p for p in rows if p['route']=='dilemma'], key=lambda p: -LEVEL[p['dilemma']['priority']] if p['dilemma'] else 0)
    selections = [dict(problem_id=p['id'], route=p['route'], option=p['selection']) for p in rows if p['selection'] is not None]
    ratio = len(selections) / len(rows) if rows else None
    all_covered = ratio == 1
    known_risks = [LEVEL[s['option']['risk']] for s in selections]
    highest_risk = max(known_risks) if all_covered else None
    max_risk = next((key for key, level in LEVEL.items() if level == highest_risk), None)
    return deepcopy({'scope':data['scope'], 'problems':rows, 'dilemma_order':[p['id'] for p in dilemmas],
            'summary':{'problems':len(rows), 'direct_routes':sum(p['route']=='problem_solved' for p in rows), 'dilemmas':len(dilemmas), 'pending_classification':sum(p['route']=='pending' for p in rows), 'selected':len(selections), 'completeness_ratio':ratio},
            'path':{'status':'complete_candidate' if all_covered else 'incomplete', 'steps':selections,
                    'max_individual_risk':max_risk, 'completeness_ratio':ratio,
                    'selection_policy':'experimental_replay' if preview else 'operational',
                    'note': ('Proposed selection policy; not an execution approval or a joint-risk calculation.'
                             if preview else 'With multiple adequate options, selection requires approval.')}})



def knowledge_snapshot(data):
    # Risks can be assessed after the gate. The direct evidence and classification are fixed.
    snapshot = deepcopy(data)
    require(isinstance(snapshot, dict) and isinstance(snapshot.get('problems'), list), 'problems list required')
    for problem in snapshot['problems']:
        require(isinstance(problem, dict), 'problem must be object')
        problem.pop('dilemma', None)
        if problem.get('direct_search_exhausted') is False:
            problem.setdefault('exhaustion_evidence', '')
        solutions = problem.get('solutions')
        require(isinstance(solutions, list), 'solutions must be a list')
        for option in solutions:
            require(isinstance(option, dict), 'solution must be object')
            option['risk'] = 'unknown'
    return snapshot


def direct_gate(data):
    result = analyze(data, direct_only=True, preview=False)
    payload = json.dumps(knowledge_snapshot(data), sort_keys=True, ensure_ascii=True, allow_nan=False)
    return {
        'protocol': 'axiodu-fpcm/v0.3.1',
        'knowledge_sha256': hashlib.sha256(payload.encode('ascii')).hexdigest(),
        'routes': {row['id']: row['route'] for row in result['problems']},
        'dilemma_candidates': result['dilemma_order'],
    }


def analyze_with_gate(data, gate):
    snapshot = knowledge_snapshot(data)
    expected = direct_gate(snapshot)
    require(gate == expected, 'gate does not match knowledge-stage inputs; rerun the direct stage')
    for problem in data['problems']:
        eligible = expected['routes'][problem['id']] == 'dilemma'
        require(eligible or problem.get('dilemma') is None,
                f"{problem['id']}: dilemma or alternatives supplied outside the gate")
    return analyze(data, preview=False)


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, 'duplicate JSON object key')
        obj[key] = value
    return obj


def invalid_constant(_):
    raise ValueError('non-finite JSON number')


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique_object,
                      parse_constant=invalid_constant)


def distinct_paths(paths):
    resolved = [path.resolve() for path in paths]
    for first, second in combinations(resolved, 2):
        same_file = first.exists() and second.exists() and first.samefile(second)
        require(first != second and not same_file, 'input and output paths must be distinct')


def write_outputs(outputs):
    # Stage every requested output before replacing any destination.
    with ExitStack() as stack:
        staged = []
        for path, text in outputs:
            if path is None:
                continue
            if path.exists() and not path.is_file():
                raise ValueError('output destination must be a file')
            directory = stack.enter_context(TemporaryDirectory(dir=path.parent))
            temporary = Path(directory) / 'output'
            temporary.write_text(text, encoding='utf-8', newline='\n')
            staged.append((temporary, path))
        for temporary, path in staged:
            temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--json-out', type=Path)
    parser.add_argument('--report', type=Path)
    stage = parser.add_mutually_exclusive_group(required=True)
    stage.add_argument('--classify-direct', action='store_true', help='save the direct-research gate')
    stage.add_argument('--gate', type=Path, help='verify the saved gate and run final analysis')
    stage.add_argument('--replay', action='store_true', help='replay a fixture using the experimental policy')
    parser.add_argument('--lang', choices=('ar', 'en'), default='ar')
    args = parser.parse_args()
    if args.classify_direct and args.report:
        parser.error('--report requires final analysis or fixture replay')
    try:
        paths = (args.input, args.gate, args.json_out, args.report)
        distinct_paths(path for path in paths if path is not None)
        data = read_json(args.input)
        if args.classify_direct:
            result = direct_gate(data)
        elif args.gate:
            result = analyze_with_gate(data, read_json(args.gate))
        else:
            result = analyze(data)
        content = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
        write_outputs([
            (args.json_out, content),
            (args.report, md(result, args.lang) if args.report else ''),
        ])
        if args.json_out is None and args.report is None:
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stdout.write(content)
    except (OSError, RuntimeError) as exc:
        detail = exc.strerror if isinstance(exc, OSError) else 'path resolution failed'
        parser.exit(2, f'FPCM I/O error: {detail or "operation failed"}\n')
    except ValueError as exc:
        parser.exit(2, f'Invalid input or output: {exc}\n')


if __name__ == '__main__':
    main()

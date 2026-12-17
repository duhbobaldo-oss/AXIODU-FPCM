import argparse
from copy import deepcopy
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter
import tracemalloc


def ms(call):
    samples = []
    for _ in range(3):
        start = perf_counter()
        call()
        samples.append((perf_counter() - start) * 1000)
    return round(median(samples), 3)


parser = argparse.ArgumentParser()
parser.add_argument('core', type=Path)
parser.add_argument('--new', action='store_true')
args = parser.parse_args()
sys.path.insert(0, str(args.core.resolve()))
import engine

example = json.loads((Path(__file__).parent/'axiodu-fpcm-core/example.json').read_text(encoding='utf8'))
print('cases,analysis_ms,gate_validation_ms,approval_validation_ms,conflict_index_ms,report_ms,final_plus_report_ms,peak_python_mib', flush=True)
for size in (100, 1000, 4000, 10000):
    data = {'scope': example['scope'], 'problems': []}
    for i in range(size):
        row = deepcopy(example['problems'][0])
        row['id'] = f'P-{i:05}'
        for option in row['dilemma']['alternatives']:
            option.update(feasibility='possible', risk='low', coverage=dict.fromkeys(row['requirements'], 'met'))
        data['problems'].append(row)
    snapshot = engine.knowledge_snapshot(data)
    gate = engine.direct_gate(snapshot)
    kwargs = {}
    approval_ms = conflict_ms = ''
    if args.new:
        binding = engine.analyze_with_gate(data, gate)['audit_binding']
        records = [dict(problem_id=row['id'], approved_option=row['dilemma']['alternatives'][0]['id'],
                        source='Synthetic approval') for row in data['problems']]
        endpoints = [{'problem_id': r['problem_id'], 'option_id': r['approved_option']} for r in records]
        edges = [dict(left=a, right=b, evidence='Synthetic capacity conflict') for a, b in zip(endpoints, endpoints[1:])]
        approvals = dict(binding=binding, approvals=records)
        conflicts = dict(binding=binding, conflicts=edges)
        kwargs = dict(approvals=approvals, conflicts=conflicts)
        selection_only = engine.analyze_with_gate(data, gate, approvals=approvals)
        def validate_approvals():
            index = engine.approval_index(approvals, binding)
            for row in data['problems']:
                engine.apply_approval(row['id'], row['dilemma']['alternatives'], index[row['id']])
        approval_ms = ms(validate_approvals)
        conflict_ms = ms(lambda: engine.path_integrity(selection_only, conflicts, binding))
    result = engine.analyze_with_gate(data, gate, **kwargs)
    analyze_ms = ms(lambda: engine.analyze(data, preview=False))
    gate_ms = ms(lambda: engine.direct_gate(snapshot))
    render_ms = ms(lambda: engine.md(result))
    workload = lambda: engine.md(engine.analyze_with_gate(data, gate, **kwargs))
    final_ms = ms(workload)
    tracemalloc.start()
    workload()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(size, analyze_ms, gate_ms, approval_ms, conflict_ms, render_ms, final_ms,
          round(peak / 1024**2, 3), sep=',', flush=True)

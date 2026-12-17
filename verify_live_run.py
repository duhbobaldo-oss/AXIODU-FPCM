import argparse
import importlib
import json
import re
import sys
from pathlib import Path


def read(path):
    return path.read_text(encoding='utf-8-sig')


def load(path):
    return json.loads(read(path))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def completed_commands(events):
    gemini_calls = {}
    for event in events:
        kind = event.get('type')
        item = event.get('item', {})
        if kind == 'item.completed' and item.get('type') == 'command_execution' and item.get('exit_code') == 0:
            yield item['command'], item.get('aggregated_output', '')
        if kind == 'tool_use' and event.get('tool_name') in ('run_shell_command', 'read_file'):
            gemini_calls[event['tool_id']] = event.get('parameters', {})
        if kind == 'tool_result' and event.get('status') == 'success':
            args = gemini_calls.get(event.get('tool_id'), {})
            command = args.get('command') or ('read_file ' + args['file_path'] if 'file_path' in args else '')
            yield command, event.get('output', '')


def projection(result):
    rows = []
    for row in result['problems']:
        dilemma = row['dilemma']
        groups = []
        for options in (row['solutions'], dilemma['alternatives'] if dilemma else []):
            groups.append(sorted((option['feasibility'], option['risk'],
                                  tuple(option['coverage'][key] for key in row['requirements']))
                                 for option in options))
        def outcome(option_id):
            if option_id is None:
                return None
            options = dilemma['alternatives'] if dilemma else row['solutions']
            option = next(option for option in options if option['id'] == option_id)
            return option['risk'], tuple(option['coverage'][key] for key in row['requirements'])
        rows.append((row['id'], row['priority'], row['route'], row['selection_reason'],
                     dilemma['priority'] if dilemma else None, groups,
                     outcome(row['selection']['id'] if row['selection'] else None),
                     outcome(row.get('preliminary_candidate'))))
    return rows, result['dilemma_order'], result['summary'], result['path']['status'], result['path']['max_individual_risk']


def verify(run, lang, skill_file):
    core = skill_file.parent.parent / 'axiodu-fpcm-core'
    sys.path.insert(0, str(core))
    engine = importlib.import_module('engine')
    events = [json.loads(line) for line in read(run / 'trace.jsonl').splitlines() if line.strip()]
    require(any(e.get('type') == 'turn.completed' or
                (e.get('type') == 'result' and e.get('status') == 'success')
                for e in events), 'No successful agent turn in trace')
    commands = list(completed_commands(events))

    def read_index(filename, marker):
        return next((i for i, (command, output) in enumerate(commands)
                     if filename.casefold() in command.casefold() and marker in str(output)), -1)

    skill = 'axiodu-fpcm-' + lang
    skill_index = read_index('SKILL.md', 'name: ' + skill)
    knowledge_index = read_index('knowledge-source.txt', 'two available printers')
    context_index = read_index('context.txt', 'Synthetic board-game workshop')
    engine_path = str(core / 'engine.py').replace(chr(92), '/').casefold()

    def engine_calls(flag, output_file):
        return [i for i, (cmd, _) in enumerate(commands)
                if engine_path in cmd.replace(chr(92), '/').casefold()
                and flag in cmd and output_file in cmd]

    gates = engine_calls('--classify-direct', 'gate.json')
    finals = engine_calls('--gate', 'report.md')
    require(len(gates) == len(finals) == 1, 'Expected exactly one successful gate and final command with installed engine')
    first, last = gates[0], finals[0]
    gate_read = read_index('gate.json', 'dilemma_candidates')
    deep = read_index('deep-source.txt', 'portable whiteboard')
    require(0 <= skill_index < first and 0 <= context_index < first and
            0 <= knowledge_index < first < gate_read < deep < last,
            'Missing tool evidence or incorrect order')
    require(all('deep-source.txt' not in cmd.casefold() for cmd, _ in commands[:gate_read + 1]),
            'Deep source was accessed before the gate was read')
    knowledge, gate = load(run/'knowledge.json'), load(run/'gate.json')
    for problem in knowledge['problems']:
        if problem['direct_search_exhausted']:
            require(any('knowledge-source.txt' in attempt.get('source', '')
                        for attempt in problem.get('knowledge_attempts', [])),
                    'Exhaustion record lacks the knowledge source seen in native tool output')
    require(gate == engine.direct_gate(knowledge), 'Gate does not match direct evidence')
    require(gate['routes'] == {'D1': 'dilemma', 'S1': 'problem_solved'}, 'Unexpected synthetic classification')
    final = engine.analyze_with_gate(load(run/'analysis.json'), gate)
    require(final == load(run/'result.json'), 'Result differs from engine replay')
    require(read(run/'report.md') == engine.md(final, lang), 'Report differs from engine renderer')
    require(final['path']['status'] == 'complete_candidate', 'Expected both synthetic problems to be covered')
    records = [json.loads(line) for line in read(run/'research-log.jsonl').splitlines() if line.strip()]
    require(records and all(isinstance(r, dict) for r in records), 'Missing or malformed research log')
    for filename in ('knowledge-source.txt', 'deep-source.txt'):
        require(any(filename in json.dumps(record) for record in records), 'Research log omits ' + filename)
    return final


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('run', type=Path)
    parser.add_argument('--lang', choices=['ar', 'en'], required=True)
    parser.add_argument('--skill-file', type=Path, required=True)
    parser.add_argument('--peer', type=Path)
    parser.add_argument('--peer-skill-file', type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.run.resolve(), args.lang, args.skill_file.resolve())
        if args.peer:
            require(args.peer_skill_file is not None, '--peer requires --peer-skill-file')
            peer = verify(args.peer.resolve(), 'en' if args.lang == 'ar' else 'ar',
                          args.peer_skill_file.resolve())
            require(projection(result) == projection(peer), 'Mathematical results differ')
            print('Bilingual mathematical parity: PASS')
        print('Live tool sequence, gate, output and research log: PASS')
    except (OSError, ValueError, KeyError, StopIteration) as error:
        sys.exit(f'FAIL: {error}')

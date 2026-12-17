---
name: axiodu-fpcm-en
description: Apply Four-Pillar Crisis Management in English to accumulated project problems using gated direct and deep research.
---

# AXIODU FPCM v0.3.1

Developed, presented and published by [AXIODU](https://axiodu.com/)

Use the absolute SKILL.md path supplied by the skill loader. The engine, schema.json and MODEL.md are in axiodu-fpcm-core alongside the installed skill directory. Use quoted absolute paths from any workspace. Report preliminary candidate risk, including unknown risk when applicable. Preliminary candidates stay outside the final path.

1. Read available context. Deduplicate problems, cite evidence, identify mandatory requirements and sort by documented priority.
2. Conduct Knowledge Research on direct solutions only using context, tools and available sources. Produce a solutions table and knowledge.json without dilemma. Assess feasibility and every requirement. Document search exhaustion and its limits. Use unknown for missing evidence.
3. Run the first command below and read gate.json. Rank only authorized dilemma candidates by documented dilemma priority. Stop on gate failure. Skip deep research for an empty candidate list.
4. Use the strongest available research tools only for authorized dilemmas. Cross-check independent sources, constraints and counterevidence. Create the alternatives table. Record unavailable tools and incomplete searches honestly.
5. Assess risks for both tables from evidence. Copy knowledge.json to analysis.json, adding dilemmas and alternatives only for gated cases. Direct risk may change. Re-run the gate after any other material change. Run the second command and check the report, proposed path and gaps.
6. Throughout the run append one JSON object per event to a separate research-log.jsonl with time, stage, case, tool, source, finding and limits. Verify against tool traces and sources. Keep the log outside gate inputs.

A sole adequate option with an unresolved competitor stays preliminary outside q. Present multiple adequate options for comparison. Never default to lowest risk.

```powershell
$skillsRoot = Split-Path -Parent (Split-Path -Parent $skillFile)
$engine = Join-Path $skillsRoot "axiodu-fpcm-core/engine.py"
python -B "$engine" knowledge.json --classify-direct --json-out gate.json
python -B "$engine" analysis.json --gate gate.json --lang en --json-out result.json --report report.md
```

K = feasibility ∧ all(requirements met) ∈ {1, 0, ?}  
D ⇔ exhausted ∧ ∀ direct options K = 0  
q = selected / problems (null if empty)

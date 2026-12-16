<p align="center"><img src="assets/axiodu-fpcm-banner.webp" alt="AXIODU FPCM v0.3.1 — Problems, Solutions, Dilemmas, Alternatives" width="1080"></p>

# AXIODU FPCM v0.3.1 — Preview

[العربية](README.ar.md) · [Releases](../../releases) · [AXIODU](https://axiodu.com/)

AXIODU FPCM is an AI agent skill powered by a deterministic mathematical engine, designed to analyze accumulated project crises, identify direct solutions, classify unresolved dilemmas, discover structural alternatives, assess risks, and construct unified response paths.

Developed, presented and published by **AXIODU**.

## Four pillars and the mathematical gate

| Pillar or component | What it does |
|---|---|
| P — Problems | Identifies accumulated problems, requirements and priorities |
| S — Solutions | Uses knowledge research to find and evaluate direct treatments |
| D — Dilemmas | Passes a case to deep research once direct search is exhausted and all known direct options are inadequate |
| A — Alternatives | Uses deep research to evaluate structural alternatives for eligible dilemmas |
| Shared engine | Applies feasibility, coverage and risk rules to supplied evidence |
| Research log and reporting | Tracks evidence externally and emits JSON and Markdown reports |
| Arabic and English skills | Provide two language entry points to the shared core |

`K(x) = feasibility(x) ∧ all(required coverage) ∈ {1, 0, ?}`
`D ⇔ exhausted ∧ ∀ direct options s, K(s) = 0`
`q = selected / problems`, or `null` for an empty problem set.

Identical inputs produce identical mathematical results. Evidence quality and research depend on the agent. The engine records ordinal risk as low, medium, high or unknown. A sufficient option with an unresolved competitor remains preliminary and stays outside q. [Model](core/MODEL.md) · [Protocol](research/README.md)

## Install and run

1. Install Python 3.10 or newer and PowerShell for the Windows installer.
2. Clone the repository or extract the release ZIP. From the package root run `./install.ps1` and reload the agent.
3. Invoke the skill once and describe the case.

```text
$axiodu-fpcm-en

Apply Four-Pillar Crisis Management to the current project context.
```

The Windows installer places the shared engine in `<skills-root>/axiodu-fpcm-core` next to both skills. Use `-SkillsRoot` to choose a directory supported by the agent. For a manual installation, copy the two skill directories and copy `core/` beside them as `axiodu-fpcm-core`. Invocation and discovery vary by agent.

### Standalone engine and tests

From the package root, run the gate first and read `gate.json`.

```sh
python -B core/engine.py examples/knowledge.json --classify-direct --json-out gate.json
python -B core/engine.py core/example.json --gate gate.json --lang en --json-out result.json --report report.md
python -B -m unittest discover -s core -q
python -B benchmarks/benchmark.py
```

Use `--lang ar` for Arabic Markdown and keep the same mathematical inputs. Read `result.json` for the decisions and `report.md` for the narrative. If installation fails, verify Python and check the three sibling directories in the configured skills root. If gate validation fails, regenerate it after any material direct-research edit. For a live synthetic trace, use `./run_live.ps1 -Provider codex -Language en -OutputRoot ./runs` in an authorized workspace. Keep traces and private reports local. [Research log format](research/README.md)

## AI Agent Compatibility

| Agent | Evidence status |
|---|---|
| OpenAI Codex | Practically tested. Partial end-to-end validation |
| Gemini CLI | Pending validation |
| Claude Code | To be verified |
| Cursor | To be verified |
| GitHub Copilot | To be verified |
| OpenCode | To be verified |
| Other AI agents | Requires verification |

Agents need access to read context and files, research evidence and invoke Python. Compatibility is evaluated per environment and per permission configuration.

## Engineering Performance & Validation

| Metric | Result |
|---|---:|
| Current version | v0.3.1 |
| Automated tests | 39/39 passed |
| Test pass rate | 100% |
| Languages | Arabic / English |
| Python | 3.10+ |
| Mathematical engine | Deterministic |
| Research modes | 2 |
| Methodology pillars | 4 |
| Shared core | 1 |

Current v0.3.1 benchmark on Windows with Python 3.15.2, median of seven repetitions.

| Cases | Direct gate | Gated analysis | Markdown EN | Markdown AR |
|---:|---:|---:|---:|---:|
| 4,000 | 139.198 ms | 356.815 ms | 91.085 ms | 89.797 ms |

Historical v0.1.1 Markdown report-generation measurement.

| Synthetic cases | Original Markdown | Optimized Markdown | Reduction | Speedup |
|---:|---:|---:|---:|---:|
| 4,000 | 387.158 ms | 71.064 ms | 81.65% | 5.45× |

Both benchmarks use synthetic workloads. Timings exclude agent research and reasoning. Reproduce the current benchmark with `python -B benchmarks/benchmark.py`. [Validation notes](docs/validation-original.md)

## Rights

AXIODU retains rights in the project. No public software license has been approved for this preview.

# AXIODU FPCM v0.3.1

**Status: PARTIAL**

- `./v0.3.1/install.ps1 -SkillsRoot 'validation 031/مهارات مشتركة'` installed both skills and one shared engine.
- `python -B -m unittest -q` in the extracted shared core passed 39 tests. This includes release identity checks and inherited engine tests.
- The installed engine was invoked from `مشروع عربي` and `English project with spaces` with `--classify-direct --json-out gate.json` and then `--gate gate.json --lang ar` or `--lang en`, with JSON and Markdown outputs. Both reports were generated. The result JSON files were byte-identical for the same input.
- Each language was attempted with `./v0.3.1/run_live.ps1 -Provider codex -Language ar` or `-Language en`, with the staging skills root and local evidence output root. The native process started both agent sessions. Their tool policies refused file reads and writes. The verifier rejected both traces because gate and final tool executions were absent.
- Gemini English exited 55 before executing tools because the directory was untrusted. Automatic approval review rejected Gemini Arabic due to potential external access to project source. No successful independent agent run was observed.
- `graphify query direct_gate --graph v0.3.0/core/graphify-out/graph.json --budget 130` confirmed the inherited path between direct classification and final analysis. The report now exposes preliminary risk without adding it to the final path.

The provider traces are stored outside this release in the workspace validation directory. Live bilingual parity and end-to-end evidence sequencing remain unverified.

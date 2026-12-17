# Graph Report - v0.4.0  (2026-12-17)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 331 nodes · 564 edges · 27 communities (16 shown, 11 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8d5d9ad4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- json
- analyze
- binding
- DecisionsAndEvidence
- engine.py
- verify
- binding
- Fixes
- properties
- md
- AXIODU FPCM — النموذج الرياضي التأسيسي (v0.4.0)
- تقرير AXIODU FPCM
- AXIODU FPCM report
- تقرير AXIODU FPCM
- AXIODU FPCM report
- AXIODU FPCM v0.4.0 — تقرير التحقق الهندسي
- AXIODU FPCM v0.4.0
- .test_install_run_remove
- axiodu-fpcm-ar/SKILL.md
- axiodu-fpcm-en/SKILL.md
- CHANGELOG.md
- examples/README.md
- install.sh script
- uninstall.sh script

## God Nodes (most connected - your core abstractions)
1. `analyze()` - 34 edges
2. `DecisionsAndEvidence` - 27 edges
3. `direct_gate()` - 22 edges
4. `analyze_with_gate()` - 18 edges
5. `TestFPCM` - 17 edges
6. `Fixes` - 15 edges
7. `knowledge_snapshot()` - 15 edges
8. `require()` - 13 edges
9. `_analyze()` - 12 edges
10. `md()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `main()` --calls--> `md()`  [EXTRACTED]
  axiodu-fpcm-core/engine.py → axiodu-fpcm-core/report.py

## Import Cycles
- None detected.

## Communities (27 total, 11 thin omitted)

### Community 0 - "json"
Cohesion: 0.11
Nodes (9): validate_approvals(), fingerprint(), manage(), completed_commands(), load(), projection(), read(), require() (+1 more)

### Community 1 - "analyze"
Cohesion: 0.11
Nodes (7): analyze(), TestFPCM, Identity, Languages, TestRegressions, __iter__(), TestSchema

### Community 2 - "binding"
Cohesion: 0.06
Nodes (30): pattern, type, items, type, pattern, type, additionalProperties, properties (+22 more)

### Community 3 - "DecisionsAndEvidence"
Cohesion: 0.19
Nodes (3): direct_gate(), knowledge_snapshot(), DecisionsAndEvidence

### Community 4 - "engine.py"
Cohesion: 0.19
Nodes (21): _analyze(), analyze_with_gate(), apply_approval(), approval_index(), bound_records(), check_level(), check_options(), choose() (+13 more)

### Community 5 - "verify"
Cohesion: 0.09
Nodes (21): PYTHONUTF8, jobs, verify, os, python-version, name, on, pull_request (+13 more)

### Community 6 - "binding"
Cohesion: 0.10
Nodes (20): pattern, type, additionalProperties, properties, required, type, items, type (+12 more)

### Community 8 - "properties"
Cohesion: 0.16
Nodes (14): pattern, type, properties, properties, required, type, evidence, left (+6 more)

### Community 9 - "md"
Cohesion: 0.16
Nodes (6): md(), cell(), opts(), table(), tr(), TestProtocol

### Community 10 - "AXIODU FPCM — النموذج الرياضي التأسيسي (v0.4.0)"
Cohesion: 0.20
Nodes (9): 1. المجموعات, 2. الإمكانية والكفاية, 3. بوابة المعضلات, 4. البدائل, 5. المخاطر والتقييم (معاينة تجريبية), 6. المسار الموحد, AXIODU FPCM — النموذج الرياضي التأسيسي (v0.4.0), أدلة الانتقال وسلامة المسار (+1 more)

### Community 11 - "تقرير AXIODU FPCM"
Cohesion: 0.20
Nodes (9): 1. المشكلات, 2. الحلول, 3. المعضلات, 4. البدائل, 5. حصيلة التقييم, 6. المسار النهائي المقترح, الموافقات البشرية, تقرير AXIODU FPCM (+1 more)

### Community 12 - "AXIODU FPCM report"
Cohesion: 0.20
Nodes (9): 1. Problems, 2. Solutions, 3. Dilemmas, 4. Alternatives, 5. Assessment, 6. Proposed path, AXIODU FPCM report, Human approvals (+1 more)

### Community 13 - "تقرير AXIODU FPCM"
Cohesion: 0.22
Nodes (8): 1. المشكلات, 2. الحلول, 3. المعضلات, 4. البدائل, 5. حصيلة التقييم, 6. المسار النهائي المقترح, تقرير AXIODU FPCM, سلامة المسار

### Community 14 - "AXIODU FPCM report"
Cohesion: 0.22
Nodes (8): 1. Problems, 2. Solutions, 3. Dilemmas, 4. Alternatives, 5. Assessment, 6. Proposed path, AXIODU FPCM report, Path integrity

### Community 15 - "AXIODU FPCM v0.4.0 — تقرير التحقق الهندسي"
Cohesion: 0.22
Nodes (7): AXIODU FPCM v0.4.0 — تقرير التحقق الهندسي, اختبارات الإصدار, الملاحظات والأسباب والإصلاحات, خط الأساس والأدوات, مقارنة الأداء, ملفات التسليم وقرار الجاهزية, AXIODU FPCM v0.4.0

### Community 16 - "AXIODU FPCM v0.4.0"
Cohesion: 0.50
Nodes (3): AXIODU FPCM v0.4.0, Installation / التثبيت, Run and review / التشغيل والمراجعة

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `analyze()` connect `analyze` to `json`, `DecisionsAndEvidence`, `engine.py`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `json` be split into smaller, more focused modules?**
  _Cohesion score 0.10801393728222997 - nodes in this community are weakly interconnected._
- **Why does `direct_gate()` connect `DecisionsAndEvidence` to `json`, `analyze`, `engine.py`, `Fixes`, `md`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `analyze` be split into smaller, more focused modules?**
  _Cohesion score 0.11428571428571428 - nodes in this community are weakly interconnected._
- **Why does `analyze_with_gate()` connect `engine.py` to `json`, `md`, `DecisionsAndEvidence`, `Fixes`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `binding` be split into smaller, more focused modules?**
  _Cohesion score 0.06451612903225806 - nodes in this community are weakly interconnected._
- **Should `verify` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
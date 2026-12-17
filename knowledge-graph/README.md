# Codebase knowledge graph / الرسم المعرفي

Open [the interactive HTML](graph.html) locally. See [Graphify report](GRAPH_REPORT.md), [التقرير العربي](GRAPH_REPORT.ar.md), [graph data](graph.json) and [metrics](graph-metadata.json). The view bundles the Graphify renderer dependency locally. The generated AST snapshot and Graphify confidence labels distinguish extracted and inferred relationships. Graphify 0.9.130 is a documentation tool. The engine runs independently.

Source regeneration uses `graphify update .` and `graphify cluster-only . --no-label` in a clean checkout of the recorded revision. Local private run traces are outside the release repository. GitHub Pages deployment is awaiting approval.

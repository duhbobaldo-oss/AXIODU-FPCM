# Research protocol

Record each event as a separate JSON Lines object with a timestamp, stage, case ID, tool, source, result and limits. Keep the log outside the engine input. Record inconclusive evidence explicitly. Direct research produces `knowledge.json`. Only cases in `gate.json` under `dilemma_candidates` may enter deep research. Replay the gate against the final `analysis.json` and compare the log with the tool trace. The fixtures under `examples/synthetic` are fictional.

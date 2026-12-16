"""Exercise the packaged CLI in both languages from an isolated folder."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def main():
    with TemporaryDirectory(prefix="FPCM example ") as temp:
        run = Path(temp)
        cli = [sys.executable, "-B", str(ROOT / "core" / "engine.py")]
        subprocess.run(cli + [str(ROOT / "examples" / "knowledge.json"),
                              "--classify-direct", "--json-out", "gate.json"],
                       cwd=run, check=True)
        for lang in ("ar", "en"):
            subprocess.run(cli + [str(ROOT / "core" / "example.json"),
                                  "--gate", "gate.json", "--lang", lang,
                                  "--json-out", f"result-{lang}.json",
                                  "--report", f"report-{lang}.md"],
                           cwd=run, check=True)
        if (run / "result-ar.json").read_bytes() != (run / "result-en.json").read_bytes():
            raise RuntimeError("Mathematical output changed between languages")
        if (run / "report-ar.md").read_bytes() == (run / "report-en.md").read_bytes():
            raise RuntimeError("Markdown localization did not change")
        print("Arabic and English produce identical mathematical results.")


if __name__ == "__main__":
    main()

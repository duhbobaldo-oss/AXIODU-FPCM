<p align="center"><img src="assets/axiodu-fpcm-banner.webp" alt="AXIODU FPCM v0.4.0" width="1080"></p>

# AXIODU FPCM v0.4.0

[العربية](README.ar.md) · [Download v0.4.0 and SHA-256](https://github.com/duhbobaldo-oss/AXIODU-FPCM/releases/tag/v0.4.0)

Developed, presented and published by [AXIODU](https://axiodu.com/).

## Installation / التثبيت

Python 3.10 or newer is required. The installers work at user scope and share one core. On Windows run the PowerShell commands. On Linux or macOS run the Bash commands, including from Zsh. `-SkillsRoot` or `--skills-root` can select an isolated location.

يتطلب التثبيت Python 3.10 أو أحدث ويثبت محركًا واحدًا على مستوى المستخدم. على Windows استخدم PowerShell. على Linux أو macOS شغّل أوامر Bash حتى عند استخدام Zsh. استعمل خيار مسار المهارات لاختيار مجلد معزول عند الحاجة.

| Platform | Install | Remove |
| --- | --- | --- |
| Windows | `./install.ps1 -Agent codex` | `./uninstall.ps1 -Agent codex` |
| Linux / macOS | `bash install.sh --agent codex` | `bash uninstall.sh --agent codex` |

Codex uses `~/.agents/skills`. For Gemini CLI replace `codex` with `gemini` to target `~/.gemini/skills`. Reopen the agent and select the Arabic or English skill. Gemini activation may require granting access to the sibling core in the authorized workspace. The installer stops on conflicting unmanaged files and removal retains local edits. Choose a different root if a previous unmanaged version occupies the target.

يستخدم Codex المسار `~/.agents/skills`. استبدل `codex` بـ`gemini` لتثبيت Gemini CLI في `~/.gemini/skills`. افتح جلسة جديدة واختر المهارة العربية أو الإنجليزية. قد يتطلب Gemini السماح بوصول المهارة إلى المحرك المجاور في بيئة مصرح بها. يتوقف المثبّت عند وجود ملفات متعارضة غير مُدارة، وتُحفظ تعديلاتك المحلية عند الإزالة.

[Codex installation paths](https://developers.openai.com/api/reference/cli) · [Gemini CLI skill discovery](https://geminicli.com/docs/cli/skills/)

## Run and review / التشغيل والمراجعة

Use the absolute engine path from your installed skill and the gate and final commands in its instructions. `axiodu-fpcm-core/example.json` is an Arabic fixture. `examples/` shows a complete synthetic case and sidecars. Approvals and conflicts apply only to the exact input identified by both hashes in `audit_binding`. Review the approval source independently. Runtime validates structure, links, and binding. Human authorship and actual research require the original message and tool traces.

استعمل مسار المحرك المطلق من المهارة المثبتة وأمرَي البوابة والتحليل النهائي. يتضمن `examples/` حالة تدريبية وسجلَي الموافقة والتعارض. يرتبط السجلان بالمدخل المحدد بالبصمتين في `audit_binding`. راجع مصدر الموافقة مستقلًا عن الملف. يتحقق المحرك من البنية والربط، ويتطلب إثبات موافقة المستخدم وتنفيذ البحث مراجعة الرسالة الأصلية وآثار الأدوات.

```text
python -B -m unittest discover -s axiodu-fpcm-core -q
python -B -m unittest -v test_installation
```

## Interactive codebase knowledge graph

![Rendered Graphify snapshot](assets/knowledge-graph-preview.png)

Explore the Graphify snapshot of the code, tests, documentation and agent skills. [Explore the live graph](https://duhbobaldo-oss.github.io/AXIODU-FPCM/knowledge-graph/) · [Open the offline HTML](docs/knowledge-graph/index.html) · [Graphify report](knowledge-graph/GRAPH_REPORT.md) · [Graph data](knowledge-graph/graph.json)

## Verification status

| Environment | Evidence |
| --- | --- |
| Windows, Linux, macOS | 12/12 GitHub Actions jobs passed on Python 3.10–3.13 at `df0c7f7` |
| Codex | Skill installation and independent session attempts verified. End-to-end agent workflow remains unverified. |
| Gemini CLI / other agents | End-to-end verification pending |

[Engineering validation and performance](ENGINEERING-VALIDATION-v0.4.0.md) · [Release notes](RELEASE-NOTES-v0.4.0.md) · [CI](https://github.com/duhbobaldo-oss/AXIODU-FPCM/actions/runs/50005851445)

AXIODU retains rights in the project. No open-source license is granted.
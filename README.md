# AXIODU FPCM v0.3.1

Developed, presented and published by [AXIODU](https://axiodu.com/).

## Windows installation and live verification

Extract the ZIP. From a native PowerShell terminal, change to the extracted directory and run `./install.ps1`. Restart Codex to discover both skills. In any project, invoke `$axiodu-fpcm-ar` or `$axiodu-fpcm-en` once and describe the case. Each skill resolves the engine from its installed location. A preliminary candidate is reported with its risk and stays outside the final path.

Run each independent synthetic test from native PowerShell:

```powershell
./run_live.ps1 -Provider codex -Language ar -OutputRoot 'C:/Temp/FPCM Runs'
./run_live.ps1 -Provider codex -Language en -OutputRoot 'C:/Temp/FPCM Runs'
```

For Gemini, install with `./install.ps1 -SkillsRoot "$HOME/.gemini/skills"` and use `-Provider gemini` in an authorized trusted workspace. The runner passes the installed skill path and uses synthetic fixtures. Preserve the provider trace, gate, input and output files. The verifier requires successful tool calls and replays the engine. To compare equivalent runs use `--peer` and `--peer-skill-file` in addition to the primary run, language and skill file arguments.

## التثبيت والتشغيل على Windows

فك الحزمة وافتح طرفية PowerShell الأصلية في مجلدها، ثم نفّذ `./install.ps1` وأعد فتح Codex. استدعِ `$axiodu-fpcm-ar` أو `$axiodu-fpcm-en` مرة واحدة من أي مشروع واكتب تفاصيل الحالة. تُحدّد المهارتان مسار المحرك المشترك من موقع التثبيت. تظهر مخاطر المرشح المبدئي ويبقى خارج المسار النهائي.

نفّذ أمرَي الاختبار أعلاه، أحدهما لكل لغة. لتثبيت Gemini استخدم مجلد المهارات الموضح أعلاه وشغّل الاختبار في بيئة موثوقة ومصرح بها. احتفظ بأثر الأدوات والبوابة والمدخلات والمخرجات. يقارن المتحقق أثر الأدوات بالملفات ويعيد تشغيل المحرك، ويمكنه مقارنة تشغيلين متكافئين باللغتين.

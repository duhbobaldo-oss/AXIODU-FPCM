# Synthetic audit example / مثال تدقيق اصطناعي

From this directory run:

```text
python -B ../axiodu-fpcm-core/engine.py knowledge.json --classify-direct --json-out gate.json
python -B ../axiodu-fpcm-core/engine.py analysis.json --gate gate.json --approvals approvals.json --conflicts conflicts.json --lang ar --json-out result.json --report report-ar.md
```

The sample demonstrates valid approval binding and a recorded path conflict at q=1. The approvals are fictional test data. The English renderer translates labels. Free-text evidence follows the language of its input.

يوضح المثال ارتباط الموافقة بالتحليل، وكيف يظهر تعارض مثبت في مسار بلغت تغطيته q=1. الموافقات الواردة تخص التمرين الاصطناعي. تترجم النسخة الإنجليزية عناوين التقرير وتسمياته، وتعرض نصوص الأدلة بلغة المدخل.

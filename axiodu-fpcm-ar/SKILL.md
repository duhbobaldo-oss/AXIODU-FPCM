---
name: axiodu-fpcm-ar
description: Apply Four-Pillar Crisis Management in Arabic to accumulated project problems using gated direct and deep research.
---

# AXIODU FPCM v0.3.1

Developed, presented and published by [AXIODU](https://axiodu.com/)

استخرج المسار المطلق لملف SKILL.md من مسار المهارة الذي حمّله الوكيل. المحرك وschema.json وMODEL.md في مجلد axiodu-fpcm-core بجوار مجلد المهارة المثبتة. استخدم المسارات المطلقة المقتبسة من أي مجلد عمل. دوّن مخاطر المرشح المبدئي أو أنها مجهولة. المرشح المبدئي خارج المسار النهائي.

1. اقرأ السياق المتاح. ادمج المشكلات المتكررة، ووثّق المصادر والمتطلبات والأولوية ورتب المشكلات تنازليًا.
2. ابحث معرفيًا في السياق والأدوات والمصادر المتاحة عن الحلول المباشرة فقط. أنشئ جدول الحلول وknowledge.json دون dilemma. قيّم الإمكانية وتغطية كل متطلب. وثّق الاستنفاد وحدوده. استخدم unknown عند نقص المعلومات.
3. شغّل الأمر الأول أدناه واقرأ gate.json. رتّب المعضلات المصرح بها حصريًا حسب الأولوية الموثقة. عند فشل البوابة توقف. عند خلوها من المعضلات تجاوز البحث العميق.
4. استخدم أقوى أدوات البحث المتاحة للمعضلات المصرح بها فقط. قارن مصادر مستقلة وافحص القيود والأدلة المضادة. أنشئ جدول البدائل. وثق أي عجز عن البحث دون ادعاء إجرائه.
5. قيّم مخاطر الجدولين من الأدلة. انسخ knowledge.json إلى analysis.json وأضف المعضلات وبدائلها فقط للحالات المصرح بها. يسمح بتعديل risk للحلول. أعد البوابة عند أي تعديل جوهري آخر. شغّل الأمر الثاني وافحص التقرير والمسار والفجوات.
6. طوال العمل أضف لكل حدث سطر JSON إلى research-log.jsonl مستقل يتضمن الوقت والمرحلة والحالة والأداة والمصدر والنتيجة وحدود البحث. تحقّق بمقارنة أثر الأدوات والمصادر. لا تضع السجل في مدخلات البوابة.

الخيار الكافي الوحيد مع منافس مجهول يبقى مبدئيًا خارج q. تبقى الخيارات الكافية المتعددة للمقارنة. لا ترجح الأقل مخاطرة تلقائيًا.

```powershell
$skillsRoot = Split-Path -Parent (Split-Path -Parent $skillFile)
$engine = Join-Path $skillsRoot "axiodu-fpcm-core/engine.py"
python -B "$engine" knowledge.json --classify-direct --json-out gate.json
python -B "$engine" analysis.json --gate gate.json --lang ar --json-out result.json --report report.md
```

K = feasibility ∧ all(requirements met) ∈ {1, 0, ?}  
D ⇔ exhausted ∧ ∀ direct options K = 0  
q = selected / problems (null if empty)

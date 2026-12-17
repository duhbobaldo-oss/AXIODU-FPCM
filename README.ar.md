<p align="center"><img src="assets/axiodu-fpcm-banner.webp" alt="AXIODU FPCM v0.4.0" width="1080"></p>

# AXIODU FPCM v0.4.0

[English](README.md) · [AXIODU](https://axiodu.com/)

تطوير وتقديم ونشر **AXIODU**.

تحلل المهارتان العربية والإنجليزية المشكلات والحلول المباشرة، ثم المعضلات والبدائل التي تسمح بها البوابة. تُربط الموافقة البشرية ببصمتي البوابة والتحليل النهائي، وتظهر تعارضات المعالجات مستقلة عن معامل التغطية `q`.

## التثبيت والتشغيل

يتطلب التشغيل Python 3.10 أو أحدث. على Windows شغّل `./install.ps1 -Agent codex`، وعلى Linux وmacOS شغّل `bash install.sh --agent codex`. للإزالة استعمل `uninstall.ps1` أو `uninstall.sh`. استدعِ `$axiodu-fpcm-ar` من جلسة جديدة. [تعليمات التثبيت](README.md#installation--التثبيت) · [المهارة العربية](axiodu-fpcm-ar/SKILL.md)

## الرسم المعرفي التفاعلي

![معاينة الرسم الفعلي](assets/knowledge-graph-preview.png)

يضم الرسم ملفات الشفرة والاختبارات والوثائق والمهارات كما استخرجها Graphify. افتح واجهة HTML من نسخة الفرع المحلية. [استكشاف الرسم](docs/knowledge-graph/index.html) · [التقرير المعرفي](knowledge-graph/GRAPH_REPORT.ar.md) · [بيانات الرسم](knowledge-graph/graph.json)

## توافق الوكلاء

| الوكيل | حالة التحقق |
| --- | --- |
| Gemini CLI | **تم التحقق** من تثبيت المهارتين العربية والإنجليزية واكتشافهما باستخدام Gemini CLI 0.50.0. بقي اختبار التنفيذ الكامل داخل جلسة مستقلة قيد التحقق. |

## التحقق والأمثلة

- [النموذج الرياضي](axiodu-fpcm-core/MODEL.md) · [مثال الموافقة والتعارض](examples/README.md).
- [التحقق الهندسي وقياسات الأداء](ENGINEERING-VALIDATION-v0.4.0.md) · [مصفوفة الأنظمة](https://github.com/duhbobaldo-oss/AXIODU-FPCM/actions?query=branch%3Adevelopment%2Fv0.4.0).
- نجحت اختبارات Windows والتثبيت المحلي. حالة Linux وmacOS موثقة حسب نتائج تشغيل المصفوفة. يبقى اختبار الوكلاء المستقل من طرف إلى طرف غير مثبت.

حقوق المشروع محفوظة لـAXIODU. ترخيص الاستخدام العام لهذه المعاينة قيد الاعتماد.

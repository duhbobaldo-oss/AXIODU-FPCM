<p align="center"><img src="assets/axiodu-fpcm-banner.webp" alt="AXIODU FPCM v0.4.0" width="1080"></p>

# AXIODU FPCM v0.4.0

[English](README.md) · [AXIODU](https://axiodu.com/) · [تحميل v0.4.0 وبصمة SHA-256](https://github.com/duhbobaldo-oss/AXIODU-FPCM/releases/tag/v0.4.0)

تطوير وتقديم ونشر **AXIODU**.

تحلل المهارتان العربية والإنجليزية المشكلات والحلول المباشرة، ثم المعضلات والبدائل التي تسمح بها البوابة. تُربط الموافقة البشرية ببصمتي البوابة والتحليل النهائي، وتظهر تعارضات المعالجات مستقلة عن معامل التغطية `q`.

## التثبيت والتشغيل

يتطلب التشغيل Python 3.10 أو أحدث. على Windows شغّل `./install.ps1 -Agent codex`، وعلى Linux وmacOS شغّل `bash install.sh --agent codex`. للإزالة استعمل `uninstall.ps1` أو `uninstall.sh`. استدعِ `$axiodu-fpcm-ar` من جلسة جديدة. [تعليمات التثبيت](README.md#installation--التثبيت) · [المهارة العربية](axiodu-fpcm-ar/SKILL.md)

## الرسم المعرفي التفاعلي

![معاينة الرسم الفعلي](assets/knowledge-graph-preview.png)

يضم الرسم ملفات الشفرة والاختبارات والوثائق والمهارات كما استخرجها Graphify. [استكشاف الرسم التفاعلي](https://duhbobaldo-oss.github.io/AXIODU-FPCM/knowledge-graph/) · [نسخة HTML محلية](docs/knowledge-graph/index.html) · [التقرير المعرفي](knowledge-graph/GRAPH_REPORT.ar.md) · [بيانات الرسم](knowledge-graph/graph.json)

## التحقق والأمثلة

- [النموذج الرياضي](axiodu-fpcm-core/MODEL.md) · [مثال الموافقة والتعارض](examples/README.md).
- [التحقق الهندسي وقياسات الأداء](ENGINEERING-VALIDATION-v0.4.0.md) · [مصفوفة الأنظمة](https://github.com/duhbobaldo-oss/AXIODU-FPCM/actions/runs/50005851445).
- نجحت اختبارات المصفوفة (12 من 12) على Windows وLinux وmacOS مع Python 3.10–3.13، عند الالتزام `df0c7f7`. يبقى اختبار الوكلاء المستقل من طرف إلى طرف غير مثبت.

حقوق المشروع محفوظة لـAXIODU. لا يمنح هذا الإصدار ترخيصًا مفتوح المصدر.

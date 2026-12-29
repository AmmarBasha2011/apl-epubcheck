Last updated: 2026-12-07

# مكتبة epubcheck للغة APL

مكتبة epubcheck للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `epubcheck`.

## التثبيت

```
عمار مكتبة تحميل epubcheck
```

أو من داخل مشروعك:

```apl
استورد epubcheck
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `epubcheck`، فلازم تكون متسطبة:

```
pip install epubcheck
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 19، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبوبتشيك_تشيكير_يبوب_تشيك` | `epubcheck.checker.EpubCheck` | دالة |
| `يبوبتشيك_تشيكير_يبوب_تشيك_شغّل` | `epubcheck.checker.EpubCheck.run` | دالة |
| `يبوبتشيك_كلي_إنشاء_بارسير` | `epubcheck.cli.create_parser` | دالة |
| `يبوبتشيك_كلي_افتح_ريبورت` | `epubcheck.cli.open_report` | دالة |
| `يبوبتشيك_كلي_اكتب_ريبورت` | `epubcheck.cli.write_report` | دالة |
| `يبوبتشيك_كلي_مين` | `epubcheck.cli.main` | دالة |
| `يبوبتشيك_موديلس_تشيكير` | `epubcheck.models.Checker` | دالة |
| `يبوبتشيك_موديلس_تشيكير_فروم_بيانات` | `epubcheck.models.Checker.from_data` | دالة |
| `يبوبتشيك_موديلس_ميتا` | `epubcheck.models.Meta` | دالة |
| `يبوبتشيك_موديلس_ميتا_سطّح` | `epubcheck.models.Meta.flatten` | دالة |
| `يبوبتشيك_موديلس_ميتا_فروم_بيانات` | `epubcheck.models.Meta.from_data` | دالة |
| `يبوبتشيك_موديلس_ميساج` | `epubcheck.models.Message` | دالة |
| `يبوبتشيك_موديلس_ميساج_فروم_بيانات` | `epubcheck.models.Message.from_data` | دالة |
| `يبوبتشيك_وتيلس_تكرار_فيليس` | `epubcheck.utils.iter_files` | دالة |
| `يبوبتشيك_وتيلس_جافا_فيرسيون` | `epubcheck.utils.java_version` | دالة |
| `يبوبتشيك_وتيلس_جينيرات_عينة_جسون` | `epubcheck.utils.generate_sample_json` | دالة |
| `يبوبتشيك_وتيلس_يبوبتشيك_فيرسيون` | `epubcheck.utils.epubcheck_version` | دالة |
| `يبوبتشيك_وتيلس_يبوبتشيك_هيلب` | `epubcheck.utils.epubcheck_help` | دالة |
| `يبوبتشيك_وراب_فاليدات` | `epubcheck.wrap.validate` | دالة |
| `يبوبتشيك_تشيكير_يبوب_تشيك_DICT` | `epubcheck.checker.EpubCheck.DICT` | ثابت |
| `يبوبتشيك_تشيكير_يبوب_تشيك_IDX` | `epubcheck.checker.EpubCheck.IDX` | ثابت |
| `يبوبتشيك_تشيكير_يبوب_تشيك_افتراضي` | `epubcheck.checker.EpubCheck.DEFAULT` | ثابت |
| `يبوبتشيك_تشيكير_يبوب_تشيك_بريفيو` | `epubcheck.checker.EpubCheck.PREVIEW` | ثابت |
| `يبوبتشيك_تشيكير_يبوب_تشيك_يدوبوب` | `epubcheck.checker.EpubCheck.EDUPUB` | ثابت |
| `يبوبتشيك_سامبليس_EPUB3_VALID` | `epubcheck.samples.EPUB3_VALID` | ثابت |
| `يبوبتشيك_سامبليس_EPUB3_ينفاليد` | `epubcheck.samples.EPUB3_INVALID` | ثابت |
| `يبوبتشيك_سامبليس_ROOT` | `epubcheck.samples.ROOT` | ثابت |
| `يبوبتشيك_سامبليس_نتيجة_VALID` | `epubcheck.samples.RESULT_VALID` | ثابت |
| `يبوبتشيك_سامبليس_نتيجة_ينفاليد` | `epubcheck.samples.RESULT_INVALID` | ثابت |
| `يبوبتشيك_كونست_JAVA` | `epubcheck.const.JAVA` | ثابت |
| `يبوبتشيك_كونست_بروجيكت_PATH` | `epubcheck.const.PROJECT_PATH` | ثابت |
| `يبوبتشيك_كونست_يبوبتشيك` | `epubcheck.const.EPUBCHECK` | ثابت |

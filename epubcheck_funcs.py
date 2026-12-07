"""مولّد تلقائياً — مكتبة epubcheck لـ APL.

مكتبة epubcheck للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية epubcheck، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EPUBCHECK_FUNCS = {
    "يبوبتشيك_تشيكير_يبوب_تشيك": "epubcheck.checker.EpubCheck",
    "يبوبتشيك_تشيكير_يبوب_تشيك_شغّل": "epubcheck.checker.EpubCheck.run",
    "يبوبتشيك_كلي_إنشاء_بارسير": "epubcheck.cli.create_parser",
    "يبوبتشيك_كلي_افتح_ريبورت": "epubcheck.cli.open_report",
    "يبوبتشيك_كلي_اكتب_ريبورت": "epubcheck.cli.write_report",
    "يبوبتشيك_كلي_مين": "epubcheck.cli.main",
    "يبوبتشيك_موديلس_تشيكير": "epubcheck.models.Checker",
    "يبوبتشيك_موديلس_تشيكير_فروم_بيانات": "epubcheck.models.Checker.from_data",
    "يبوبتشيك_موديلس_ميتا": "epubcheck.models.Meta",
    "يبوبتشيك_موديلس_ميتا_سطّح": "epubcheck.models.Meta.flatten",
    "يبوبتشيك_موديلس_ميتا_فروم_بيانات": "epubcheck.models.Meta.from_data",
    "يبوبتشيك_موديلس_ميساج": "epubcheck.models.Message",
    "يبوبتشيك_موديلس_ميساج_فروم_بيانات": "epubcheck.models.Message.from_data",
    "يبوبتشيك_وتيلس_تكرار_فيليس": "epubcheck.utils.iter_files",
    "يبوبتشيك_وتيلس_جافا_فيرسيون": "epubcheck.utils.java_version",
    "يبوبتشيك_وتيلس_جينيرات_عينة_جسون": "epubcheck.utils.generate_sample_json",
    "يبوبتشيك_وتيلس_يبوبتشيك_فيرسيون": "epubcheck.utils.epubcheck_version",
    "يبوبتشيك_وتيلس_يبوبتشيك_هيلب": "epubcheck.utils.epubcheck_help",
    "يبوبتشيك_وراب_فاليدات": "epubcheck.wrap.validate",
}

EPUBCHECK_CONSTS = {
    "يبوبتشيك_تشيكير_يبوب_تشيك_DICT": "epubcheck.checker.EpubCheck.DICT",
    "يبوبتشيك_تشيكير_يبوب_تشيك_IDX": "epubcheck.checker.EpubCheck.IDX",
    "يبوبتشيك_تشيكير_يبوب_تشيك_افتراضي": "epubcheck.checker.EpubCheck.DEFAULT",
    "يبوبتشيك_تشيكير_يبوب_تشيك_بريفيو": "epubcheck.checker.EpubCheck.PREVIEW",
    "يبوبتشيك_تشيكير_يبوب_تشيك_يدوبوب": "epubcheck.checker.EpubCheck.EDUPUB",
    "يبوبتشيك_سامبليس_EPUB3_VALID": "epubcheck.samples.EPUB3_VALID",
    "يبوبتشيك_سامبليس_EPUB3_ينفاليد": "epubcheck.samples.EPUB3_INVALID",
    "يبوبتشيك_سامبليس_ROOT": "epubcheck.samples.ROOT",
    "يبوبتشيك_سامبليس_نتيجة_VALID": "epubcheck.samples.RESULT_VALID",
    "يبوبتشيك_سامبليس_نتيجة_ينفاليد": "epubcheck.samples.RESULT_INVALID",
    "يبوبتشيك_كونست_JAVA": "epubcheck.const.JAVA",
    "يبوبتشيك_كونست_بروجيكت_PATH": "epubcheck.const.PROJECT_PATH",
    "يبوبتشيك_كونست_يبوبتشيك": "epubcheck.const.EPUBCHECK",
}

IMPORT_MODULES = ['epubcheck', 'epubcheck.checker', 'epubcheck.cli', 'epubcheck.const', 'epubcheck.models', 'epubcheck.samples', 'epubcheck.utils', 'epubcheck.wrap']
IMPORT_CHECK = r"(?<![\w.])(?:epubcheck)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EPUBCHECK_HELP = [
    "# epubcheck - مكتبة epubcheck للغة APL",
]

_EPUBCHECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _epubcheck_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EPUBCHECK_CONSTS:
        return EPUBCHECK_CONSTS[word]
    if word in EPUBCHECK_FUNCS:
        return EPUBCHECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EPUBCHECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EPUBCHECK_TOKEN.sub(_epubcheck_replace, text)

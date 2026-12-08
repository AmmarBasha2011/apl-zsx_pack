"""مولّد تلقائياً — مكتبة zsx_pack لـ APL.

مكتبة logger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZSX_PACK_FUNCS = {
    "لوجير_لوجير_سجل_ليفيل": "logger.logger.LogLevel",
    "لوجير_لوجير_سجل_ليفيل_جلب_لابيل_من_ليفيل": "logger.logger.LogLevel.get_label_of_level",
    "لوجير_لوجير_سجل_ليفيل_جلب_ليفيل_حسب_لابيل": "logger.logger.LogLevel.get_level_by_label",
    "لوجير_لوجير_لوجير": "logger.logger.Logger",
    "لوجير_لوجير_لوجير_استثناء": "logger.logger.Logger.exception",
    "لوجير_لوجير_لوجير_خطأ": "logger.logger.Logger.error",
    "لوجير_لوجير_لوجير_ديبوج": "logger.logger.Logger.debug",
    "لوجير_لوجير_لوجير_فاتال": "logger.logger.Logger.fatal",
    "لوجير_لوجير_لوجير_كريتيكال": "logger.logger.Logger.critical",
    "لوجير_لوجير_لوجير_معلومات": "logger.logger.Logger.info",
    "لوجير_لوجير_لوجير_نوتسيت": "logger.logger.Logger.notset",
    "لوجير_لوجير_لوجير_نوتيك": "logger.logger.Logger.notice",
    "لوجير_لوجير_لوجير_وارن": "logger.logger.Logger.warn",
    "لوجير_لوجير_لوجير_وارنينج": "logger.logger.Logger.warning",
}

ZSX_PACK_CONSTS = {
}

IMPORT_MODULES = ['logger', 'logger.logger']
IMPORT_CHECK = r"(?<![\w.])(?:logger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZSX_PACK_HELP = [
    "# zsx_pack - مكتبة logger للغة APL",
]

_ZSX_PACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zsx_pack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZSX_PACK_CONSTS:
        return ZSX_PACK_CONSTS[word]
    if word in ZSX_PACK_FUNCS:
        return ZSX_PACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZSX_PACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZSX_PACK_TOKEN.sub(_zsx_pack_replace, text)

"""مولّد تلقائياً — مكتبة poyo لـ APL.

مكتبة poyo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية poyo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POYO_FUNCS = {
    "بويو_بارسير_بارس_نص": "poyo.parser.parse_string",
    "بويو_بارسير_سجل_رد_نداء": "poyo.parser.log_callback",
    "بويو_وتيلس_اقرأ_ونيكود_ملف": "poyo.utils.read_unicode_file",
    "بويو_يكسيبتيونس_بويو_استثناء": "poyo.exceptions.PoyoException",
    "بويو_يكسيبتيونس_نو_بارينت_استثناء": "poyo.exceptions.NoParentException",
    "بويو_يكسيبتيونس_نو_طابق_استثناء": "poyo.exceptions.NoMatchException",
    "بويو_يكسيبتيونس_نو_نوع_استثناء": "poyo.exceptions.NoTypeException",
    "بويو_يكسيبتيونس_يجنوريد_طابق_استثناء": "poyo.exceptions.IgnoredMatchException",
}

POYO_CONSTS = {
}

IMPORT_MODULES = ['poyo', 'poyo.exceptions', 'poyo.parser', 'poyo.utils']
IMPORT_CHECK = r"(?<![\w.])(?:poyo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POYO_HELP = [
    "# poyo - مكتبة poyo للغة APL",
]

_POYO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _poyo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POYO_CONSTS:
        return POYO_CONSTS[word]
    if word in POYO_FUNCS:
        return POYO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POYO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POYO_TOKEN.sub(_poyo_replace, text)

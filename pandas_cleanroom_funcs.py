"""مولّد تلقائياً — مكتبة pandas_cleanroom لـ APL.

مكتبة cleanroom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cleanroom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDAS_CLEANROOM_FUNCS = {
    "كلينروم_ابلي_ستشيما": "cleanroom.apply_schema",
    "كلينروم_اوتو_كلين": "cleanroom.auto_clean",
    "كلينروم_كلين_اسم": "cleanroom.clean_name",
    "كلينروم_كلين_اضمم": "cleanroom.clean_zip",
    "كلينروم_كلين_حالة": "cleanroom.clean_state",
    "كلينروم_كلين_رقم": "cleanroom.clean_number",
    "كلينروم_كلين_فون": "cleanroom.clean_phone",
    "كلينروم_كلين_كاونتري": "cleanroom.clean_country",
    "كلينروم_كلين_يميل": "cleanroom.clean_email",
}

PANDAS_CLEANROOM_CONSTS = {
}

IMPORT_MODULES = ['cleanroom']
IMPORT_CHECK = r"(?<![\w.])(?:cleanroom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDAS_CLEANROOM_HELP = [
    "# pandas_cleanroom - مكتبة cleanroom للغة APL",
]

_PANDAS_CLEANROOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pandas_cleanroom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDAS_CLEANROOM_CONSTS:
        return PANDAS_CLEANROOM_CONSTS[word]
    if word in PANDAS_CLEANROOM_FUNCS:
        return PANDAS_CLEANROOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDAS_CLEANROOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDAS_CLEANROOM_TOKEN.sub(_pandas_cleanroom_replace, text)

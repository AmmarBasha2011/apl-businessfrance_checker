"""مولّد تلقائياً — مكتبة businessfrance_checker لـ APL.

مكتبة businessfrance_checker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية businessfrance_checker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUSINESSFRANCE_CHECKER_FUNCS = {
    "بوسينيسفرانك_تشيكير_ليب_تري_ريكويست": "businessfrance_checker.lib.try_request",
    "بوسينيسفرانك_تشيكير_ليب_حمّل_بيانات": "businessfrance_checker.lib.load_data",
    "بوسينيسفرانك_تشيكير_ليب_فورمات_وفير": "businessfrance_checker.lib.format_offer",
    "بوسينيسفرانك_تشيكير_ليب_ماك_شا": "businessfrance_checker.lib.make_sha",
    "بوسينيسفرانك_تشيكير_ليب_مين": "businessfrance_checker.lib.main",
    "بوسينيسفرانك_تشيكير_ليب_نوتيفي": "businessfrance_checker.lib.notify",
}

BUSINESSFRANCE_CHECKER_CONSTS = {
}

IMPORT_MODULES = ['businessfrance_checker', 'businessfrance_checker.lib']
IMPORT_CHECK = r"(?<![\w.])(?:businessfrance_checker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUSINESSFRANCE_CHECKER_HELP = [
    "# businessfrance_checker - مكتبة businessfrance_checker للغة APL",
]

_BUSINESSFRANCE_CHECKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _businessfrance_checker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUSINESSFRANCE_CHECKER_CONSTS:
        return BUSINESSFRANCE_CHECKER_CONSTS[word]
    if word in BUSINESSFRANCE_CHECKER_FUNCS:
        return BUSINESSFRANCE_CHECKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUSINESSFRANCE_CHECKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUSINESSFRANCE_CHECKER_TOKEN.sub(_businessfrance_checker_replace, text)

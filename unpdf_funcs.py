"""مولّد تلقائياً — مكتبة unpdf لـ APL.

مكتبة unpdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unpdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNPDF_FUNCS = {
    "ونبدف_تابل_باج_تابل": "unpdf.table.PageTable",
    "ونبدف_تابل_حرف_تابل": "unpdf.table.CharTable",
    "ونبدف_تابل_فونت_تابل": "unpdf.table.FontTable",
    "ونبدف_تابل_نص_وبج_تابل": "unpdf.table.TextObjTable",
    "ونبدف_يكستراكت": "unpdf.extract",
}

UNPDF_CONSTS = {
}

IMPORT_MODULES = ['unpdf', 'unpdf.table']
IMPORT_CHECK = r"(?<![\w.])(?:unpdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNPDF_HELP = [
    "# unpdf - مكتبة unpdf للغة APL",
]

_UNPDF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unpdf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNPDF_CONSTS:
        return UNPDF_CONSTS[word]
    if word in UNPDF_FUNCS:
        return UNPDF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNPDF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNPDF_TOKEN.sub(_unpdf_replace, text)

"""مولّد تلقائياً — مكتبة mempy_miladtsx لـ APL.

مكتبة mempy_miladtsx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mempy_miladtsx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEMPY_MILADTSX_FUNCS = {
    "ميمبي_ميلادتسكس_ميمبي_ميم_بي": "mempy_miladtsx.mempy.MemPy",
    "ميمبي_ميلادتسكس_ميمبي_ميم_بي_احذف": "mempy_miladtsx.mempy.MemPy.delete",
    "ميمبي_ميلادتسكس_ميمبي_ميم_بي_جلب_قيمة": "mempy_miladtsx.mempy.MemPy.get_value",
    "ميمبي_ميلادتسكس_ميمبي_ميم_بي_ضبط": "mempy_miladtsx.mempy.MemPy.set",
    "ميمبي_ميلادتسكس_ميمبي_ميم_بي_مفاتيح": "mempy_miladtsx.mempy.MemPy.keys",
    "ميمبي_ميلادتسكس_ميمبي_ميم_بي_ينكر": "mempy_miladtsx.mempy.MemPy.incr",
    "ميمبي_ميلادتسكس_ميمبي_نو": "mempy_miladtsx.mempy.now",
    "ميمبي_ميلادتسكس_ميمبي_ينتري": "mempy_miladtsx.mempy.Entry",
}

MEMPY_MILADTSX_CONSTS = {
}

IMPORT_MODULES = ['mempy_miladtsx', 'mempy_miladtsx.mempy']
IMPORT_CHECK = r"(?<![\w.])(?:mempy_miladtsx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEMPY_MILADTSX_HELP = [
    "# mempy_miladtsx - مكتبة mempy_miladtsx للغة APL",
]

_MEMPY_MILADTSX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mempy_miladtsx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEMPY_MILADTSX_CONSTS:
        return MEMPY_MILADTSX_CONSTS[word]
    if word in MEMPY_MILADTSX_FUNCS:
        return MEMPY_MILADTSX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEMPY_MILADTSX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEMPY_MILADTSX_TOKEN.sub(_mempy_miladtsx_replace, text)

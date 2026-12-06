"""مولّد تلقائياً — مكتبة pyjson لـ APL.

مكتبة pyjson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyjson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJSON_FUNCS = {
    "بيجسون_بيجسون_كومبار": "pyjson.pyjson.Compare",
    "بيجسون_بيجسون_كومبار_بارسير_قائمة": "pyjson.pyjson.Compare.parser_list",
    "بيجسون_بيجسون_كومبار_بارسير_قاموس": "pyjson.pyjson.Compare.parser_dict",
    "بيجسون_بيجسون_كومبار_رتّب": "pyjson.pyjson.Compare.sort",
    "بيجسون_بيجسون_كومبار_رتّب_مفتاح": "pyjson.pyjson.Compare.sort_key",
    "بيجسون_بيجسون_كومبار_سجل_نص": "pyjson.pyjson.Compare.log_str",
    "بيجسون_بيجسون_كومبار_كومبار": "pyjson.pyjson.Compare.compare",
    "بيجسون_بيجسون_كومبار_هل_يكوال": "pyjson.pyjson.Compare.is_equal",
    "بيجسون_رتّب": "pyjson.sort",
    "بيجسون_علم": "pyjson.flag",
    "بيجسون_كومبار": "pyjson.compare",
    "بيجسون_كومبار_قائمة": "pyjson.compare_list",
    "بيجسون_كومبار_قاموس": "pyjson.compare_dict",
    "بيجسون_هل_يكوال": "pyjson.is_equal",
}

PYJSON_CONSTS = {
}

IMPORT_MODULES = ['pyjson', 'pyjson.pyjson']
IMPORT_CHECK = r"(?<![\w.])(?:pyjson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJSON_HELP = [
    "# pyjson - مكتبة pyjson للغة APL",
]

_PYJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJSON_CONSTS:
        return PYJSON_CONSTS[word]
    if word in PYJSON_FUNCS:
        return PYJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJSON_TOKEN.sub(_pyjson_replace, text)

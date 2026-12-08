"""مولّد تلقائياً — مكتبة prepid لـ APL.

مكتبة prepid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prepid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREPID_FUNCS = {
    "بريبيد_كور_كورينسي_خطأ": "prepid.core.CurrencyError",
    "بريبيد_كور_كورينسي_كونفيرتير": "prepid.core.CurrencyConverter",
    "بريبيد_كور_كورينسي_كونفيرتير_جلب_كورينسي_راتيس": "prepid.core.CurrencyConverter.get_currency_rates",
    "بريبيد_كور_كورينسي_كونفيرتير_جلب_كونفيرسيون_معدل": "prepid.core.CurrencyConverter.get_conversion_rate",
    "بريبيد_كور_كورينسي_كونفيرتير_قائمة_افيلابل_كورينسيس": "prepid.core.CurrencyConverter.list_available_currencies",
    "بريبيد_كور_كورينسي_كونفيرتير_كونفيرت_كورينسي": "prepid.core.CurrencyConverter.convert_currency",
}

PREPID_CONSTS = {
    "بريبيد_كور_كورينسي_كونفيرتير_كورينسي_API_URL": "prepid.core.CurrencyConverter.CURRENCY_API_URL",
}

IMPORT_MODULES = ['prepid', 'prepid.core']
IMPORT_CHECK = r"(?<![\w.])(?:prepid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREPID_HELP = [
    "# prepid - مكتبة prepid للغة APL",
]

_PREPID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prepid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREPID_CONSTS:
        return PREPID_CONSTS[word]
    if word in PREPID_FUNCS:
        return PREPID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREPID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREPID_TOKEN.sub(_prepid_replace, text)

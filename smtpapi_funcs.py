"""مولّد تلقائياً — مكتبة smtpapi لـ APL.

مكتبة smtpapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smtpapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMTPAPI_FUNCS = {
    "سمتبابي_سمتبابي_هيدير": "smtpapi.SMTPAPIHeader",
    "سمتبابي_سمتبابي_هيدير_أضف_إلى": "smtpapi.SMTPAPIHeader.add_to",
    "سمتبابي_سمتبابي_هيدير_أضف_سوبستيتوتيون": "smtpapi.SMTPAPIHeader.add_substitution",
    "سمتبابي_سمتبابي_هيدير_أضف_سيكتيون": "smtpapi.SMTPAPIHeader.add_section",
    "سمتبابي_سمتبابي_هيدير_أضف_سيند_يتش_عند": "smtpapi.SMTPAPIHeader.add_send_each_at",
    "سمتبابي_سمتبابي_هيدير_أضف_صفّي": "smtpapi.SMTPAPIHeader.add_filter",
    "سمتبابي_سمتبابي_هيدير_أضف_فريد_ارج": "smtpapi.SMTPAPIHeader.add_unique_arg",
    "سمتبابي_سمتبابي_هيدير_أضف_كاتيجوري": "smtpapi.SMTPAPIHeader.add_category",
    "سمتبابي_سمتبابي_هيدير_جسون_نص": "smtpapi.SMTPAPIHeader.json_string",
    "سمتبابي_سمتبابي_هيدير_ضبط_اسم_جمّع_يد": "smtpapi.SMTPAPIHeader.set_asm_group_id",
    "سمتبابي_سمتبابي_هيدير_ضبط_توس": "smtpapi.SMTPAPIHeader.set_tos",
    "سمتبابي_سمتبابي_هيدير_ضبط_سوبستيتوتيونس": "smtpapi.SMTPAPIHeader.set_substitutions",
    "سمتبابي_سمتبابي_هيدير_ضبط_سيكتيونس": "smtpapi.SMTPAPIHeader.set_sections",
    "سمتبابي_سمتبابي_هيدير_ضبط_سيند_عند": "smtpapi.SMTPAPIHeader.set_send_at",
    "سمتبابي_سمتبابي_هيدير_ضبط_سيند_يتش_عند": "smtpapi.SMTPAPIHeader.set_send_each_at",
    "سمتبابي_سمتبابي_هيدير_ضبط_فريد_ارجس": "smtpapi.SMTPAPIHeader.set_unique_args",
    "سمتبابي_سمتبابي_هيدير_ضبط_كاتيجوريس": "smtpapi.SMTPAPIHeader.set_categories",
    "سمتبابي_سمتبابي_هيدير_ضبط_يب_بول": "smtpapi.SMTPAPIHeader.set_ip_pool",
}

SMTPAPI_CONSTS = {
}

IMPORT_MODULES = ['smtpapi']
IMPORT_CHECK = r"(?<![\w.])(?:smtpapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMTPAPI_HELP = [
    "# smtpapi - مكتبة smtpapi للغة APL",
]

_SMTPAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smtpapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMTPAPI_CONSTS:
        return SMTPAPI_CONSTS[word]
    if word in SMTPAPI_FUNCS:
        return SMTPAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMTPAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMTPAPI_TOKEN.sub(_smtpapi_replace, text)

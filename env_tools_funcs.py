"""مولّد تلقائياً — مكتبة env_tools لـ APL.

مكتبة env_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية env_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENV_TOOLS_FUNCS = {
    "ينف_تولس_ابلي_ينف": "env_tools.apply_env",
    "ينف_تولس_جلب_ينفورسيمينت_كونتيكست": "env_tools.get_enforcement_context",
    "ينف_تولس_حمّل_ينف": "env_tools.load_env",
    "ينف_تولس_سترتوبول": "env_tools.strtobool",
    "ينف_تولس_ناميد_نص_IO": "env_tools.NamedStringIO",
    "ينف_تولس_ينف_إلى_منطقي": "env_tools.env_to_bool",
}

ENV_TOOLS_CONSTS = {
}

IMPORT_MODULES = ['env_tools']
IMPORT_CHECK = r"(?<![\w.])(?:env_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENV_TOOLS_HELP = [
    "# env_tools - مكتبة env_tools للغة APL",
]

_ENV_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _env_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENV_TOOLS_CONSTS:
        return ENV_TOOLS_CONSTS[word]
    if word in ENV_TOOLS_FUNCS:
        return ENV_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENV_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENV_TOOLS_TOKEN.sub(_env_tools_replace, text)

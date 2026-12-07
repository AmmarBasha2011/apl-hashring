"""مولّد تلقائياً — مكتبة hashring لـ APL.

مكتبة hashring للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hashring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HASHRING_FUNCS = {
    "هاشرينج_هاشرينج_هاش_رينج": "hashring.hashring.HashRing",
    "هاشرينج_هاشرينج_هاش_رينج_جلب_نود": "hashring.hashring.HashRing.get_node",
    "هاشرينج_هاشرينج_هاش_رينج_جلب_نود_بوس": "hashring.hashring.HashRing.get_node_pos",
    "هاشرينج_هاشرينج_هاش_رينج_جين_مفتاح": "hashring.hashring.HashRing.gen_key",
    "هاشرينج_هاشرينج_هاش_رينج_كرر_نوديس": "hashring.hashring.HashRing.iterate_nodes",
}

HASHRING_CONSTS = {
}

IMPORT_MODULES = ['hashring', 'hashring.hashring']
IMPORT_CHECK = r"(?<![\w.])(?:hashring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HASHRING_HELP = [
    "# hashring - مكتبة hashring للغة APL",
]

_HASHRING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hashring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HASHRING_CONSTS:
        return HASHRING_CONSTS[word]
    if word in HASHRING_FUNCS:
        return HASHRING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HASHRING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HASHRING_TOKEN.sub(_hashring_replace, text)

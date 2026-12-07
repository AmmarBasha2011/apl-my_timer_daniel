"""مولّد تلقائياً — مكتبة my_timer_daniel لـ APL.

مكتبة my_timer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية my_timer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MY_TIMER_DANIEL_FUNCS = {
    "مي_تيمير_تيمير_تيمير": "my_timer.timer.Timer",
    "مي_تيمير_تيمير_تيمير_إيقاف": "my_timer.timer.Timer.stop",
    "مي_تيمير_تيمير_تيمير_بدء": "my_timer.timer.Timer.start",
    "مي_تيمير_تيمير_تيمير_برينت_منقضي_وقت": "my_timer.timer.Timer.print_elapsed_time",
    "مي_تيمير_تيمير_تيمير_ريسيت": "my_timer.timer.Timer.reset",
    "مي_تيمير_تيمير_تيمير_فورمات_منقضي_وقت": "my_timer.timer.Timer.format_elapsed_time",
    "مي_تيمير_تيمير_تيمير_لاب": "my_timer.timer.Timer.lap",
    "مي_تيمير_تيمير_تيمير_منقضي": "my_timer.timer.Timer.elapsed",
}

MY_TIMER_DANIEL_CONSTS = {
}

IMPORT_MODULES = ['my_timer', 'my_timer.timer']
IMPORT_CHECK = r"(?<![\w.])(?:my_timer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MY_TIMER_DANIEL_HELP = [
    "# my_timer_daniel - مكتبة my_timer للغة APL",
]

_MY_TIMER_DANIEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _my_timer_daniel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MY_TIMER_DANIEL_CONSTS:
        return MY_TIMER_DANIEL_CONSTS[word]
    if word in MY_TIMER_DANIEL_FUNCS:
        return MY_TIMER_DANIEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MY_TIMER_DANIEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MY_TIMER_DANIEL_TOKEN.sub(_my_timer_daniel_replace, text)

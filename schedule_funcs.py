"""مولّد تلقائياً — مكتبة schedule لـ APL.

جدولة المهام.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية schedule، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCHEDULE_FUNCS = {
    "جدولة_التالي_شغّل": "schedule.next_run",
    "جدولة_امسح": "schedule.clear",
    "جدولة_جلب_جوبس": "schedule.get_jobs",
    "جدولة_جوب": "schedule.Job",
    "جدولة_جوب_إلى": "schedule.Job.to",
    "جدولة_جوب_تاج": "schedule.Job.tag",
    "جدولة_جوب_دو": "schedule.Job.do",
    "جدولة_جوب_شغّل": "schedule.Job.run",
    "جدولة_جوب_عند": "schedule.Job.at",
    "جدولة_جوب_ونتيل": "schedule.Job.until",
    "جدولة_ستشيدول_خطأ": "schedule.ScheduleError",
    "جدولة_ستشيدول_قيمة_خطأ": "schedule.ScheduleValueError",
    "جدولة_ستشيدولير": "schedule.Scheduler",
    "جدولة_ستشيدولير_امسح": "schedule.Scheduler.clear",
    "جدولة_ستشيدولير_جلب_التالي_شغّل": "schedule.Scheduler.get_next_run",
    "جدولة_ستشيدولير_جلب_جوبس": "schedule.Scheduler.get_jobs",
    "جدولة_ستشيدولير_شغّل_بيندينج": "schedule.Scheduler.run_pending",
    "جدولة_ستشيدولير_شغّل_كل": "schedule.Scheduler.run_all",
    "جدولة_ستشيدولير_كانسيل_جوب": "schedule.Scheduler.cancel_job",
    "جدولة_ستشيدولير_يفيري": "schedule.Scheduler.every",
    "جدولة_شغّل_بيندينج": "schedule.run_pending",
    "جدولة_شغّل_كل": "schedule.run_all",
    "جدولة_كانسيل_جوب": "schedule.CancelJob",
    "جدولة_كانسيل_جوب_2": "schedule.cancel_job",
    "جدولة_كرر": "schedule.repeat",
    "جدولة_يدل_ثوانٍ": "schedule.idle_seconds",
    "جدولة_يفيري": "schedule.every",
    "جدولة_ينتيرفال_خطأ": "schedule.IntervalError",
}

SCHEDULE_CONSTS = {
}

IMPORT_MODULES = ['schedule']
IMPORT_CHECK = r"(?<![\w.])(?:schedule)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCHEDULE_HELP = [
    "# schedule - جدولة المهام",
]

_SCHEDULE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _schedule_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCHEDULE_CONSTS:
        return SCHEDULE_CONSTS[word]
    if word in SCHEDULE_FUNCS:
        return SCHEDULE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCHEDULE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCHEDULE_TOKEN.sub(_schedule_replace, text)

Last updated: 2026-12-04

# مكتبة schedule للغة APL

جدولة المهام. كلمات عربية للغة APL تلف حزمة Python الحقيقية `schedule`.

## التثبيت

```
عمار مكتبة تحميل schedule
```

أو من داخل مشروعك:

```apl
استورد schedule
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `schedule`، فلازم تكون متسطبة:

```
pip install schedule
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جدولة_التالي_شغّل` | `schedule.next_run` | دالة |
| `جدولة_امسح` | `schedule.clear` | دالة |
| `جدولة_جلب_جوبس` | `schedule.get_jobs` | دالة |
| `جدولة_جوب` | `schedule.Job` | دالة |
| `جدولة_جوب_إلى` | `schedule.Job.to` | دالة |
| `جدولة_جوب_تاج` | `schedule.Job.tag` | دالة |
| `جدولة_جوب_دو` | `schedule.Job.do` | دالة |
| `جدولة_جوب_شغّل` | `schedule.Job.run` | دالة |
| `جدولة_جوب_عند` | `schedule.Job.at` | دالة |
| `جدولة_جوب_ونتيل` | `schedule.Job.until` | دالة |
| `جدولة_ستشيدول_خطأ` | `schedule.ScheduleError` | دالة |
| `جدولة_ستشيدول_قيمة_خطأ` | `schedule.ScheduleValueError` | دالة |
| `جدولة_ستشيدولير` | `schedule.Scheduler` | دالة |
| `جدولة_ستشيدولير_امسح` | `schedule.Scheduler.clear` | دالة |
| `جدولة_ستشيدولير_جلب_التالي_شغّل` | `schedule.Scheduler.get_next_run` | دالة |
| `جدولة_ستشيدولير_جلب_جوبس` | `schedule.Scheduler.get_jobs` | دالة |
| `جدولة_ستشيدولير_شغّل_بيندينج` | `schedule.Scheduler.run_pending` | دالة |
| `جدولة_ستشيدولير_شغّل_كل` | `schedule.Scheduler.run_all` | دالة |
| `جدولة_ستشيدولير_كانسيل_جوب` | `schedule.Scheduler.cancel_job` | دالة |
| `جدولة_ستشيدولير_يفيري` | `schedule.Scheduler.every` | دالة |
| `جدولة_شغّل_بيندينج` | `schedule.run_pending` | دالة |
| `جدولة_شغّل_كل` | `schedule.run_all` | دالة |
| `جدولة_كانسيل_جوب` | `schedule.CancelJob` | دالة |
| `جدولة_كانسيل_جوب_2` | `schedule.cancel_job` | دالة |
| `جدولة_كرر` | `schedule.repeat` | دالة |
| `جدولة_يدل_ثوانٍ` | `schedule.idle_seconds` | دالة |
| `جدولة_يفيري` | `schedule.every` | دالة |
| `جدولة_ينتيرفال_خطأ` | `schedule.IntervalError` | دالة |

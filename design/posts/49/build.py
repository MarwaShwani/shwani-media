"""Post 49 (Tue 15 Dec 21:00): carousel «خطاب التغطية في 4 فقرات قصيرة», 7 slides. Slate row (49-51).
The example (a fresh graduate applying to an invented company) is said on screen. Ends on the CV bot."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("slate", 7)
S = "سيرتك وعملك"
letter = ('<div class="z" style="width:936px;border-radius:26px;background:#FBF7EF;color:' + DK + ';padding:36px 44px;display:flex;flex-direction:column;gap:16px;box-shadow:0 22px 44px rgba(0,0,0,.2)">'
          + "".join(f'<div style="display:flex;gap:18px;align-items:center"><span style="width:16px;height:{h}px;border-radius:8px;background:{c};flex-shrink:0"></span>'
                    f'<span style="font-size:30px;font-weight:600">{t}</span></div>'
                    for t, h, c in [("لمن تكتب، ولأيّ وظيفة", 56, TE), ("لماذا أنت: مهارة بمثال", 90, TL), ("لماذا هذه الشركة", 56, SG), ("طلب المقابلة والشكر", 40, RO)])
          + '</div>')
SLIDES = [
    R.cover(S, "خطاب التغطية<br>في 4 فقرات قصيرة", letter, "صفحة واحدة ترسلها مع سيرتك، تقول ما لا تقوله السيرة."),
    R.lesson(2, S, 1, "لمن تكتب، ولأيّ وظيفة", "اسم الشخص أو القسم إن عرفته، واسم الوظيفة كما في الإعلان.",
             example="أتقدّم لوظيفة مساعد فني صيانة حاسوب التي أعلنتم عنها.", example_label="مثال من الخيال"),
    R.lesson(3, S, 2, "لماذا أنت", "مهارة واحدة تحتاجها الوظيفة، ومعها مثال حقيقي مما فعلت.",
             example="صنتُ أجهزة مختبر المدرسة في مشروع تخرّجي، وأعدتُ تشغيل 12 حاسوباً.", example_label="مثال من الخيال"),
    R.lesson(4, S, 3, "لماذا هذه الشركة", "سطر يقول إنك تعرف من هم، لا خطاب واحد ترسله للجميع.",
             example="أتابع عملكم في صيانة شبكات المدارس، وأريد أن أتعلّم فيه.", example_label="مثال من الخيال"),
    R.lesson(5, S, 4, "اطلب المقابلة، واشكر", "جملة تطلب موعداً، وشكر قصير، واسمك وطريق التواصل معك.",
             example="يسعدني أن أشرح لكم أكثر في مقابلة. شكراً لوقتكم.", example_label="مثال"),
    R.points(6, S, "قبل أن ترسله", [
        ("صفحة واحدة", "أربع فقرات قصيرة تكفي."),
        ("لا تكرّر سيرتك", "اختر منها شيئاً واحداً واشرحه."),
        ("اسم الشركة صحيح", "خطأ في اسمها يكفي ليُغلق الخطاب."),
    ]),
    R.closing(S, "اكتبه من هاتفك", "بوت السيرة يكتب لك سيرتك وخطاب التغطية معاً.",
              next_ep=("ابحث في تيليغرام عن", '<span class="ltr">Sira_Thatiya_CV_bot</span>'),
              save="احفظ المنشور، وأرسله لصديق يبحث عن عمل."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

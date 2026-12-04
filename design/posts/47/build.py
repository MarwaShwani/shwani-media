"""Post 47 (Mon 14 Dec 21:00): carousel «اختبر نفسك: 5 أسئلة في الأعداد المركبة», 7 slides. Sage row.
All five questions and answers are from the maths booklet's own «اختبر نفسك – الفصل الأول» (assets/booklets/math p-08).
They are the booklet's practice questions, not marked as ministerial, so the post does not call them ministerial."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("sage", 7)
S = "اختبر نفسك · الرياضيات"
SRC = "الفصل الأول: الأعداد المركبة"
Q = [
    (f"أكمل: {m('i³')} = ؟ و {m('i⁴')} = ؟", f"{m('i³ = −i')} و {m('i⁴ = 1')}"),
    (f"ما مرافق العدد {m('3 − 2i')}؟", m("3 + 2i")),
    (f"إذا كان المميز {m('b² − 4ac')} سالباً، فإن جذري المعادلة التربيعية يكونان:", "عددين مركبين مترافقين."),
    (f"بسّط إلى أبسط صورة: {m('i²³')}", f"{m('i²³ = i³ = −i')}، لأن 23 = 4 × 5 + 3."),
    (f"ضع بالصيغة الاعتيادية: {m('2i ÷ (1 + i)')}", f"{m('1 + i')}، بضرب البسط والمقام بالمرافق {m('1 − i')}."),
]
SLIDES = [R.cover(S, "5 أسئلة في الأعداد<br>المركبة، كم تعرف؟", R.sheets([page_img("math", 8)], h=600, rot=(-3,)),
                  "من ملزمة الرياضيات المبسطة، الثالث المهني. فكّر قبل أن تقرأ الجواب.", size=78)]
SLIDES += [qslide(R, S, i + 2, i + 1, q, SRC, a) for i, (q, a) in enumerate(Q)]
SLIDES.append(R.closing(S, "كم سؤالاً عرفت؟", "اكتب رقمك من 5 في التعليقات.",
                        next_ep=("الملزمة كاملة مجاناً", "اكتب «رياضيات» في التعليقات"),
                        save="احفظ المنشور، وأرسله لزميلك في الصف."))
if __name__ == "__main__":
    build(HERE, SLIDES)

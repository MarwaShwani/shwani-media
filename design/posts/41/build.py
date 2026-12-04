"""Post 41: carousel «اختبر نفسك: 5 أسئلة وزارية», 7 slides. Row 14, teal.
All five questions and answers are copied from the physics booklet's ministerial review of chapter 1 (assets/booklets/phys p-17),
with the exam session and year printed there. The answer sits under each question."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("teal", 7)
S = "اختبر نفسك · الطبيعيات"
Q = [
    ("علّل: يكوّر السابح جسمه عندما يقفز من منصة القفز.", "وزاري: د2 2016، د3 2018",
     "لزيادة سرعته الزاوية، لأن تكوّر الجسم يسبب نقصاً في عزم القصور الذاتي.", None),
    ("علّل: تُصمَّم مخارج الطرق ومضمار سباق السيارات بشكل مائل.", "وزاري: د3 2022",
     "لتمكين السيارة من الانعطاف دون الاعتماد على قوة الاحتكاك.", None),
    ("في الحركة الدائرية المنتظمة تكون السرعة المماسية:", "وزاري: ت2016، ت2017",
     "ثابتة المقدار ومتغيرة الاتجاه.", ["متغيرة المقدار والاتجاه", "ثابتة المقدار والاتجاه", "ثابتة المقدار ومتغيرة الاتجاه"]),
    ("إن قوة الجاذبية المركزية في الحركة الدائرية تتناسب ...... مع نصف قطر المسار.", "وزاري: د2 2024", "عكسياً.", None),
    ("ما عزم القصور الذاتي؟", "وزاري: د1 2025", "هو المقاومة التي يبديها الجسم ضد أي تغيير في سرعته الدورانية.", None),
]


def qslide(i, k, q, src, ans, opts):
    o = ""
    if opts:
        o = ('<div class="z" style="display:flex;flex-direction:column;gap:12px;margin-top:26px">'
             + "".join(f'<div style="display:flex;gap:16px;align-items:center;font-size:32px;font-weight:600">{R.num(j, 48)}{t}</div>'
                       for j, t in enumerate(opts, 1)) + '</div>')
    body = (R.head(S, i) + GROW
            + f'<div class="z" style="display:flex;align-items:center;gap:20px"><span style="font-size:110px;font-weight:800;color:{RO};line-height:1">{k}</span>'
              f'<span class="card" style="padding:10px 22px;font-size:26px;font-weight:700">{src}</span></div>'
            + spacer(24) + f'<h1 style="font-size:60px;line-height:1.4">{q}</h1>' + o + spacer(40)
            + f'<div class="card z" style="padding:28px 36px"><div style="font-size:28px;font-weight:700;color:{TE};margin-bottom:8px">الجواب</div>'
              f'<div style="font-size:36px;font-weight:600;line-height:1.55">{ans}</div></div>'
            + GROW + R.bot())
    return R.pg(body)


SLIDES = [R.cover(S, "5 أسئلة وزارية،<br>كم تعرف منها؟", R.sheets([page_img("phys", 17)], h=600, rot=(-3,)),
                  "من الحركة الدائرية والدورانية، الثالث المهني. فكّر قبل أن تقرأ الجواب.", size=80)]
SLIDES += [qslide(i + 2, i + 1, *q) for i, q in enumerate(Q)]
SLIDES.append(R.closing(S, "كم سؤالاً عرفت؟", "اكتب رقمك من 5 في التعليقات. والأسئلة من ملزمة الطبيعيات المبسطة.",
                        next_ep=("الملزمة كاملة مجاناً", "اكتب «طبيعيات» في التعليقات"),
                        save="احفظ المنشور، وأرسله لزميلك في الصف."))
if __name__ == "__main__":
    build(HERE, SLIDES)

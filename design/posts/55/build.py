"""Post 55 (Fri 18 Dec 21:00): carousel «راجع بالملزمة في أسبوعين», 7 slides. Terracotta row (55-57).
Uses the free booklets (Marwa, 4 Dec: all 7 subjects ready, with ministerial questions). Pages shown: math p-08 (self-test), comp p-28 (laws table)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("terra", 7)
S = "ملازمنا المجانية"
SUBJ = ["الطبيعيات", "الرياضيات", "اللغة العربية", "اللغة الإنكليزية", "التربية الإسلامية", "صيانة الحاسوب", "المعالجات الدقيقة"]
week = ('<div class="z" style="display:grid;grid-template-columns:repeat(7,1fr);gap:10px">'
        + "".join(f'<div class="card" style="padding:16px 6px;text-align:center;font-size:26px;font-weight:700;line-height:1.4">{d}<br><span style="font-size:24px;font-weight:500;opacity:.8">{s}</span></div>'
                  for d, s in zip(["سبت", "أحد", "اثنين", "ثلاثاء", "أربعاء", "خميس", "جمعة"], ["طبيعيات", "رياضيات", "عربية", "إنكليزية", "إسلامية", "حاسوب", "معالجات"])) + '</div>')
chips = ('<div class="z" style="display:flex;flex-wrap:wrap;gap:12px;margin-top:20px">'
         + "".join(f'<span class="card" style="padding:10px 22px;border-radius:40px;font-size:28px;font-weight:700">{s}</span>' for s in SUBJ) + '</div>')
SLIDES = [
    R.cover(S, "راجع كل المواد<br>بالملزمة، في أسبوعين", R.sheets([page_img(b, 1) for b in ("phys", "math", "comp")], h=560, rot=(-6, 0, 6), gap=-120),
            "خطة بسيطة لمن يذاكر وحده. الملازم مجانية، للثالث المهني فرع صيانة الحاسوب.", size=76),
    R.lesson(2, S, 1, "مادة واحدة كل يوم", "سبع مواد في سبعة أيام، ثم تعيد الدورة في الأسبوع الثاني.", visual=week),
    R.lesson(3, S, 2, "الملخص أولاً", "اقرأ القانون أو القاعدة، ثم المثال المحلول تحته، قبل أن تحلّ وحدك."),
    R.visual(4, S, R.sheets([page_img("math", 8)], h=600, rot=(3,)), "ثم «اختبر نفسك»",
             "حلّ الأسئلة بلا نظر، ثم صحّح من الإجابات أسفل الصفحة."),
    R.lesson(5, S, 3, "الأسئلة الوزارية", "في كل ملزمة أسئلة وزارية. حلّها في الأسبوع الثاني، كأنك في الامتحان، بالساعة."),
    R.visual(6, S, R.crop_sheet(page_img("comp", 28), (.03, .02, .97, .45)), "والقوانين قبل النوم",
             "جدول القوانين في آخر الملزمة، خمس دقائق كل ليلة. واليومان الأخيران لأخطائك فقط."),
    R.closing(S, "اكتب اسم المادة<br>في التعليقات", "ونرسل لك ملزمتها في الرسائل، ملف PDF مجاناً.", visual=chips,
              save="احفظ الخطة، وأرسلها لزميلك في الصف."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

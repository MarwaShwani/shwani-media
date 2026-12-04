"""Post 40: carousel «مشروع التخرج 3: كيف تكتب مراجعك», 7 slides. Row 14, teal. Keeps the promise of post 26.
APA 7 basics (author, year, title, publisher; in-text (author, year); alphabetical list). Example references invented, said on screen."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("teal", 7)
S = "مشروع التخرج · الحلقة 3"
parts = [("المؤلف", TE), ("السنة", MU), ("العنوان", RO), ("الناشر", SG)]
ref = ('<div class="card z" style="padding:34px 40px">'
       '<div style="font-size:30px;font-weight:700;color:' + TE + ';margin-bottom:14px">مرجع من الخيال</div>'
       '<div style="font-size:36px;font-weight:600;line-height:1.9">'
       + " ".join(f'<span style="border-bottom:8px solid {c};padding-bottom:2px">{t}</span>' for t, c in
                  [("الحسن، علي.", TE), ("(2022).", MU), ("<i>تصميم العيادات الذكية</i>.", RO), ("بغداد: دار المعرفة.", SG)])
       + '</div><div style="display:flex;gap:22px;margin-top:22px;flex-wrap:wrap">'
       + "".join(f'<span style="display:flex;align-items:center;gap:10px;font-size:28px;font-weight:600"><span style="width:22px;height:22px;border-radius:11px;background:{c}"></span>{t}</span>' for t, c in parts)
       + '</div></div>')
lst = ('<div class="card z" style="padding:30px 38px;display:flex;flex-direction:column;gap:14px;font-size:32px;line-height:1.5">'
       + "".join(f'<div style="display:flex;gap:18px"><b style="color:{TE};flex-shrink:0">{k}</b><span>{t}</span></div>' for k, t in
                 [("أ", "أحمد، سارة. (2021). ..."), ("ح", "الحسن، علي. (2022). ..."), ("ك", "كريم، نور. (2020). ...")])
       + '</div>')
SLIDES = [
    R.cover(S, "كيف تكتب<br>مراجعك؟", ref, "أربعة أجزاء ثابتة، في كل مرجع."),
    R.lesson(2, S, 1, "اكتب المرجع وأنت تقرأ", "لا تؤجله إلى الأسبوع الأخير. كل كتاب أو مقال تأخذ منه، سجّله في ملف واحد فوراً."),
    R.lesson(3, S, 2, "أربعة أجزاء", "المؤلف، ثم السنة، ثم العنوان، ثم الناشر أو الرابط.", visual=ref),
    R.lesson(4, S, 3, "طريقة واحدة لكل المراجع", "اسأل مشرفك أيّ طريقة يريد، مثل APA، والتزم بها من أول مرجع إلى آخره.",
             example="نقطة وفاصلة في المكان نفسه، في كل مرجع.", example_label="الأهم"),
    R.lesson(5, S, 4, "في داخل البحث", "بعد كل معلومة أخذتها، اكتب اسم المؤلف والسنة بين قوسين.",
             example="تقلّل المواعيد الإلكترونية وقت الانتظار (الحسن، 2022).", example_label="مثال من الخيال"),
    R.lesson(6, S, 5, "رتّبها في آخر البحث", "قائمة واحدة مرتّبة حسب الحروف بأول اسم المؤلف.", visual=lst),
    R.closing("الحلقة القادمة", "مراجعك جاهزة", "سجّل وأنت تقرأ، وبأربعة أجزاء، وبطريقة واحدة، ثم رتّبها.",
              next_ep=("الحلقة 4", "كيف تصمّم عرض المناقشة"),
              save="نساعدك في التنسيق والمراجع، ولا نكتب البحث بدلاً منك. احفظه، وأرسله لطالب في سنته الأخيرة."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

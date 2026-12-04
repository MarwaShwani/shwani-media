"""Post 52 (Thu 17 Dec 12:30): carousel «صفحة انستغرام أم موقع بورتفوليو؟», 6 slides. Milky row (52-54).
Phone screens from SHWANI's own portfolio site; g052 shows AI-generated mockup scenes, so the AI label is on."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("milky", 6)
S = "موقع بورتفوليو"

def vs(ig, site):
    return (f'<div class="z" style="display:flex;gap:20px">'
            f'<div class="card" style="flex:1;padding:28px 30px"><div style="font-size:28px;font-weight:700;color:{TE};margin-bottom:10px">صفحة انستغرام</div>'
            f'<div style="font-size:32px;line-height:1.5">{ig}</div></div>'
            f'<div style="flex:1;padding:28px 30px;border-radius:34px;background:{DK};color:{CH}"><div style="font-size:28px;font-weight:700;color:{MU};margin-bottom:10px">موقع بورتفوليو</div>'
            f'<div style="font-size:32px;line-height:1.5">{site}</div></div></div>')

cover = (f'<div class="z" style="display:flex;justify-content:center;gap:40px;height:600px;align-items:center">'
         f'{phone(P("g052"), 260, -4, 10)}{phone(P("g029"), 260, 4, 10)}</div>')
SLIDES = [
    R.cover(S, "صفحة انستغرام،<br>أم موقع بورتفوليو؟", cover, "لا تختر واحداً. لكل منهما عمل مختلف، وهذا الفرق في 4 نقاط.", size=80),
    R.lesson(2, S, 1, "الترتيب", "في انستغرام يُرتَّب عملك بالتاريخ. في موقعك ترتّبه أنت.",
             visual=vs("الأحدث أولاً، ولو كان أضعف", "أفضل أعمالك أولاً، وكل نوع في قسم")),
    R.lesson(3, S, 2, "الشرح", "منشور واحد لا يتّسع لقصة مشروع كامل.",
             visual=vs("صورة ونص قصير يُطوى", "صفحة لكل عمل: ماذا صنعت، ولمن، وكيف")),
    R.lesson(4, S, 3, "من يستطيع أن يراه", "بعض أصحاب العمل لا يملكون حساباً، أو يفتحون الرابط من حاسوب العمل.",
             visual=vs("يحتاج التطبيق غالباً", "رابط يُفتح في أي متصفح")),
    R.lesson(5, S, 4, "لمن هو", "حسابك قد يُقيَّد أو يتغيّر شكله. موقعك يبقى كما صمّمته.",
             visual=vs("قواعد المنصة", "مكانك أنت")),
    R.closing(S, "انستغرام يجذب،<br>والموقع يُقنع", "ضع رابط موقعك في البايو، فيصل إليه من أعجبه منشورك. اكتب «بورتفوليو» في التعليقات، ونرسل لك التفاصيل.",
              save="الصور من موقع أعمالنا. احفظ المنشور، وأرسله لمن يعرض أعماله."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

"""Post 59: carousel «أعمالنا 5: منيو ورقي بثلاث طيّات», 5 slides. Charcoal row. Prices hidden in the menu sheets."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("charcoal", 5)
S = "أعمالنا · الحلقة 5"
AB = lambda n: A("alien-burger", n + ".jpg")


def sheet(n, h):
    w = int(h * 1123 / 794)
    return (f'<div class="z" style="margin:0 -72px;width:1080px;display:flex;justify-content:center;flex-shrink:0">'
            f'<div style="width:{min(w, 1000)}px;height:{h}px;border-radius:10px;background:{url(fit(AB(n), 2000, int(2000 * 794 / 1123)))} center/cover;'
            f'box-shadow:0 26px 50px rgba(0,0,0,.5);border:2px solid rgba(242,233,216,.12)"></div></div>')


SLIDES = [
    R.cover(S, "منيو يُطوى<br>ثلاث طيّات", sheet("triOut", 600),
            "ورقة بالعرض، وجهان للطباعة، صمّمناها لمطعم «ألين برگر».", size=84),
    R.visual(2, S, sheet("triOut", 700), "الوجه الخارجي",
             "الغلاف في المقدمة، ومعلومات المطعم على الخلف، والمشروبات في الطيّة الداخلية."),
    R.visual(3, S, sheet("triIn", 700), "الوجه الداخلي",
             "البرگر والتويستر والجانبية، لكل قسم طيّة كاملة."),
    R.visual(4, S, R.crop_sheet(AB("triIn"), (0.667, 0.0, 1.0, 0.5), w=700), "لكل وجبة صورتها ووصفها",
             "يعرف الزبون ما في الوجبة قبل أن يطلب، وعلامة «حار» تميّز الحار منها."),
    R.closing(S, "مطعمك يحتاج<br>منيو جديداً؟", "اكتب «منيو» في التعليقات، ونرسل لك كيف نبدأ.",
              next_ep=("الحلقة 6", "منيو إلكتروني يفكّك الوجبة"),
              save="احفظ المنشور، وأرسله لصاحب مطعم."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

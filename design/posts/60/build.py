"""Post 60: carousel «أعمالنا 6: منيو إلكتروني يفكّك الوجبة», 6 slides. Charcoal row. Phone screenshots 390x844 @3x, prices hidden."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("charcoal", 6)
S = "أعمالنا · الحلقة 6"
AB = lambda n: A("alien-burger", n + ".jpg")

trio = (f'<div class="z" style="display:flex;justify-content:center;align-items:center;height:640px">'
        f'<div style="margin-left:-60px">{phone(AB("m-menu"), 250, -6, 30)}</div>'
        f'<div style="z-index:2;position:relative">{phone(AB("m-explode"), 280)}</div>'
        f'<div style="margin-right:-60px">{phone(AB("m-twister"), 250, 6, 30)}</div></div>')

SLIDES = [
    R.cover(S, "منيو إلكتروني<br>يفكّك الوجبة", trio,
            "موقع لمطعم «ألين برگر» يفتحه الزبون من هاتفه.", size=84),
    R.visual(2, S, one(AB("m-hero")), "صفحة أولى تفتح الشهية", "وجبات تطفو على الأسود، وجمر يتطاير خلفها."),
    R.visual(3, S, one(AB("m-menu")), "المنيو بأقسامه", "برگر وتويستر وجانبية ومشروبات، بلمسة واحدة."),
    R.visual(4, S, one(AB("m-explode")), "اضغط الوجبة فتتفكّك", "كل مكوّن برقمه واسمه ووصفه، طبقة طبقة."),
    R.visual(5, S, R.band(AB("d-detail"), 620, inset=True, radius=30), "ويعمل على الحاسوب أيضاً",
             "ومعه سلة طلب، ينسخ الزبون طلبه ويرسله للمطعم."),
    R.closing(S, "تريد موقعاً<br>لمطعمك؟", "اكتب «موقع» في التعليقات، ونرسل لك التفاصيل.",
              save="احفظ المنشور، وأرسله لصاحب مطعم.",
              visual=spacer(40) + f'<div class="z" style="display:flex;justify-content:flex-start">{phone(AB("m-drinks"), 230, -5)}</div>'),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

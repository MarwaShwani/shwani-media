"""Post 44 (Sun 13 Dec 12:30): carousel «قبل أن تصمّم 4: أول 5 قطع يحتاجها محلّك الجديد», 7 slides. Charcoal row (with 43, 45).
Keeps the promise of post 28. The example is the invented jewellery shop «ياقوت» from post 9 (said on screen). No phone number."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("charcoal", 7)
S = "قبل أن تصمّم · الحلقة 4"
C = "#FBF7EF"

def box(inner, w=936, h=430, bg=C, pad=40, extra=""):
    return f'<div class="z" style="width:{w}px;height:{h}px;border-radius:30px;background:{bg};display:flex;align-items:center;justify-content:center;gap:40px;padding:{pad}px;{extra}">{inner}</div>'

logos = box(f'<div style="display:flex;flex-direction:column;gap:30px;align-items:center">{ylogo(.9)}'
            f'<div style="display:flex;gap:40px;align-items:center"><div style="background:{YDEEP};border-radius:22px;padding:22px 30px">{ylogo(.55, word=C)}</div>'
            f'<div style="background:{YRED};border-radius:22px;padding:22px">{gem(80, fill=C, facet=YGREY, line=YRED)}</div></div></div>', h=460)
sign = box(f'<div style="width:840px;height:250px;border-radius:18px;background:{YDEEP};display:flex;align-items:center;justify-content:center;box-shadow:0 20px 40px rgba(0,0,0,.35)">{ylogo(1.1, word=C)}</div>', bg=MU, h=400)
card = box(f'<div style="width:560px;height:330px;border-radius:18px;background:{C};box-shadow:0 22px 44px rgba(0,0,0,.28);padding:40px;display:flex;flex-direction:column;justify-content:space-between">'
           f'{ylogo(.6)}<div style="color:{YDEEP}"><div style="font-size:30px;font-weight:800">اسم صاحب المحل</div><div style="font-size:26px;opacity:.75">الصفة · حساب انستغرام</div></div></div>', bg=SL, h=430)
bag = box(f'<div style="position:relative;width:360px;height:380px"><div style="position:absolute;left:105px;top:0;width:150px;height:110px;border:14px solid {YDEEP};border-bottom:none;border-radius:75px 75px 0 0"></div>'
          f'<div style="position:absolute;top:80px;width:360px;height:300px;border-radius:16px;background:{YRED};display:flex;align-items:center;justify-content:center;box-shadow:0 22px 40px rgba(0,0,0,.3)">{gem(130, fill=C, facet=YGREY, line=YRED)}</div></div>'
          f'<div style="width:220px;height:220px;border-radius:20px;background:{YDEEP};display:flex;align-items:center;justify-content:center;box-shadow:0 22px 40px rgba(0,0,0,.3)">{gem(110)}</div>', bg=CH, h=440)
circ = lambda inner, bg: f'<div style="width:150px;height:150px;border-radius:75px;background:{bg};display:flex;align-items:center;justify-content:center;border:6px solid {C};flex-shrink:0">{inner}</div>'
social = box(f'<div style="display:flex;flex-direction:column;align-items:center;gap:30px"><div style="width:230px;height:230px;border-radius:115px;background:{YDEEP};display:flex;align-items:center;justify-content:center;border:8px solid {YRED}">{gem(130)}</div>'
             f'<div style="display:flex;gap:26px">' + "".join(circ(f'<span style="font-size:26px;font-weight:700;color:{C}">{t}</span>', b) for t, b in [("جديد", YRED), ("الخواتم", YDEEP), ("العناوين", YRED), ("آراء", YDEEP)]) + '</div></div>', bg=TL, h=470)

SLIDES = [
    R.cover(S, "أول 5 قطع<br>يحتاجها محلّك الجديد", logos, "قبل الإعلانات والهدايا، هذه القطع الخمس أولاً. المثال محل من الخيال: «ياقوت»."),
    R.lesson(2, S, 1, "الشعار بثلاث نسخ", "ملوّن، وأبيض على خلفية داكنة، والرمز وحده للأماكن الصغيرة.", visual=logos),
    R.lesson(3, S, 2, "اللافتة", "أول ما يراه الزبون من الشارع. الاسم واضح من بعيد، وبلا تفاصيل كثيرة.", visual=sign),
    R.lesson(4, S, 3, "بطاقة العمل", "تبقى في يد الزبون بعد أن يخرج. الشعار والاسم وطريق تواصل واحد يكفي.", visual=card),
    R.lesson(5, S, 4, "الكيس أو العلبة", "تخرج مع كل قطعة تبيعها، فيحمل الزبون اسمك في الشارع.", visual=bag),
    R.lesson(6, S, 5, "صورة الحساب والهايلايت", "صفحتك على انستغرام هي واجهتك الثانية. الرمز في الصورة، وأغلفة بلون واحد.", visual=social),
    R.closing("الحلقة القادمة", "ابدأ بالشعار،<br>والباقي يُبنى عليه", "خمس قطع بألوان وخط واحد، فيعرفك الزبون أينما رآك.",
              next_ep=("الحلقة 5", "ماذا تكتب على لافتة محلّك"),
              save="تحتاج هوية محلّك كاملة؟ اكتب «هوية» في التعليقات. واحفظ المنشور لصاحب محل جديد."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

"""Post 58: carousel «أعمالنا 4: هوية ألين برگر», 6 slides. Charcoal row (139-141 with 59 and 60), Marwa 20 Dec 2026.
Images: screenshots of the Alien Burger site (artifact GtvRhxLvwhz1ZJ5FVhtB7k) in assets/alien-burger/. No price anywhere."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("charcoal", 6)
S = "أعمالنا · الحلقة 4"
AB = lambda n: A("alien-burger", n + ".jpg")
CARD = "#131512"


def nat(n, w=936, maxh=640):
    """The screenshot at its own proportions (no crop, no blurred fill), centred on its card colour."""
    from PIL import Image
    iw, ih = Image.open(AB(n)).size
    h = min(maxh, int(w * ih / iw))
    return (f'<div class="z" style="width:{w}px;height:{h}px;flex-shrink:0;border-radius:30px;background:{CARD} {url(AB(n))} center/contain no-repeat;'
            f'box-shadow:0 18px 40px rgba(0,0,0,.3)"></div>')

cover_vis = (f'<div class="z" style="display:flex;gap:24px;height:560px">'
             f'<div style="flex:1;border-radius:30px;background:{CARD} {url(AB("b-logo"))} center/contain no-repeat"></div>'
             f'<div style="flex:1;border-radius:30px;background:{url(fit(AB("food-classic"), 900, 1120, shift=(0, -.2)))} center/cover"></div></div>')

SLIDES = [
    R.cover(S, "مطعم برگر<br>بهوية من كوكب آخر", cover_vis,
            "هوية كاملة صمّمناها لمطعم «ألين برگر»: الشعار والألوان والخطوط والملصقات.", size=80),
    R.visual(2, S, spacer(130) + nat("b-logo"), "شعار يُتذكّر من أول نظرة",
             "برگر بعينين وقرنَي استشعار. اسم المطعم نفسه صار رسماً."),
    R.visual(3, S, nat("b-cols"), "ألوان من الجمر والكوكب",
             "أسود الفحم قاعدة، وأخضر الكوكب لمسة غريبة، والبرتقالي والأحمر لحرارة الشواء."),
    R.visual(4, S, spacer(230) + nat("b-type"), "خطّان فقط",
             "لالزار العريض للعناوين، وكايرو للنصوص حتى تُقرأ أوصاف الوجبات بسهولة."),
    R.visual(5, S, spacer(200) + nat("b-use"), "ملصقات تحمل روح المطعم",
             "«على الجمر» و«من كوكب آخر» تتكرّر على الأكياس والأكواب والمنشورات."),
    R.closing(S, "هويتك تبدأ<br>من فكرة اسمك", "اكتب «هوية» في التعليقات، ونرسل لك كيف نبدأ.",
              next_ep=("الحلقة 5", "منيو ورقي بثلاث طيّات"),
              save="احفظ المنشور، وأرسله لصاحب مطعم أو محل جديد."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)

"""Post 39: single image «موقعك بلغتين على هاتف زبونك». Row 13, milky. The shop «ياقوت» is invented (post 9), said on screen."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("milky")
RED, NAVY = "#861211", "#0E2931"


def phone(rtl, rot):
    d = "rtl" if rtl else "ltr"
    name, tag, btn, items, loc = (("ياقوت", "مجوهرات بتصميم خاص", "اطلب الآن", ("خواتم", "قلائد", "هدايا"), "بغداد، الكرادة") if rtl else
                             ("YAQOOT", "Handmade jewellery", "Order now", ("Rings", "Chains", "Gifts"), "Baghdad, Karrada"))
    gem = f'<div style="width:46px;height:46px;background:{RED};transform:rotate(45deg);border-radius:8px;margin:6px auto 0"></div>'
    tiles = "".join(f'<div style="flex:1;background:#F4F4F2;border-radius:16px;padding:14px 4px;text-align:center;font-size:24px;font-weight:600;min-width:0">'
                    f'<div style="width:40px;height:40px;border-radius:20px;background:#EBC4C1;margin:0 auto 8px"></div>{t}</div>' for t in items)
    return (f'<div style="width:380px;height:640px;border-radius:56px;background:{DK};padding:16px;transform:rotate({rot}deg);'
            f'box-shadow:0 28px 54px rgba(0,0,0,.30)"><div dir="{d}" style="width:100%;height:100%;border-radius:42px;overflow:hidden;background:#fff;color:{NAVY};'
            f'display:flex;flex-direction:column">'
            f'<div style="background:{NAVY};color:#F4F4F2;padding:40px 24px 30px;text-align:center">{gem}'
            f'<div style="font-size:46px;font-weight:800;margin-top:22px">{name}</div><div style="font-size:24px;opacity:.85;margin-top:6px">{tag}</div></div>'
            f'<div style="display:flex;gap:12px;padding:22px 18px">{tiles}</div>'
            f'<div style="margin:6px 18px;background:{RED};color:#fff;border-radius:30px;padding:16px;text-align:center;font-size:28px;font-weight:700">{btn}</div>'
            f'<div style="margin:18px 18px 0;display:flex;align-items:center;gap:12px;background:#F4F4F2;border-radius:16px;padding:16px 18px;font-size:24px;font-weight:600">'
            f'<span style="width:22px;height:22px;border-radius:11px 11px 11px 0;background:{RED};transform:rotate(-45deg);flex-shrink:0"></span>{loc}</div>'
            f'</div></div>')


pair = (f'<div class="z" style="display:flex;justify-content:center;gap:40px;padding-top:10px">{phone(False, -4)}{phone(True, 4)}</div>')
SLIDES = [R.single("المواقع الإلكترونية", pair, "موقعك بلغتين،<br>على هاتف زبونك",
                   "صفحة واحدة تكلّم كل زبون بلغته. محل «ياقوت» من الخيال.",
                   ask="بأيّ لغة يبحث زبائنك عنك؟ اكتبها في التعليقات.", title_size=72)]
if __name__ == "__main__":
    build(HERE, SLIDES)

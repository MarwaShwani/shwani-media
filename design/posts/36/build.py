"""Post 36: single image «أيّ سيرة تقرأ أولاً؟». Row 12, slate. Two invented CVs (same person, «حسين أحمد», from fiction)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("slate")
L = lambda w, h=12, c="rgba(32,33,38,.16)", mt=10: f'<div style="width:{w}%;height:{h}px;border-radius:{h // 2}px;background:{c};margin-top:{mt}px"></div>'


def messy():
    lines = "".join(L(w, 9, mt=7) for w in (96, 88, 99, 92, 97, 85, 98, 90, 94, 99, 87, 96, 91, 98, 84, 95, 97, 89))
    return (f'<div style="width:400px;height:540px;background:#fff;border-radius:14px;padding:26px 24px;color:{DK};overflow:hidden;'
            f'box-shadow:0 22px 46px rgba(0,0,0,.28);transform:rotate(-3deg)">'
            f'<div style="font-size:26px;font-weight:800">حسين أحمد</div>'
            f'<div style="display:flex;gap:10px;margin-top:8px">{L(30, 9, TE, 0)}{L(25, 9, SL, 0)}{L(30, 9, MU, 0)}</div>'
            f'{lines}<div style="display:flex;gap:12px">{L(45, 9, mt=12)}{L(45, 9, mt=12)}</div>{L(97, 9)}{L(93, 9)}{L(88, 9)}</div>')


def clean():
    sec = lambda t, ws: (f'<div style="font-size:24px;font-weight:800;color:{SL};margin-top:24px">{t}</div>' + "".join(L(w) for w in ws))
    return (f'<div style="width:400px;height:540px;background:#fff;border-radius:14px;padding:30px 30px;color:{DK};overflow:hidden;'
            f'box-shadow:0 22px 46px rgba(0,0,0,.28);transform:rotate(3deg)">'
            f'<div style="font-size:34px;font-weight:800">حسين أحمد</div>'
            f'<div style="font-size:24px;font-weight:500;opacity:.75;margin-top:4px">مهندس برمجيات</div>'
            f'<div style="height:4px;background:{TE};border-radius:2px;margin-top:16px"></div>'
            + sec("الخبرة", (80, 64)) + sec("التعليم", (70,)) + sec("المهارات", (55, 48)) + '</div>')


num = lambda k: (f'<span class="ltr" style="position:absolute;top:-26px;left:30px;width:76px;height:76px;border-radius:38px;background:{DK};color:{CH};'
                 f'display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800;z-index:3">{k}</span>')
pair = (f'<div class="z" style="display:flex;justify-content:center;gap:56px;padding-top:30px">'
        f'<div style="position:relative">{num(1)}{messy()}</div><div style="position:relative">{num(2)}{clean()}</div></div>')
SLIDES = [R.single("السيرة الذاتية", pair, "أيّ سيرة تقرأ<br>أولاً؟", "المعلومات نفسها في الاثنتين. سيرة «حسين أحمد» من الخيال.",
                   ask="اكتب 1 أو 2 في التعليقات، وقل لنا لماذا.", title_size=72)]
if __name__ == "__main__":
    build(HERE, SLIDES)

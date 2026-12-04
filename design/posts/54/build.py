"""Post 54 (Fri 18 Dec 12:30): single image «بطاقة العمل: 4 أشياء تكفي». Milky row. Invented shop «ياقوت» (said on screen). No phone number shown."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("milky")
C = "#FBF7EF"
card = (f'<div class="z" style="display:flex;justify-content:center;padding:20px 0"><div style="width:720px;height:420px;border-radius:22px;background:{YDEEP};color:{C};padding:46px 50px;'
        f'display:flex;justify-content:space-between;box-shadow:0 26px 50px rgba(0,0,0,.28);transform:rotate(-2deg)">'
        f'<div style="display:flex;flex-direction:column;justify-content:space-between">{ylogo(.75, word=C)}'
        f'<div><div style="font-size:34px;font-weight:800">اسم صاحب المحل</div><div style="font-size:26px;opacity:.8">الصفة · حساب انستغرام</div></div></div>'
        f'<div style="align-self:flex-end;width:120px;height:120px;border-radius:14px;background:{C};padding:14px;display:grid;grid-template-columns:repeat(4,1fr);gap:6px">'
        + "".join(f'<div style="background:{YDEEP if b else C};border-radius:3px"></div>' for b in [1,0,1,1,0,1,0,1,1,1,0,0,1,0,1,1]) + '</div></div></div>')
items = ('<div class="z" style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:6px">'
         + "".join(f'<div class="card" style="padding:16px 24px;font-size:30px;font-weight:700;display:flex;gap:14px;align-items:center">{R.num(k, 52)}{t}</div>'
                   for k, t in enumerate(["الشعار", "الاسم والصفة", "طريق تواصل أو اثنان", "رمز لموقعك"], 1)) + '</div>')
SLIDES = [R.single("قبل أن تطبع", card + spacer(24) + items, "بطاقة العمل:<br>4 أشياء تكفي",
                   "كل ما زاد عليها يصغّر الخط ويضيّع العين. المثال محل من الخيال: «ياقوت».",
                   ask="ماذا تضع أنت على بطاقتك؟ اكتب في التعليقات.", gap=30, title_size=70)]
if __name__ == "__main__":
    build(HERE, SLIDES)

"""Post 31: reel «قبل وبعد 3: صفحة كلها نص، وصفحة من ملزمتنا». Row 11, sage.

The «before» page is drawn (shapes, a page that is all text with the law lost in a paragraph) and said on screen
to be an illustration; the «after» is the real first page of our free maths booklet (assets/booklets/math p-02,
no correction boxes on it). Same structure as reel 24: which one do you understand faster, a wipe, three changes.
Voice: Cleo (the before/after series)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, DESIGN)
from reelkit import *  # noqa
from kit2 import row, page_img

K = Kit("sage"); R = K.R
SERIES = "قبل وبعد · الحلقة 3"
INTRO = load_intro(HERE, 3.0)
(T1, T2, T3, T4, T5), DUR = timeline([INTRO, 5.2, 7.6, 11.0, 8.0])
DUR_DESIGN = DUR
VO_PLAN = [
    (0.0, "نفسُ الدرسِ في صفحتين. أيُّهما تفهمُها أسرع؟", None),
    (T2 + .5, "الثانية، لأنها مرتّبة.", None),
    (T3 + .3, "نفسُ الدرس، قبلُ وبعد.", None),
    (T4 + .3, "أولاً: عنوانٌ يقولُ لك ما في الدرس.", None),
    (T4 + 3.8, "ثانياً: القانونُ وحدَه في مربّع.", None),
    (T4 + 7.2, "ثالثاً: لونٌ لكلِّ رمز، ومعناهُ بجانبه.", None),
    (T5 + .3, "صفحةٌ تُفهمُ بسرعة: عنوانٌ واضح، وقانونٌ في مربّع، ولونٌ لكلِّ رمز.", None),
    (T5 + 3.6, "احفظْه، وأرسلْه لزميلِك في الصف.", T5 + 3.5),
]
VO = load_vo(HERE)
if VO:
    DUR = VO["dur"]
ICON_SET = ["book", "pen", "check", "search", "doc", "clip"]
GREY = "rgba(32,33,38,.17)"
PAGE = page_img("math", 2)
BOX = (.06, .06, .95, .84)          # the part of the page shown: title, definition, the law and its coloured arrows
W_, H_ = Image.open(PAGE).size
RATIO = ((BOX[3] - BOX[1]) * H_) / ((BOX[2] - BOX[0]) * W_)


def bar(w, c=GREY, h=.55):
    return f'<div style="width:{w}%;height:{h}em;border-radius:.3em;background:{c};flex-shrink:0"></div>'


def before(w):
    """A page that is all text: one long block, the law somewhere in the middle of a line, no colours."""
    lines = "".join(bar(100 if k % 5 else 93) for k in range(16))
    law = (f'<div style="display:flex;gap:.5em;align-items:center">{bar(30)}<span style="font-size:1.1em;font-weight:700;color:#555;direction:ltr;white-space:nowrap">'
           f'z = a + bi</span>{bar(30)}</div>')
    inner = bar(48, "rgba(32,33,38,.4)", .8) + lines + law + lines + "".join(bar(100 if k % 4 else 90) for k in range(12))
    return (f'<div style="width:{w}px;height:{w * RATIO:.0f}px;background:#FFFDF7;border-radius:14px;padding:{w * .06:.0f}px;font-size:{w / 24:.1f}px;'
            f'display:flex;flex-direction:column;gap:.5em;box-shadow:0 26px 60px rgba(0,0,0,.28);overflow:hidden">{inner}</div>')


def after(w, radius=14):
    return region(PAGE, BOX, w, radius=radius, extra="background-color:#fff")[0]


def frac(fx0, fy0, fx1, fy1, x0, y0, w):
    """Page fractions -> screen box for a region shown at (x0, y0), w wide."""
    k = w / (BOX[2] - BOX[0])
    h = w * RATIO / (BOX[3] - BOX[1])
    return (x0 + (fx0 - BOX[0]) * k, y0 + (fy0 - BOX[1]) * h, (fx1 - fx0) * k, (fy1 - fy0) * h)


def label(t, text, x, y, w):
    return R.el(t, f'<span style="display:inline-block;background:{CH};color:{DK};border-radius:40px;padding:10px 34px;font-size:44px;font-weight:800">{text}</span>',
                "pop", d=.4, style=f"position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:center")


def scene1():
    pw = 420
    body = (R.txt(None, "نفس الدرس في صفحتين.", 330, 66, weight=700)
            + R.txt(None, "أيّهما تفهم أسرع؟", 430, 84)
            + f'<div class="ab" style="left:{540 + 15}px;top:620px">{before(pw)}</div>'
            + f'<div class="ab" style="left:{540 - 15 - pw}px;top:620px">{after(pw)}</div>'
            + f'<div class="ab" style="left:555px;width:{pw}px;top:{620 + pw * RATIO + 20:.0f}px;text-align:center;font-size:52px;font-weight:800">أ</div>'
            + f'<div class="ab" style="left:105px;width:{pw}px;top:{620 + pw * RATIO + 20:.0f}px;text-align:center;font-size:52px;font-weight:800">ب</div>'
            + K.think(.2, INTRO - .8, top=1330))
    return R.scene(T1, T2, body, cue=None)


def scene2():
    t, pw = T2, 420
    body = (R.txt(None, "نفس الدرس في صفحتين.", 330, 66, weight=700)
            + R.txt(None, "أيّهما تفهم أسرع؟", 430, 84)
            + f'<div class="ab" style="left:555px;top:620px;{anims(an("dim", t + .9, .5))}">{before(pw)}</div>'
            + f'<div class="ab" style="left:105px;top:620px;transform-origin:center;{anims(an("pulse", t + .7, .6, "ease-in-out", "none"))}">{after(pw)}</div>'
            + R.cursor([(t + .1, 700, 1500, "show"), (t + .6, 320, 860, "tap"), (t + 1.3, 520, 1500, "hide")])
            + R.txt(t + 1.0, "ب، لأنها مرتّبة.", 1215, 58, kind="pop", cue="pop", color=DK)
            + R.txt(t + 1.8, "الصفحة «أ» رسم توضيحي، و«ب» من ملزمتنا.", 1310, 38, weight=500, kind="fade"))
    return R.scene(t, T3, body, enter="fade", cue=None)


def scene3():
    t, pw = T3, 700
    ph = pw * RATIO
    x0, y0 = 190, 520
    d0, d1 = t + 1.6, t + 4.6
    name = R.uid("wipe")
    R.kf.append(f"@keyframes {name}{{from{{clip-path:inset(0 0 0 100%)}}to{{clip-path:inset(0 0 0 0)}}}}")
    hname = R.uid("hand")
    R.kf.append(f"@keyframes {hname}{{from{{transform:translateX({pw}px)}}to{{transform:translateX(0)}}}}")
    aft = f'<div class="ab" style="left:0;top:0;clip-path:inset(0 0 0 100%);{anims(an(name, d0, d1 - d0, "cubic-bezier(.45,0,.25,1)"))}">{after(pw)}</div>'
    handle = (f'<div class="ab" style="left:-4px;top:-20px;width:8px;height:{ph + 40:.0f}px;background:{TE};border-radius:4px;'
              f'transform:translateX({pw}px);{anims(an(hname, d0, d1 - d0, "cubic-bezier(.45,0,.25,1)"))}"></div>')
    R.cue(d0, "swipe")
    stack = f'<div class="ab" style="left:{x0}px;top:{y0}px;width:{pw}px;height:{ph:.0f}px">{before(pw)}{aft}{handle}</div>'
    hy = y0 + ph * .6
    body = (R.txt(t + .1, "نفس الدرس، قبل وبعد.", 330, 60, weight=800, kind="fade")
            + R.el(t + .2, stack, "up", d=.6, style="position:absolute;inset:0")
            + label(t + .5, "قبل", x0 + pw - 200, y0 + ph + 22, 200) + label(d1 - .2, "بعد", x0, y0 + ph + 22, 200)
            + R.cursor([(t + 1.0, x0 + pw + 60, hy, "show"), (d0, x0 + pw, hy, "down"), (d1, x0, hy, "move"), (d1 + .05, x0, hy, "up"),
                        (d1 + .6, x0 + 200, hy + 300, "hide")]))
    return R.scene(t, T4, body)


def scene4():
    t, pw = T4, 860
    x0, y0 = 110, 450
    steps = [(t + .4, "1", "عنوان يقول ما في الدرس", (.07, .07, .93, .175)),
             (t + 3.9, "2", "القانون وحده في مربّع", (.09, .29, .90, .37)),
             (t + 7.3, "3", "لون لكل رمز، ومعناه بجانبه", (.09, .37, .90, .47))]
    body = R.el(t + .1, f'<div class="ab" style="left:{x0}px;top:{y0}px">{after(pw, 24)}</div>', "fade", d=.4, style="position:absolute;inset:0")
    for k, (ts, n, text, fr) in enumerate(steps):
        end = steps[k + 1][0] - .1 if k < 2 else None
        x, y, w, h = frac(*fr, x0, y0, pw)
        body += K.box(ts + .3, round(x) - 8, round(y) - 8, round(w) + 16, round(h) + 16, out=end)
        body += R.txt(ts + .2, f"{n}. {text}", 340, 58, kind="pop", cue="pop", out=end)
    return R.scene(t, T5, body)


def scene_end():
    return R.scene(T5, None, K.end(T5, "صفحة تُفهم بسرعة:", ["عنوان واضح", "القانون في مربّع", "لون لكل رمز"],
                                   "أرسله لزميلك في الصف", line="والملزمة مجاناً: اكتب «رياضيات»."))


def cover():
    C = row("sage")
    vis = (f'<div class="z" style="position:relative;height:600px">'
           f'<div style="position:absolute;left:540px;top:40px;transform:rotate(4deg);opacity:.92">{before(430)}</div>'
           f'<div style="position:absolute;left:90px;top:30px;transform:rotate(-3deg)">{after(430)}</div></div>')
    return C.cover(SERIES, "صفحة كلها نص،<br>وصفحة من ملزمتنا", vis, "نفس الدرس، قبل وبعد.", swipe=False, size=76)


def build():
    body = (R.touches(ICON_SET, opacity=.08, seed=31) + K.chrome(SERIES) + scene1() + scene2() + scene3() + scene4() + scene_end())
    return K.page(body)


if __name__ == "__main__":
    html = build()
    reel_cover(HERE, cover())
    stills = [0.0, T2 + 2.0, T3 + 1.0, T3 + 3.0, T3 + 6.0, T4 + 1.5, T4 + 5.0, T4 + 9.0, T5 + 4.5]
    R.render(HERE, html, DUR, stills=[RT(x) for x in stills], voice=VO["voice"] if VO else None)

"""Post 43: reel «خدمة جديدة: موقع بورتفوليو», on the charcoal of row 15, built like reel 11 (the SHWANI film).
Replaces the AlManar film (Marwa, 4 Dec: no more AlManar posts; new service: portfolio websites).
The screens are SHWANI's own portfolio site on a phone (assets/portfolio/, 390x844 screenshots); its scenes are
AI-made, so the AI label stays on. Voice: Bodi, as reel 11. No price; content between y=260 and y=1480.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, DESIGN)
from reel import *  # noqa: F401,F403
from rounded import lockup  # noqa: E402
from PIL import Image

MOCKS = os.path.join(DESIGN, "assets", "portfolio")
R = Reel(bg=DK, fg=CH, acc=MU)
SERIES = "خدمة جديدة"
ICON_SET = ["star", "pen", "doc", "mail", "square", "clip"]
PHOTO_D = 2.0                       # seconds per photo

# groups: (line on screen = what the voice says, [(mockup, label)])
GROUPS = [
    ("من أنت", [("g000", "الصفحة الأولى"), ("g011", "ما تؤمن به")]),
    ("ماذا صنعت", [("g052", "أعمالك"), ("g029", "كل عمل بقصته")]),
    ("ماذا تقدّم", [("g032", "خدماتك")]),
    ("وكيف يصلون إليك", [("g066", "التواصل")]),
]
N_PHOTOS = sum(len(g[1]) for g in GROUPS)
INTRO = load_intro(HERE, 2.0)       # the opening, question to first photo: as long as the voice needs
(T1, T2, T3), DUR = timeline([INTRO, N_PHOTOS * PHOTO_D + .6, 7.6])
ANSWER_D = 1.0                      # «في كل مكان.» heads the first photo for a second, then the group lines
DUR_DESIGN = DUR
SAVE_AT = 2.4                       # «احفظه...» comes after the last of the three ticks (t0 + 2.2)


def _group_starts():
    t, out = T2 + .2, []
    for gi, (_, items) in enumerate(GROUPS):
        out.append(T2 + ANSWER_D + .1 if gi == 0 else t)
        t += len(items) * PHOTO_D
    return out


# Voice-over (Bodi, Marwa 28 Oct): each sentence is said the moment its line is on screen, in this order.
# (design time, sentence, hold_at): if the sentence before runs long, the video waits at hold_at
# (default: just before the line, so the photo and the group line on screen wait with it).
# The opening is sized to the question as spoken (vo.py writes "intro"), so the question is never rushed.
_G = _group_starts()
VO_PLAN = [
    (0.0, "أعمالُك متفرّقةٌ بين الصورِ والملفّات. أين يراها زبونُك؟", None),
    (T2, "في رابطٍ واحد.", None),
    (_G[0], "من أنت،", None),
    (_G[1], "ماذا صنعت،", None),
    (_G[2], "ماذا تقدّم،", None),
    (_G[3], "وكيفَ يصلونَ إليك.", None),
    (T3, "موقعُ بورتفوليو: أعمالُك، وخدماتُك، وطريقُ التواصلِ معك.", None),
    (T3 + SAVE_AT, "احفظْه، وأرسلْه لمن يعرضُ أعمالَه.", T3 + SAVE_AT - .05),
]
VO = load_vo(HERE)
if VO:
    DUR = VO["dur"]


def mono(width, color=CH):
    svg = lockup(color, color, color)
    return svg.replace('<svg ', f'<svg style="width:{width}px;height:auto;display:block" ', 1) \
              .replace(' width="', ' data-w="', 1).replace(' height="1180"', '', 1)


def small(name, w=1100):
    """A web-sized copy of the screenshot next to the reel."""
    os.makedirs(os.path.join(HERE, "img"), exist_ok=True)
    out = os.path.join(HERE, "img", name + ".jpg")
    if not os.path.exists(out):
        im = Image.open(os.path.join(MOCKS, name + ".png")).convert("RGB")
        im.thumbnail((w, w), Image.LANCZOS)
        im.save(out, quality=90)
    with Image.open(out) as im:
        return out, im.size


def chrome():
    chip = (f'<span style="padding:12px 30px;border-radius:40px;border:3px solid {CH};font-size:32px;font-weight:600;color:{CH}">'
            f'{SERIES}</span>')
    return (f'<div style="position:absolute;right:80px;top:212px;z-index:3">{chip}</div>'
            f'<div style="position:absolute;left:80px;top:214px;z-index:3">{lockup_svg(250, CH)}</div>')


# ---------------- scene 1: the question, the logo, think ----------------
def scene1():
    lp, _ = small("g000")
    card = (f'<div style="margin:0 auto;width:330px;height:690px;border-radius:52px;background:#111;padding:14px;box-shadow:0 30px 70px rgba(0,0,0,.4)">'
            f'<div style="width:100%;height:100%;border-radius:40px;background:url(\'file://{lp}\') center top/cover"></div></div>')
    body = (
        R.txt(None, "أعمالك متفرّقة.<br>أين يراها زبونك؟", 340, 80)
        + R.el(0, card, "zoom", d=.5, style="position:absolute;left:150px;top:560px;width:780px")
        + R.think(.2, INTRO - .8, top=1290, ring=MU, card="rgba(242,233,216,.07)", edge="rgba(242,233,216,.24)", track="rgba(242,233,216,.2)")
    )
    return R.scene(0, T2, body, leave="sOutUp")


# ---------------- scene 2: the photos, group by group ----------------
def scene2():
    t = T2 + .2
    body = R.txt(T2, "في رابط واحد.", 318, 64, kind="pop", d=.5, out=T2 + ANSWER_D - .3)
    box_w, box_h, box_top = 1000, 880, 430
    for gi, (line, items) in enumerate(GROUPS):
        g0, g1 = t, t + len(items) * PHOTO_D
        if gi == 0:
            g0 = T2 + ANSWER_D + .1
        last = gi == len(GROUPS) - 1
        body += R.txt(g0, line, 318, 60, kind="fromR", out=None if last else g1 - .3)
        for name, label in items:
            path, (w, h) = small(name)
            k = min(box_w / w, box_h / h)
            pw, ph = int(w * k), int(h * k)
            x, y = (1080 - pw) // 2, box_top + (box_h - ph) // 2
            kb = f"kb{R.uid()}"
            R.kf.append(f"@keyframes {kb}{{from{{transform:scale(1)}}to{{transform:scale(1.07)}}}}")
            photo = (f'<div style="width:{pw}px;height:{ph}px;border-radius:48px;overflow:hidden;border:14px solid #111;box-shadow:0 30px 70px rgba(0,0,0,.4)">'
                     f'<img src="file://{path}" style="display:block;width:100%;height:100%;object-fit:cover;'
                     f'{anims(an(kb, t, PHOTO_D + .6, "linear", "both"))}"></div>')
            tag = (f'<div style="position:absolute;left:0;right:0;top:{ph + 26}px;display:flex;justify-content:center">'
                   f'<span style="padding:10px 32px;border-radius:36px;background:{CH};color:{DK};font-size:40px;font-weight:700">{label}</span></div>')
            end = t + PHOTO_D
            body += R.el(t, photo + tag, "fromL", d=.5, cue="swipe",
                         out=None if (last and name == items[-1][0]) else end - .05, out_d=.3,
                         style=f"position:absolute;left:{x}px;top:{y}px;width:{pw}px")
            t = end
    return R.scene(T2, T3, body, cue="whoosh")


# ---------------- scene 3: save and send ----------------
def scene3():
    t0 = T3
    html = R.endcard(t0, "موقع بورتفوليو فيه:", ["أعمالك", "خدماتك", "طريق التواصل"],
                     "أرسله لمن يعرض أعماله", card_bg="#2C2D34", card_fg=CH, tick_bg=MU, tick_fg=DK, send_bg=MU, send_fg=DK,
                     logo_color=CH, edge="rgba(242,233,216,.12)")
    return R.scene(t0, None, html + R.txt(t0 + SAVE_AT, "اكتب «بورتفوليو» ونرسل لك التفاصيل.", 900, 44, weight=600, kind="fade")
                   + R.txt(t0 + SAVE_AT + .4, "الصور من موقع أعمالنا، ومشاهده مولّدة بالذكاء الاصطناعي.", 990, 36, weight=500, kind="fade"))


def cover():
    path, (w, h) = small("g000")
    chip = (f'<span style="padding:14px 34px;border-radius:44px;border:3px solid {CH};font-size:34px;font-weight:600">{SERIES}</span>')
    photo = (f'<div class="ab" style="left:375px;top:400px;width:330px;height:680px;border-radius:52px;background:#111;padding:14px;'
             f'box-shadow:0 30px 70px rgba(0,0,0,.4)"><div style="width:100%;height:100%;border-radius:40px;'
             f'background:url(\'file://{path}\') center top/cover"></div></div>')
    body = (
        R.touches(ICON_SET, opacity=.1, seed=5)
        + f'<div class="ab" style="right:90px;top:310px">{chip}</div>'
        + photo
        + f'<div class="ab" style="right:90px;left:90px;top:1110px;font-size:96px;font-weight:800;line-height:1.22">موقع بورتفوليو</div>'
        + f'<div class="ab" style="right:90px;left:90px;top:1265px;font-size:44px;font-weight:600;line-height:1.6">أعمالك كلها في رابط واحد.</div>'
        + f'<div class="ab" style="left:90px;top:1510px">{lockup_svg(300, CH)}</div>'
    )
    return R.still_page(body)


def build():
    body = R.touches(ICON_SET, opacity=.1, seed=5) + chrome() + scene1() + scene2() + scene3()
    return R.page(body)


if __name__ == "__main__":
    html = build()
    stills = [0.0, 1.0, T2 + .5, T2 + 3, T2 + 7, T2 + 11, T2 + 15, T2 + 19, T3 + 1, T3 + 4, DUR - .1]
    R.render(HERE, html, DUR, cover_html=cover(), stills=[RT(x) if x < DUR - .1 else x for x in stills], voice=VO["voice"] if VO else None)

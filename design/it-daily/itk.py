"""Helpers for the daily IT posts (Marwa, 4 Dec 2026): five IT tips a day + three Iraqi-dialect stories.

Posts use kit2 rows (1080x1350, build() checks). Stories reuse stories/build.py (1080x1920, safe area 250-1670).
Every day file in days/ defines POSTS = [(slug, row-built slides, caption dict)] and STORIES, then calls run().
"""
import os, sys, json, asyncio, shutil
IT = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.dirname(IT)
REPO = os.path.dirname(DESIGN)
sys.path.insert(0, DESIGN)
from kit2 import *  # noqa
from kit2 import build as _build
sys.path.insert(0, os.path.join(DESIGN, "stories"))
import build as SB  # stories/build.py

SHW = "SHWANI COMPANY"


def L(t):
    """Latin text kept left-to-right."""
    return f'<span class="ltr" style="white-space:nowrap">{t}</span>'


def keys(*ks, R=None, size=44):
    s = R.s if R else ROWS["charcoal"]
    return ('<div class="z ltr" style="display:flex;justify-content:center;gap:16px;align-items:center">'
            + '<span style="font-size:40px;font-weight:700;opacity:.7">+</span>'.join(
                f'<span style="background:{s["card"]};color:{s["card_fg"]};border-radius:22px;padding:22px 34px;font-size:{size}px;'
                f'font-weight:800;box-shadow:0 8px 0 rgba(0,0,0,.25)">{k}</span>' for k in ks) + '</div>')


def msg(R, sender, body, link=None, tag=None, tag_bg=None):
    """A message bubble card (phone notification style)."""
    s = R.s
    t = (f'<span style="position:absolute;left:30px;top:-24px;background:{tag_bg or TE};color:{DK};border-radius:30px;'
         f'padding:8px 26px;font-size:28px;font-weight:800">{tag}</span>') if tag else ""
    lk = (f'<div class="ltr" style="margin-top:18px;font-size:30px;font-weight:600;color:{SL if s["card_fg"] == DK else MU};'
          f'text-decoration:underline;text-align:left">{link}</div>') if link else ""
    return (f'<div class="card z" style="position:relative;padding:34px 38px;border-radius:34px">{t}'
            f'<div style="display:flex;align-items:center;gap:18px;margin-bottom:16px">'
            f'<span style="width:62px;height:62px;border-radius:31px;background:{SL};flex-shrink:0"></span>'
            f'<span style="font-size:32px;font-weight:800">{sender}</span></div>'
            f'<div style="font-size:32px;font-weight:500;line-height:1.55">{body}</div>{lk}</div>')


def tiles(R, items, cols=3):
    """Big number/label tiles: items = [(big, label), ...]."""
    return (f'<div class="z" style="display:grid;grid-template-columns:repeat({cols},1fr);gap:20px">'
            + "".join(f'<div class="card" style="padding:34px 20px;text-align:center"><div class="ltr" style="font-size:96px;font-weight:800;line-height:1;color:{TE}">{b}</div>'
                      f'<div style="font-size:30px;font-weight:700;margin-top:14px;line-height:1.4">{l}</div></div>' for b, l in items) + '</div>')


def tips(R, items):
    """Compact numbered tips for a single-image post."""
    return ('<div class="z" style="display:flex;flex-direction:column;gap:14px">'
            + "".join(f'<div class="card" style="padding:20px 28px;display:flex;gap:20px;align-items:center;font-size:30px;font-weight:600;line-height:1.5">'
                      f'{R.num(k, 52)}<span>{t}</span></div>' for k, t in enumerate(items, 1)) + '</div>')


# ---------------------------------------------------------------- stories
def story(st):
    s = SB.STY[st.get("style", "poll")]
    body = (SB.top(s, st.get("chip", "سؤال اليوم")) + SB.spacer(84) + f'<h1 class="z">{st["q"]}</h1>' + SB.spacer(26)
            + f'<p class="sub z" style="color:{s["dim"]}">{st["sub"]}</p>' + SB.spacer(60)
            + SB.options(st["options"], s) + SB.GROW
            + SB.cta(st.get("cta", "دزلنا جوابك بالرسائل"), s) + SB.spacer(40) + SB.foot(s, st.get("who", "دزّها لصديقك")))
    return SB.page(body, s)


# ---------------------------------------------------------------- run
def run(date, posts, stories):
    """Build every post (with kit2 checks) and story, then copy them into posts/ in the repo."""
    out = os.path.join(IT, "out", date)
    made = []
    for n, (slug, slides, cap) in enumerate(posts, 1):
        here = os.path.join(out, f"{n}-{slug}")
        os.makedirs(here, exist_ok=True)
        _build(here, slides, cap["text"])
        dest = os.path.join(REPO, "posts", f"{date}-it-{n}-{slug}")
        os.makedirs(dest, exist_ok=True)
        for i in range(1, len(slides) + 1):
            shutil.copy(os.path.join(here, f"slide-{i}.png"), dest)
        made.append((n, slug, dest, len(slides)))
    sd = os.path.join(out, "stories")
    os.makedirs(os.path.join(sd, "html"), exist_ok=True)
    SB.check_text(stories)
    jobs = [(f"story-{k}", story(st), True) for k, st in enumerate(stories, 1)]
    bad = asyncio.run(SB.render_all(jobs, sd))
    if bad:
        print("STORY CHECK FAILED:", *bad, sep="\n  ")
        sys.exit(1)
    sdest = os.path.join(REPO, "posts", "stories", f"it-{date}")
    os.makedirs(sdest, exist_ok=True)
    for k in range(1, len(stories) + 1):
        shutil.copy(os.path.join(sd, f"story-{k}.png"), sdest)
    print("stories ok:", len(stories))
    return made

"""Helpers for the posts of 13-19 Dec 2026 (44-57): phone frame, the invented shop «ياقوت» (post 9), quiz slide."""
from kit2 import *  # noqa

YRED, YRED_M, YGREY, YDEEP = "#861211", "#B5413D", "#E2E2E0", "#0E2931"


def P(n):
    return A("portfolio", n + ".png")


def phone(path, w=330, rot=0, top=0):
    h = int(w * 844 / 390)
    return (f'<div style="width:{w + 28}px;height:{h + 28}px;border-radius:52px;background:{DK};padding:14px;flex-shrink:0;'
            f'transform:rotate({rot}deg) translateY({top}px);box-shadow:0 28px 54px rgba(0,0,0,.30)">'
            f'<div style="width:100%;height:100%;border-radius:40px;background:{url(fit(path, w * 2, h * 2))} center/cover"></div></div>')


def one(path, w=330):
    return f'<div class="z" style="display:flex;justify-content:center">{phone(path, w)}</div>'


def gem(size, fill=YRED, facet=YRED_M, line=YGREY):
    return (f'<svg aria-hidden="true" viewBox="0 0 120 104" width="{size}" height="{size * 104 / 120:.0f}" style="display:block;flex-shrink:0">'
            f'<path d="M30 4h60l26 30-56 66L4 34z" fill="{fill}"/>'
            f'<path d="M30 4l12 30L60 4l18 30L90 4M4 34h112M42 34l18 66 18-66" fill="none" stroke="{line}" stroke-width="3.2" stroke-linejoin="round" opacity=".55"/>'
            f'<path d="M42 34h36l-18 66z" fill="{facet}" opacity=".55"/></svg>')


def ylogo(scale=1.0, word=YDEEP, fill=YRED, facet=YRED_M, line=YGREY, sub=True):
    return (f'<div style="display:flex;align-items:center;gap:{int(22 * scale)}px">{gem(int(110 * scale), fill, facet, line)}'
            f'<div><div style="font-size:{int(76 * scale)}px;font-weight:800;line-height:1.05;color:{word};white-space:nowrap">ياقوت</div>'
            + (f'<div style="font-size:{max(24, int(30 * scale))}px;font-weight:500;color:{word};opacity:.8;white-space:nowrap">للمجوهرات</div>' if sub else "")
            + '</div></div>')


def qslide(R, chip, i, k, q, src, ans, label="الجواب"):
    body = (R.head(chip, i) + GROW
            + f'<div class="z" style="display:flex;align-items:center;gap:20px"><span style="font-size:110px;font-weight:800;color:{RO};line-height:1">{k}</span>'
              f'<span class="card" style="padding:10px 22px;font-size:26px;font-weight:700">{src}</span></div>'
            + spacer(24) + f'<h1 style="font-size:58px;line-height:1.45">{q}</h1>' + spacer(40)
            + f'<div class="card z" style="padding:28px 36px"><div style="font-size:28px;font-weight:700;color:{TE};margin-bottom:8px">{label}</div>'
              f'<div style="font-size:36px;font-weight:600;line-height:1.55">{ans}</div></div>'
            + GROW + R.bot())
    return R.pg(body)


def m(t):
    """A short formula, kept left-to-right inside Arabic text."""
    return f'<span class="ltr" style="font-family:Alexandria;white-space:nowrap">{t}</span>'

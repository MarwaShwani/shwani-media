"""Three trial reels (Marwa, 7 Dec 2026): animated 2D explainers in the manner of the story reels she sent,
about SHWANI's own services, with an Iraqi voice-over (ElevenLabs, «مؤمل العباس»).

    python3 trial-reels/trial.py r1 [--stills]

Each reel is 8 sentences; every sentence gets its own scene: a big keyword, a moving illustration, and the
sentence itself as a subtitle. The voice take is cut at its word timings (takes.json), each sentence is set
to peak at -10 dBFS and placed at the start of its scene, so the video follows the voice exactly.
House rules kept: no price, no phone number, the full SHWANI logo, Alexandria only, nothing under 34 px,
key content between y=260 and y=1480, the question on screen from frame one with the «فكّر قليلاً» clock,
a closing card worth saving with «أرسله لـ...», real recorded sounds only, no music.
"""
import json, os, sys, subprocess, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.dirname(HERE)
sys.path.insert(0, DESIGN)
import reel as RL  # noqa: E402
from reel import Reel, an, anims, lockup_svg, CH, MU, DK, TE, SL, TL, SG, RO, BOUNCE, EASE, SR  # noqa: E402

TAKES = json.load(open(os.path.join(HERE, "takes.json")))


# ------------------------------------------------------------------ voice
def cut_voice(key, pad=.55, intro_min=2.6, end_extra=1.4):
    """Cut takes/<key>.mp3 into sentences; return scene starts, total length, [(t, wav)]."""
    src = os.path.join(HERE, "takes", f"{key}.mp3")
    sent = TAKES[key]["sent"]
    outdir = os.path.join(HERE, key, "vo")
    os.makedirs(outdir, exist_ok=True)
    have = os.path.exists(src)
    x = RL._load_any(src) if have else None
    starts, voice, t = [], [], 0.0
    for i, (a, b) in enumerate(sent):
        d = b - a
        if i == 0:
            starts.append(0.0); vt = .15; L = max(intro_min, d + .15 + .5)
        elif i == len(sent) - 1:
            starts.append(t); vt = t + .5; L = max(5.6, .5 + d + end_extra)
        else:
            starts.append(t); vt = t + .15; L = d + .15 + pad
        if have:
            i0, i1 = int(max(0, a - .04) * SR), int(min(len(x) / SR, b + .14) * SR)
            seg = x[i0:i1].copy()
            f = int(.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f * 3:] *= np.linspace(1, 0, f * 3)
            seg = seg / (np.max(np.abs(seg)) or 1) * 10 ** (-10 / 20)
            p = os.path.join(outdir, f"{i + 1:02d}.wav")
            with wave.open(p, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
                w.writeframes((seg * 32767).astype(np.int16).tobytes())
            voice.append((vt, p))
        t = (L if i == 0 else t + L)
    return starts, t, (voice if have else None)


# ------------------------------------------------------------------ helpers
def rgba(hex_, a):
    h = hex_.lstrip("#")
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"


class Kit:
    def __init__(self, bg, fg, acc, card, cfg, series, icons):
        self.R = Reel(bg=bg, fg=fg, acc=acc)
        self.bg, self.fg, self.acc, self.card, self.cfg = bg, fg, acc, card, cfg
        self.series, self.icons = series, icons

    def kf(self, name, body):
        self.R.kf.append(f"@keyframes {name}{{{body}}}")
        return name

    def loop(self, name, period, t=0, ease="linear"):
        return f"{name} {period}s {ease} {t:.3f}s infinite"

    def chrome(self):
        R = self.R
        chip = (f'<span style="padding:12px 30px;border-radius:40px;border:3px solid {self.fg};font-size:34px;font-weight:600;color:{self.fg}">'
                f'{self.series}</span>')
        return (f'<div style="position:absolute;right:80px;top:212px;z-index:3">{chip}</div>'
                f'<div style="position:absolute;left:80px;top:214px;z-index:3">{lockup_svg(250, self.fg)}</div>')

    def head(self, t, text, top=330, size=70, out=None):
        return self.R.txt(t, text, top, size, kind="fromR", d=.55, out=out)

    def sub(self, t, text, top=1270, out=None):
        """The spoken sentence as a subtitle card."""
        R = self.R
        body = (f'<div style="display:inline-block;max-width:920px;padding:22px 40px;border-radius:34px;background:{rgba(self.fg, .1)};'
                f'border:2px solid {rgba(self.fg, .2)};font-size:44px;font-weight:600;line-height:1.5">{text}</div>')
        return R.el(t, body, "up", d=.45, out=out, out_d=.3, style=f"position:absolute;left:60px;width:960px;top:{top}px;text-align:center")

    def stage(self, t, svg, top=470, h=720, kind="pop", out=None, d=.6, cue=None, w=900):
        return self.R.el(t, svg, kind, d=d, out=out, out_d=.3, cue=cue,
                         style=f"position:absolute;left:{(1080 - w) // 2}px;top:{top}px;width:{w}px;height:{h}px")

    def at(self, t, html, kind="pop", d=.5, out=None, cue=None, style=""):
        return self.R.el(t, html, kind, d=d, out=out, out_d=.3, cue=cue, style=f"position:absolute;{style}")


def svg(w, h, inner, extra=""):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="display:block;overflow:visible;{extra}">{inner}</svg>'


def tick_badge(size, bg, fg):
    return (f'<svg viewBox="0 0 48 48" width="{size}" height="{size}"><circle cx="24" cy="24" r="24" fill="{bg}"/>'
            f'<path d="M14 24.5l6.5 6.5L34 17" fill="none" stroke="{fg}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def thermo(K, t, a, b, t0, t1, color):
    """A thermometer card whose number runs from a to b between t0 and t1, and whose column follows it."""
    fill = K.kf(K.R.uid("th"), f"from{{transform:scaleY({a / 100:.2f})}}to{{transform:scaleY({b / 100:.2f})}}")
    col = (f'<div style="position:absolute;left:31px;bottom:52px;width:22px;height:200px;border-radius:11px;background:{rgba(K.fg, .15)}"></div>'
           f'<div style="position:absolute;left:31px;bottom:52px;width:22px;height:200px;border-radius:11px;background:{color};transform-origin:bottom;'
           f'{anims(an(fill, t0, t1 - t0, "cubic-bezier(.3,0,.3,1)"))}"></div>'
           f'<div style="position:absolute;left:14px;bottom:0;width:56px;height:56px;border-radius:50%;background:{color}"></div>')
    num = f'<span data-count="{a}:{b}:{t0}:{t1}:0">{a}</span>°'
    return K.at(t, f'<div style="position:relative;width:84px;height:270px">{col}</div>'
                   f'<div style="font-size:52px;font-weight:800;margin-top:10px;direction:ltr;text-align:center">{num}</div>',
                "fromL", style="left:860px;top:560px;width:160px;text-align:center")


# ======================================================================= R1: computer maintenance
def r1():
    K = Kit(DK, CH, MU, "#2C2D34", CH, "صيانة الحاسوب", ["clock", "check", "search", "case"])
    R = K.R
    S, DUR, VOICE = cut_voice("r1", pad=.75)
    T = S + [DUR]
    body = R.touches(["circle", "square", "check", "search", "clock", "case"], opacity=.08, seed=11) + K.chrome()
    spin = K.kf("fan", "from{transform:rotate(0)}to{transform:rotate(360deg)}")
    rise = K.kf("rise", "0%{transform:translateY(0);opacity:0}30%{opacity:.9}100%{transform:translateY(-140px);opacity:0}")

    def fan(cx, cy, r, period, t0, dust=0.0, blade=MU):
        blades = "".join(f'<path d="M0 0 C {r * .2} {-r * .5}, {r * .7} {-r * .7}, {r * .9} {-r * .2} Z" fill="{blade}" transform="rotate({k * 72})"/>'
                         for k in range(5))
        return (f'<g transform="translate({cx} {cy})"><circle r="{r + 14}" fill="#1A1B20" stroke="{rgba(CH, .35)}" stroke-width="4"/>'
                f'<g style="transform-box:fill-box;transform-origin:center;animation:{K.loop(spin, period, t0)}">{blades}</g>'
                f'<circle r="{r * .22}" fill="{CH}"/></g>')

    def laptop(screen_inner, w=760, g=False):
        h = int(w * .62)
        return (lambda x: x if g else svg(w, h + 60, x))(
                   f'<rect x="40" y="0" width="{w - 80}" height="{h}" rx="26" fill="#111216" stroke="{rgba(CH, .5)}" stroke-width="5"/>'
                   f'<rect x="64" y="24" width="{w - 128}" height="{h - 48}" rx="12" fill="#2C2D34"/>{screen_inner}'
                   f'<path d="M0 {h + 8} h{w} l-40 44 h-{w - 80} z" fill="#3A3B43" stroke="{rgba(CH, .5)}" stroke-width="5" stroke-linejoin="round"/>')

    # --- 1: the question, a hot slow laptop
    t0, t1 = T[0], T[1]
    waves = "".join(f'<path d="M{x} 300 q 18 -30 0 -60 q -18 -30 0 -60" fill="none" stroke="{TE}" stroke-width="9" stroke-linecap="round" '
                    f'style="animation:{K.loop(rise, 1.6, k * .4)}"/>' for k, x in enumerate([250, 380, 510]))
    loader = (f'<g transform="translate(380 230)"><circle r="54" fill="none" stroke="{rgba(CH, .2)}" stroke-width="12"/>'
              f'<circle r="54" fill="none" stroke="{MU}" stroke-width="12" stroke-dasharray="90 400" stroke-linecap="round" '
              f'style="transform-box:fill-box;transform-origin:center;animation:{K.loop(spin, 2.4, 0)}"/></g>')
    s1 = (R.txt(None, "لابتوبك يحمى ويعلگ؟", 330, 76)
          + K.stage(0, svg(760, 600, f'<g transform="translate(0 130)">{laptop(loader, g=True)}</g><g transform="translate(0 -110)">{waves}</g>'),
                    top=500, h=560, kind="zoom", w=760)
          + K.sub(.15, "لابتوبك صار يحمى ويعلگ؟ تدري شنو صاير جوّا؟", top=1110)
          + R.think(.3, max(1.2, t1 - 1.1), top=1330, ring=MU, card="rgba(242,233,216,.07)", edge="rgba(242,233,216,.24)", track="rgba(242,233,216,.2)"))
    body += R.scene(t0, t1, s1, leave="sOutUp")

    # --- 2: open it: screws turn out, the cover lifts, the inside shows
    t0, t1 = T[1], T[2]
    unscrew = K.kf("unscrew", "0%{transform:rotate(0);opacity:1}70%{transform:rotate(-540deg);opacity:1}100%{transform:rotate(-540deg) translateY(-40px);opacity:0}")
    lift = K.kf("lift", "from{transform:none;opacity:1}to{transform:translate(260px,-160px) rotate(14deg);opacity:0}")
    board = (f'<rect x="20" y="20" width="820" height="520" rx="30" fill="#1E5F4D" stroke="{rgba(CH, .4)}" stroke-width="5"/>'
             + "".join(f'<path d="M{60 + k * 40} 500 v-{60 + (k * 37) % 90} h{20 + k % 3 * 10}" fill="none" stroke="{rgba(MU, .45)}" stroke-width="4"/>' for k in range(12))
             + fan(240, 250, 120, 2.2, t0)
             + f'<rect x="440" y="150" width="150" height="150" rx="14" fill="#C9CCD3"/><rect x="470" y="180" width="90" height="90" rx="8" fill="#9EA2AB"/>'
             + f'<rect x="630" y="100" width="170" height="250" rx="16" fill="#3A3B43" stroke="{rgba(CH, .5)}" stroke-width="4"/><circle cx="715" cy="200" r="55" fill="#55565F"/>'
             + f'<rect x="440" y="360" width="360" height="44" rx="6" fill="{MU}"/><rect x="440" y="420" width="360" height="44" rx="6" fill="{MU}"/>')
    screws = "".join(f'<g transform="translate({x} {y})"><g style="transform-box:fill-box;transform-origin:center;{anims(an(unscrew, t0 + .35 + k * .18, .7, "ease-in-out"))}">'
                     f'<circle r="20" fill="#C9CCD3"/><path d="M-11 0h22M0 -11v22" stroke="#55565F" stroke-width="5"/></g></g>'
                     for k, (x, y) in enumerate([(60, 60), (800, 60), (60, 500), (800, 500)]))
    cover = (f'<g style="transform-box:fill-box;transform-origin:center;{anims(an(lift, t0 + 1.3, .7, "cubic-bezier(.5,0,.6,1)", "forwards"))}">'
             f'<rect x="20" y="20" width="820" height="520" rx="30" fill="#3A3B43" stroke="{rgba(CH, .5)}" stroke-width="5"/>'
             + "".join(f'<rect x="{120 + k * 60}" y="430" width="30" height="70" rx="12" fill="#2C2D34"/>' for k in range(10)) + "</g>")
    for k in range(4):
        R.cue(t0 + .35 + k * .18, "click")
    R.cue(t0 + 1.3, "swipe")
    s2 = (K.head(t0, "خلّي نفتحه سوا")
          + K.stage(t0, svg(860, 560, board + cover + screws), top=520, h=580, kind="up", w=860)
          + K.sub(t0 + .15, "خلّي نفتحه سوا."))
    body += R.scene(t0, t1, s2)

    # --- 3: dust: a slow dusty fan, the heat climbs
    t0, t1 = T[2], T[3]
    rng = np.random.default_rng(4)
    dust = "".join(f'<circle cx="{int(rng.integers(150, 610))}" cy="{int(rng.integers(90, 520))}" r="{int(rng.integers(6, 16))}" fill="#9A968C" '
                   f'style="{anims(an("pop", t0 + .3 + k * .03, .4))}"/>' for k in range(46))
    s3 = (K.head(t0, "١. الغبار")
          + K.stage(t0, svg(760, 620, fan(380, 305, 230, 4.5, t0) + dust), top=500, h=640, kind="zoom", w=760)
          + thermo(K, t0 + .3, 48, 92, t0 + .8, t1 - .6, TE)
          + K.sub(t0 + .15, "أول شي: الغبار. يسدّ المروحة، والحرارة تصعد."))
    body += R.scene(t0, t1, s3)

    # --- 4: thermal paste, dried and cracked
    t0, t1 = T[3], T[4]
    crack = "".join(f'<path d="{d}" fill="none" stroke="#5C5648" stroke-width="6" stroke-linecap="round" stroke-dasharray="260" stroke-dashoffset="260" '
                    f'style="{anims(an("draw", t0 + .6 + k * .25, .6, "ease-out"))}"/>'
                    for k, d in enumerate(["M260 260 l60 40 l-20 60 l70 30", "M420 220 l-40 70 l50 50", "M330 420 l80 -30 l30 50", "M480 330 l40 60"]))
    chip = (f'<rect x="140" y="120" width="480" height="440" rx="30" fill="#C9CCD3"/>'
            f'<rect x="200" y="180" width="360" height="320" rx="20" fill="#A9A28E"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#BEB59C"/>' for x, y, r in [(270, 250, 40), (450, 240, 50), (360, 400, 60), (500, 440, 36)])
            + crack)
    tube = K.at(t0 + 1.4, svg(200, 280, f'<rect x="60" y="20" width="80" height="200" rx="18" fill="{CH}"/><path d="M80 220h40v40h-40z" fill="{MU}"/>'
                                        f'<text x="100" y="140" fill="{DK}" font-size="40" font-weight="800" text-anchor="middle" font-family="Alexandria">جاف</text>'),
                "fromL", style="left:830px;top:900px", cue="drop")
    s4 = (K.head(t0, "٢. المعجون الحراري")
          + K.stage(t0, svg(760, 640, chip), top=500, h=660, kind="pop", w=760)
          + tube + K.sub(t0 + .15, "ثاني شي: المعجون الحراري، يجفّ ويّا الوقت."))
    body += R.scene(t0, t1, s4)

    # --- 5: the old hard disk, slow loading
    t0, t1 = T[4], T[5]
    hdd = (f'<rect x="60" y="40" width="640" height="460" rx="30" fill="#3A3B43" stroke="{rgba(CH, .5)}" stroke-width="5"/>'
           f'<g style="transform-box:fill-box;transform-origin:center;animation:{K.loop(spin, 1.2, t0)}"><circle cx="330" cy="270" r="190" fill="#8E929B"/>'
           f'<path d="M330 80 a190 190 0 0 1 150 70" stroke="{CH}" stroke-width="8" fill="none" opacity=".6"/><circle cx="330" cy="270" r="40" fill="#55565F"/></g>'
           f'<path d="M640 110 L470 300" stroke="{MU}" stroke-width="16" stroke-linecap="round"/><circle cx="640" cy="110" r="26" fill="{MU}"/>')
    slow = K.kf("slow", "0%{transform:scaleX(0)}100%{transform:scaleX(.27)}")
    bar = (f'<div style="width:760px;height:44px;border-radius:22px;background:{rgba(CH, .15)};overflow:hidden">'
           f'<div style="height:100%;width:100%;background:{TE};transform-origin:right;{anims(an(slow, t0 + .4, t1 - t0 - .8, "linear"))}"></div></div>'
           f'<div style="margin-top:14px;font-size:40px;font-weight:700">يحمّل... <span data-count="0:27:{t0 + .4}:{t1 - .4}:0">0</span>٪</div>')
    s5 = (K.head(t0, "٣. الهارد القديم")
          + K.stage(t0, svg(760, 540, hdd), top=480, h=540, kind="zoom", w=760)
          + K.at(t0 + .5, bar, "up", style="left:160px;top:1060px;width:760px;text-align:center")
          + K.sub(t0 + .15, "وثالث شي: الهارد القديم، هو سبب البطء.", top=1280))
    body += R.scene(t0, t1, s5)

    # --- 6: what SHWANI does: four steps tick in with the words
    t0, t1 = T[5], T[6]
    w0 = TAKES["r1"]["sent"][5][0]
    steps = [("نفتح الجهاز", 16.24), ("ننظّف المروحة", 16.92), ("نبدّل المعجون", 17.84), ("نركّب هارد SSD", 19.09)]
    rows = ""
    for k, (label, wt) in enumerate(steps):
        tk = t0 + .15 + (wt - w0)
        R.cue(tk, "select")
        rows += K.at(tk, f'<div style="display:flex;align-items:center;gap:28px;padding:26px 40px;border-radius:34px;background:{K.card};'
                         f'border:2px solid {rgba(CH, .14)}">{tick_badge(64, MU, DK)}<span style="font-size:52px;font-weight:800">{label}</span></div>',
                     "fromR", d=.45, style=f"left:140px;width:800px;top:{500 + k * 160}px")
    s6 = (K.head(t0, "بشْواني كومباني") + rows
          + K.sub(t0 + .15, "نفتحه، ننظّفه، نبدّل المعجون، ونركّبله هارد SSD سريع.", top=1170))
    body += R.scene(t0, t1, s6)

    # --- 7: cool and fast again
    t0, t1 = T[6], T[7]
    fast = K.kf("fast", "from{transform:scaleX(0)}to{transform:scaleX(1)}")
    snow = svg(140, 140, f'<g stroke="{CH}" stroke-width="9" stroke-linecap="round">' + "".join(
        f'<path d="M70 14v112M70 34l-16-14M70 34l16-14M70 106l-16 14M70 106l16 14" transform="rotate({a} 70 70)"/>' for a in (0, 60, 120)) + "</g>")
    s7 = (K.head(t0, "بارد وسريع")
          + K.stage(t0, svg(560, 560, fan(280, 280, 220, .35, t0, blade=TL)), top=470, h=560, kind="zoom", w=560)
          + thermo(K, t0 + .2, 92, 46, t0 + .4, t0 + 1.8, TL)
          + K.at(t0 + .5, snow, "pop", style="left:80px;top:600px")
          + K.at(t0 + .3, f'<div style="width:760px;height:44px;border-radius:22px;background:{rgba(CH, .15)};overflow:hidden">'
                          f'<div style="height:100%;background:{TL};transform-origin:right;{anims(an(fast, t0 + .6, 1.0, "ease-out"))}"></div></div>',
                 "up", style="left:160px;top:1080px")
          + K.sub(t0 + .15, "ويرجع يشتغل بارد وسريع.", top=1180))
    body += R.scene(t0, t1, s7)

    # --- 8: save and send
    t0 = T[7]
    end = R.endcard(t0, "قبل لا تبدّل لابتوبك:", ["نظّف المروحة", "بدّل المعجون الحراري", "ركّب هارد SSD"],
                    "أرسله لصاحب لابتوب يحمى", card_bg="#2C2D34", card_fg=CH, tick_bg=MU, tick_fg=DK, send_bg=MU, send_fg=DK,
                    logo_color=CH, edge="rgba(242,233,216,.12)")
    body += R.scene(t0, None, end + R.txt(t0 + 3.6, "اكتب «صيانة» بالرسائل، ونرد عليك.", 1440, 40, weight=600, kind="fade"))

    def cover():
        return R.still_page(R.touches(["circle", "square", "check", "search", "clock", "case"], opacity=.08, seed=11)
                            + f'<div class="ab" style="right:90px;top:310px"><span style="padding:14px 34px;border-radius:44px;border:3px solid {CH};font-size:36px;font-weight:600">صيانة الحاسوب</span></div>'
                            + f'<div class="ab" style="left:160px;top:470px">{laptop(loader.replace("animation", "x-a"))}</div>'
                            + f'<div class="ab" style="right:90px;left:90px;top:1060px;font-size:96px;font-weight:800;line-height:1.22">لابتوبك يحمى؟</div>'
                            + f'<div class="ab" style="right:90px;left:90px;top:1210px;font-size:46px;font-weight:600;line-height:1.6">ثلاث أسباب، وشلون نصلّحها.</div>'
                            + f'<div class="ab" style="left:90px;top:1470px">{lockup_svg(300, CH)}</div>')
    return K, R.page(body), DUR, VOICE, cover(), T


# ======================================================================= R2: graduation project
def r2():
    K = Kit(TL, CH, RO, CH, DK, "مشروع التخرج", [])
    R = K.R
    S, DUR, VOICE = cut_voice("r2", pad=.4)
    T = S + [DUR]
    body = R.touches(["cap", "book", "doc", "pen", "search", "clock"], opacity=.1, seed=21) + K.chrome()
    glow = K.kf("glow", "0%,100%{opacity:.25;transform:scale(1)}50%{opacity:.6;transform:scale(1.12)}")
    float_ = K.kf("floatq", "0%{transform:translateY(0) rotate(-8deg);opacity:0}20%{opacity:1}100%{transform:translateY(-120px) rotate(8deg);opacity:0}")

    def bulb(lit_at=None):
        rays = ""
        if lit_at is not None:
            rays = (f'<circle cx="200" cy="170" r="170" fill="{MU}" style="transform-box:fill-box;transform-origin:center;opacity:0;'
                    f'animation:{K.loop(glow, 1.6, lit_at)}"/>')
        on = f'fill="{MU}"' if lit_at is not None else f'fill="{rgba(CH, .25)}"'
        return (rays + f'<path d="M200 40 a120 120 0 0 1 70 218 v40 h-140 v-40 a120 120 0 0 1 70 -218z" {on} stroke="{CH}" stroke-width="8"/>'
                f'<rect x="140" y="310" width="120" height="22" rx="10" fill="{CH}"/><rect x="152" y="344" width="96" height="22" rx="10" fill="{CH}"/>')

    # 1
    t0, t1 = T[0], T[1]
    qs = "".join(f'<text x="{x}" y="200" font-size="90" font-weight="800" fill="{CH}" font-family="Alexandria" style="animation:{K.loop(float_, 2.2, k * .55)}">؟</text>'
                 for k, x in enumerate([40, 330, 120, 290]))
    s1 = (R.txt(None, "فكرة مشروعك جاهزة؟<br>منين تبدي؟", 320, 76)
          + K.stage(0, svg(400, 400, bulb() + qs), top=560, h=420, kind="zoom", w=400)
          + K.sub(.15, "عندك فكرة لمشروع التخرج، بس ما تدري منين تبدي؟", top=1060)
          + R.think(.3, max(1.2, t1 - 1.1), top=1330, ring=RO, card=rgba(CH, .08), edge=rgba(CH, .24), track=rgba(CH, .2)))
    body += R.scene(t0, t1, s1, leave="sOutUp")

    # 2: the bulb lights, an arrow, a bound project
    t0, t1 = T[1], T[2]
    book = svg(300, 380, f'<rect x="20" y="20" width="260" height="340" rx="18" fill="{CH}"/><rect x="20" y="20" width="40" height="340" rx="10" fill="{RO}"/>'
                         f'<rect x="90" y="90" width="150" height="20" rx="10" fill="{TL}"/><rect x="90" y="130" width="120" height="16" rx="8" fill="{SG}"/>'
                         f'<text x="165" y="270" font-size="44" font-weight="800" fill="{DK}" text-anchor="middle" font-family="Alexandria">مشروع</text>')
    arrow = svg(200, 80, f'<path d="M190 40 H20 M60 10 L20 40 L60 70" fill="none" stroke="{CH}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" '
                         f'stroke-dasharray="320" stroke-dashoffset="320" style="{anims(an("draw", t0 + .7, .6, "ease-out"))}"/>')
    s2 = (K.head(t0, "من فكرة إلى مشروع")
          + K.at(t0, svg(400, 400, bulb(t0 + .2)), "pop", style="left:600px;top:620px;transform:scale(.8)")
          + K.at(t0 + .6, arrow, "fade", style="left:420px;top:780px")
          + K.at(t0 + 1.2, book, "pop", cue="drop", style="left:110px;top:610px")
          + K.sub(t0 + .15, "تعال نشوف شلون الفكرة تصير مشروع.", top=1150))
    body += R.scene(t0, t1, s2)

    def paper(inner, w=760, h=640):
        return (f'<div style="width:{w}px;height:{h}px;border-radius:30px;background:{CH};color:{DK};padding:50px 56px;'
                f'box-shadow:0 30px 70px rgba(0,0,0,.25);text-align:right">{inner}</div>')

    # 3: title and one problem
    t0, t1 = T[2], T[3]
    inner = (f'<div style="font-size:36px;font-weight:600;color:{SL}">العنوان</div>'
             f'<div style="font-size:52px;font-weight:800;line-height:1.4;margin:10px 0 40px;min-height:146px">'
             + R.typing(t0 + .5, t0 + 2.2, "نظام حضور ذكي لطلاب القسم") + "</div>"
             f'<div style="font-size:36px;font-weight:600;color:{SL}">المشكلة</div>'
             f'<div style="font-size:44px;font-weight:700;line-height:1.5;margin-top:10px;{anims(an("fade", t0 + 2.4, .5))}">تسجيل الحضور بالورق ياخذ وقت المحاضرة.</div>'
             f'<div style="margin-top:34px;display:inline-block;padding:8px 26px;border-radius:30px;background:{SG};font-size:34px;font-weight:600">مثال من الخيال</div>')
    s3 = (K.head(t0, "١. عنوان ومشكلة وحدة")
          + K.stage(t0, paper(inner, 820, 640), top=480, h=640, kind="up", w=820)
          + K.sub(t0 + .15, "أول خطوة: عنوان واضح، ومشكلة وحدة تحلّها.", top=1180))
    body += R.scene(t0, t1, s3)

    # 4: chapters stack, each with its weeks
    t0, t1 = T[3], T[4]
    chaps = [("الفصل ١: المقدمة", "أسبوعين"), ("الفصل ٢: الدراسات السابقة", "٣ أسابيع"), ("الفصل ٣: التصميم والتنفيذ", "٦ أسابيع"), ("الفصل ٤: النتائج", "أسبوعين")]
    rows = ""
    for k, (c, wks) in enumerate(chaps):
        tk = t0 + .5 + k * .55
        R.cue(tk, "drop")
        rows += K.at(tk, f'<div style="display:flex;justify-content:space-between;align-items:center;padding:24px 32px;border-radius:28px;'
                         f'background:{CH};color:{DK};box-shadow:0 14px 30px rgba(0,0,0,.18)"><span style="font-size:40px;font-weight:800;white-space:nowrap">{c}</span>'
                         f'<span style="font-size:34px;font-weight:700;white-space:nowrap;padding:6px 22px;border-radius:24px;background:{SG}">{wks}</span></div>',
                     "down", d=.5, style=f"left:110px;width:860px;top:{490 + k * 150}px")
    s4 = (K.head(t0, "٢. الخطة") + rows + K.sub(t0 + .15, "بعدين الخطة: فصول مرتّبة، وكل فصل بوكته.", top=1140))
    body += R.scene(t0, t1, s4)

    # 5: real references, each ticked
    t0, t1 = T[4], T[5]
    refs = ""
    for k in range(3):
        tk = t0 + .4 + k * .5
        R.cue(tk + .5, "select")
        refs += K.at(tk, f'<div style="display:flex;align-items:center;gap:30px;padding:30px 40px;border-radius:28px;background:{CH}">'
                         f'<div style="flex-grow:1"><div style="height:24px;width:{70 - k * 8}%;border-radius:12px;background:{TL};margin-bottom:16px"></div>'
                         f'<div style="height:18px;width:{90 - k * 10}%;border-radius:9px;background:{rgba(DK, .25)};margin-bottom:12px"></div>'
                         f'<div style="height:18px;width:{55 + k * 9}%;border-radius:9px;background:{rgba(DK, .25)}"></div></div>'
                         f'<div style="{anims(an("pop", tk + .5, .5, BOUNCE))}">{tick_badge(72, TL, CH)}</div></div>',
                     "fromR", d=.5, style=f"left:110px;width:860px;top:{500 + k * 200}px")
    s5 = (K.head(t0, "٣. مصادر حقيقية") + refs + K.sub(t0 + .15, "المصادر لازم تكون حقيقية، ومكتوبة صح.", top=1160))
    body += R.scene(t0, t1, s5)

    # 6: the presentation: a few clear slides
    t0, t1 = T[5], T[6]
    fan_ = ""
    for k in range(4):
        rot = -12 + k * 8
        fan_ += K.at(t0 + .4 + k * .3, f'<div style="width:520px;height:330px;border-radius:24px;background:{CH};box-shadow:0 20px 40px rgba(0,0,0,.22);'
                                       f'padding:36px;transform:rotate({rot}deg)"><div style="height:30px;width:60%;border-radius:15px;background:{RO};margin-bottom:28px"></div>'
                                       f'<div style="display:flex;gap:20px;align-items:flex-end;height:180px">'
                                       + "".join(f'<div style="flex:1;height:{h}%;border-radius:10px;background:{c}"></div>' for h, c in [(40 + k * 10, TL), (70, SG), (55 + k * 8, TL)])
                                       + "</div></div>", "up", d=.5, cue="swipe", style=f"left:{170 + k * 40}px;top:{520 + k * 40}px")
    s6 = (K.head(t0, "٤. عرض واضح") + fan_ + K.sub(t0 + .15, "وآخر شي العرض: سلايدات قليلة، وحچي إنت فاهمه.", top=1180))
    body += R.scene(t0, t1, s6)

    # 7: what SHWANI helps with; the project stays the student's
    t0, t1 = T[6], T[7]
    w0 = TAKES["r2"]["sent"][6][0]
    M = TAKES["r2"]["marks"]
    helps = list(zip(["التخطيط", "التنسيق", "المصادر", "العرض"], M[:4]))
    chips = ""
    for k, (lab, wt) in enumerate(helps):
        tk = t0 + .15 + (wt - w0)
        R.cue(tk, "select")
        x, y = (560 if k % 2 == 0 else 120), 500 + (k // 2) * 170
        chips += K.at(tk, f'<div style="display:flex;align-items:center;gap:20px;padding:24px 34px;border-radius:30px;background:{CH};color:{DK}">'
                          f'{tick_badge(56, TL, CH)}<span style="font-size:48px;font-weight:800">{lab}</span></div>', "pop", d=.5,
                      style=f"left:{x}px;width:400px;top:{y}px")
    own = K.at(t0 + .15 + (M[4] - w0), f'<div style="padding:26px 40px;border-radius:34px;border:4px solid {RO};font-size:50px;font-weight:800">والمشروع يبقى مشروعك</div>',
               "up", style="left:140px;width:800px;top:880px;text-align:center")
    s7 = (K.head(t0, "بشْواني كومباني نساعدك") + chips + own
          + K.sub(t0 + .15, "نساعدك بالتخطيط والتنسيق والمصادر والعرض، والمشروع يبقى مشروعك.", top=1120))
    body += R.scene(t0, t1, s7)

    # 8
    t0 = T[7]
    end = R.endcard(t0, "مشروعك بأربع خطوات:", ["عنوان ومشكلة وحدة", "خطة فصول بأوقاتها", "مصادر حقيقية", "عرض قصير وواضح"],
                    "أرسله لطالب بالمرحلة الرابعة", card_bg=CH, card_fg=DK, tick_bg=TL, tick_fg=CH, send_bg=CH, send_fg=DK,
                    logo_color=CH)
    body += R.scene(t0, None, end + R.txt(t0 + 3.6, "اكتب «مشروع» بالرسائل، ونرد عليك.", 1440, 40, weight=600, kind="fade"))

    def cover():
        return R.still_page(R.touches(["cap", "book", "doc", "pen", "search", "clock"], opacity=.1, seed=21)
                            + f'<div class="ab" style="right:90px;top:310px"><span style="padding:14px 34px;border-radius:44px;border:3px solid {CH};font-size:36px;font-weight:600">مشروع التخرج</span></div>'
                            + f'<div class="ab" style="left:340px;top:470px">{svg(400, 400, bulb(0).replace("animation", "x-a"))}</div>'
                            + f'<div class="ab" style="right:90px;left:90px;top:960px;font-size:96px;font-weight:800;line-height:1.22">من فكرة<br>إلى مشروع</div>'
                            + f'<div class="ab" style="right:90px;left:90px;top:1220px;font-size:46px;font-weight:600;line-height:1.6">أربع خطوات، بالترتيب.</div>'
                            + f'<div class="ab" style="left:90px;top:1470px">{lockup_svg(300, CH)}</div>')
    return K, R.page(body), DUR, VOICE, cover(), T


# ======================================================================= R3: websites (and apps)
def _dk_logo(width, color=CH, word=None):
    from rounded import lockup
    svg_ = lockup(color, DK if color == DK else TE, word or color)
    return svg_.replace('width="', f'style="width:{width}px;height:auto;display:block" data-w="', 1)


def r3():
    global lockup_svg
    RL.lockup_svg = lockup_svg = _dk_logo     # on terracotta the H bar is charcoal, or it vanishes
    K = Kit(TE, DK, DK, CH, DK, "مواقع وتطبيقات", [])
    R = K.R
    S, DUR, VOICE = cut_voice("r3", pad=.4)
    T = S + [DUR]
    body = R.touches(["search", "square", "pen", "star", "mail", "circle"], opacity=.1, seed=31) + K.chrome()

    def phone(inner, w=330, h=660):
        return (f'<div style="width:{w}px;height:{h}px;border-radius:52px;background:{DK};padding:14px;box-shadow:0 30px 70px rgba(0,0,0,.3)">'
                f'<div style="width:100%;height:100%;border-radius:40px;background:{CH};overflow:hidden;position:relative">{inner}</div></div>')

    def browser(inner, w=860, h=640):
        dots = "".join(f'<span style="width:22px;height:22px;border-radius:50%;background:{c}"></span>' for c in (TE, MU, SG))
        return (f'<div style="width:{w}px;height:{h}px;border-radius:30px;background:{CH};box-shadow:0 30px 70px rgba(0,0,0,.25);overflow:hidden">'
                f'<div style="height:70px;background:{DK};display:flex;align-items:center;gap:14px;padding:0 30px;direction:ltr">{dots}'
                f'<span style="margin-left:24px;flex-grow:1;height:36px;border-radius:18px;background:#3A3B43"></span></div>'
                f'<div style="position:relative;height:{h - 70}px">{inner}</div></div>')

    # 1: a search with nothing found
    t0, t1 = T[0], T[1]
    grid = "".join(f'<div style="width:96px;height:96px;border-radius:12px;background:{c}"></div>' for c in [RO, MU, SG, TL, TE, SL, MU, RO, SG])
    ig = phone(f'<div style="padding:40px 22px 0"><div style="display:flex;gap:16px;align-items:center;margin-bottom:24px">'
               f'<div style="width:70px;height:70px;border-radius:50%;background:{TE}"></div><div style="font-size:34px;font-weight:800;color:{DK}">محلّك</div></div>'
               f'<div style="display:flex;flex-wrap:wrap;gap:8px">{grid}</div></div>')
    search = (f'<div style="width:560px;padding:24px 34px;border-radius:44px;background:{CH};color:{DK};display:flex;align-items:center;gap:20px;'
              f'box-shadow:0 20px 40px rgba(0,0,0,.2)"><svg viewBox="0 0 64 64" width="52" height="52" fill="none" stroke="{DK}" stroke-width="6" '
              f'stroke-linecap="round"><circle cx="27" cy="27" r="16"/><path d="M39 39l15 15"/></svg>'
              f'<span style="font-size:42px;font-weight:700">' + R.typing(.6, 2.0, "محل قريب منّي") + '</span></div>')
    s1 = (R.txt(None, "زبونك يدوّر عليك،<br>بس ما يلگاك؟", 320, 76)
          + K.at(0, ig, "zoom", d=.5, style="left:110px;top:560px")
          + K.at(.3, search, "fromL", d=.5, style="left:440px;top:700px;width:560px")
          + K.at(2.2, f'<div style="font-size:110px;font-weight:800">؟</div>', "pop", style="left:680px;top:860px")
          + K.sub(.15, "محلّك بعده بس عالانستغرام؟ زبونك وين يلگاك من يدوّر بگوگل؟", top=1260)
          + R.think(.3, max(1.2, t1 - 1.1), top=1385, ring=DK, card=rgba(DK, .08), edge=rgba(DK, .24), track=rgba(DK, .2)))
    body += R.scene(t0, t1, s1.replace("top:1260px", "top:1220px", 1), leave="sOutUp")

    # 2..5: one browser builds up across four scenes
    def wire(t, color=DK, draw=True):
        boxes = [(40, 30, 780, 70), (40, 130, 780, 200), (40, 360, 240, 150), (310, 360, 240, 150), (580, 360, 240, 150)]
        out = ""
        for k, (x, y, w, h) in enumerate(boxes):
            per = 2 * (w + h)
            st = (f'stroke-dasharray="{per}" stroke-dashoffset="{per}" style="{anims(an("draw", t + k * .3, .7, "ease-out"))}"' if draw else "")
            out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="{color}" stroke-width="5" {st}/>'
        return svg(860, 570, out)

    t0, t1 = T[1], T[2]
    steps = ["المخطط", "التصميم", "البرمجة", "اللغات"]
    stepper = "".join(f'<div style="display:flex;align-items:center;gap:14px;{anims(an("pop", t0 + .4 + k * .3, .5, BOUNCE))}">'
                      f'<span style="width:56px;height:56px;border-radius:50%;background:{DK};color:{CH};display:flex;align-items:center;justify-content:center;'
                      f'font-size:34px;font-weight:800">{k + 1}</span><span style="font-size:38px;font-weight:700">{s}</span></div>' for k, s in enumerate(steps))
    s2 = (K.head(t0, "خطوة خطوة")
          + K.stage(t0, browser(""), top=470, h=640, kind="zoom", w=860)
          + K.at(t0 + .3, f'<div style="display:flex;flex-wrap:wrap;gap:30px 50px;justify-content:center;color:{DK}">{stepper}</div>', "fade",
                 style="left:160px;width:760px;top:700px")
          + K.sub(t0 + .15, "تعال نبنيله موقع، خطوة خطوة.", top=1160))
    body += R.scene(t0, t1, s2)

    t0, t1 = T[2], T[3]
    s3 = (K.head(t0, "١. المخطط")
          + K.stage(t0, browser(wire(t0 + .4)), top=470, h=640, kind="fade", d=.3, w=860)
          + K.sub(t0 + .15, "نبدي بالمخطط: شنو الصفحات، وشنو أول شي يشوفه الزبون.", top=1160))
    for k in range(5):
        R.cue(t0 + .4 + k * .3, "scribble", d=.6)
    body += R.scene(t0, t1, s3)

    t0, t1 = T[3], T[4]
    fills = [(40, 30, 780, 70, DK), (40, 130, 780, 200, TL), (40, 360, 240, 150, MU), (310, 360, 240, 150, RO), (580, 360, 240, 150, SG)]
    colored = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{c}" style="{anims(an("fade", t0 + .6 + k * .3, .5))}"/>'
                      for k, (x, y, w, h, c) in enumerate(fills))
    hero_txt = (f'<text x="790" y="215" text-anchor="start" font-size="54" font-weight="800" fill="{CH}" font-family="Alexandria" '
                f'style="{anims(an("fade", t0 + 1.4, .5))}">محل ياقوت</text>'
                f'<text x="790" y="280" text-anchor="start" font-size="34" font-weight="600" fill="{CH}" font-family="Alexandria" '
                f'style="{anims(an("fade", t0 + 1.6, .5))}">مجوهرات من الخيال</text>')
    swatches = "".join(K.at(t0 + .5 + k * .3, f'<div style="width:90px;height:90px;border-radius:50%;background:{c};border:6px solid {CH}"></div>', "pop", cue="drop",
                            style=f"left:{120 + k * 110}px;top:1060px") for k, c in enumerate([TL, MU, RO, SG]))
    aa = K.at(t0 + 1.8, f'<div style="font-size:84px;font-weight:800;direction:ltr">Aa أب</div>', "pop", style="left:650px;top:1050px")
    s4 = (K.head(t0, "٢. التصميم")
          + K.stage(t0, browser(wire(0, rgba(DK, .4), draw=False).replace("</svg>", colored + hero_txt + "</svg>")), top=440, h=600, kind="fade", d=.3, w=860)
          + swatches + aa + K.sub(t0 + .15, "بعدين التصميم: ألوانك، وشعارك، وخطّك.", top=1200))
    body += R.scene(t0, t1, s4)

    t0, t1 = T[4], T[5]
    code = [("&lt;header&gt;", MU), ("  &lt;h1&gt;محل ياقوت&lt;/h1&gt;", CH), ("  &lt;nav&gt;…&lt;/nav&gt;", SG), ("&lt;/header&gt;", MU)]
    lines = "".join(f'<div style="font-size:40px;font-weight:600;color:{c};white-space:pre;direction:ltr;text-align:left;font-family:Alexandria">'
                    + R.typing(t0 + .3 + k * .55, t0 + .8 + k * .55, txt) + "</div>" for k, (txt, c) in enumerate(code))
    editor = f'<div style="width:560px;padding:40px 44px;border-radius:30px;background:{DK};box-shadow:0 30px 60px rgba(0,0,0,.25)">{lines}</div>'
    mini = phone(f'<div style="height:90px;background:{DK}"></div><div style="height:220px;background:{TL};padding:30px 24px;color:{CH};'
                 f'font-size:40px;font-weight:800">محل ياقوت</div><div style="display:flex;gap:10px;padding:16px">'
                 + "".join(f'<div style="flex:1;height:130px;border-radius:12px;background:{c}"></div>' for c in (MU, RO, SG)) + "</div>",
                 w=290, h=580)
    bolt = svg(120, 160, f'<path d="M70 6 L20 90 h36 l-14 64 l60 -94 h-38z" fill="{MU}" stroke="{DK}" stroke-width="6" stroke-linejoin="round"/>')
    s5 = (K.head(t0, "٣. البرمجة")
          + K.at(t0, editor, "fromR", style="left:440px;top:500px")
          + K.at(t0 + 2.3, mini, "up", cue="swipe", style="left:100px;top:470px")
          + K.at(t0 + 2.7, bolt, "pop", style="left:330px;top:420px")
          + K.sub(t0 + .15, "وبعدين البرمجة، حتى يشتغل سريع عالموبايل.", top=1180))
    body += R.scene(t0, t1, s5)

    # 6: languages: the same page flips between Arabic and English
    t0, t1 = T[5], T[6]
    flip = K.kf("flipA", "0%,45%{opacity:1}50%,95%{opacity:0}100%{opacity:1}")
    flipB = K.kf("flipB", "0%,45%{opacity:0}50%,95%{opacity:1}100%{opacity:0}")
    page_ar = (f'<div style="position:absolute;inset:0;padding:40px 30px;direction:rtl;text-align:right;animation:{K.loop(flip, 2.4, t0 + .6)}">'
               f'<div style="font-size:44px;font-weight:800;color:{DK}">محل ياقوت</div><div style="font-size:34px;color:{DK};margin-top:10px">مجوهرات وهدايا</div></div>')
    page_en = (f'<div style="position:absolute;inset:0;padding:40px 30px;direction:ltr;text-align:left;opacity:0;animation:{K.loop(flipB, 2.4, t0 + .6)}">'
               f'<div style="font-size:44px;font-weight:800;color:{DK}">Yaqoot Shop</div><div style="font-size:34px;color:{DK};margin-top:10px">Jewellery &amp; gifts</div></div>')
    pg = phone(f'<div style="height:90px;background:{DK}"></div><div style="position:relative;height:300px;background:{CH}">{page_ar}{page_en}</div>'
               f'<div style="height:200px;background:{TL}"></div>')
    toggle = (f'<div style="display:inline-flex;gap:0;border-radius:40px;background:{CH};padding:8px;color:{DK};font-size:40px;font-weight:800;direction:ltr">'
              f'<span style="padding:10px 30px;border-radius:32px;background:{DK};color:{CH}">EN</span><span style="padding:10px 30px">ع</span></div>')
    s6 = (K.head(t0, "٤. بأكثر من لغة")
          + K.at(t0, pg, "zoom", style="left:375px;top:470px")
          + K.at(t0 + .3, toggle, "pop", cue="click", style="left:110px;top:620px")
          + K.sub(t0 + .15, "وبأكثر من لغة، حتى يوصل لكل زبون.", top=1180))
    body += R.scene(t0, t1, s6)

    # 7: for whom; an app? tell us
    t0, t1 = T[6], T[7]
    w0 = TAKES["r3"]["sent"][6][0]
    M = TAKES["r3"]["marks"]
    who = list(zip(["للأفراد", "للمحلات", "للشركات"], M[:3]))
    cards = ""
    for k, (lab, wt) in enumerate(who):
        tk = t0 + .15 + (wt - w0)
        R.cue(tk, "select")
        cards += K.at(tk, f'<div style="padding:34px 0;border-radius:30px;background:{CH};color:{DK};font-size:50px;font-weight:800;text-align:center">{lab}</div>',
                      "up", d=.45, style=f"left:{740 - k * 315}px;width:280px;top:520px")
    app = K.at(t0 + .15 + (M[3] - w0), f'<div style="display:flex;align-items:center;gap:30px;padding:30px 44px;border-radius:36px;border:4px solid {DK}">'
                                         f'<div style="width:110px;height:110px;border-radius:28px;background:{DK};display:flex;align-items:center;justify-content:center">'
                                         f'{lockup_svg(90, CH)}</div><span style="font-size:52px;font-weight:800">تحتاج تطبيق؟ احچيلنا</span></div>',
               "pop", d=.5, style="left:140px;width:800px;top:760px")
    s7 = (K.head(t0, "بشْواني كومباني") + cards + app
          + K.sub(t0 + .15, "نبني مواقع للأفراد والمحلات والشركات، وإذا تحتاج تطبيق، احچيلنا.", top=1060))
    body += R.scene(t0, t1, s7)

    # 8
    t0 = T[7]
    end = R.endcard(t0, "موقعك يحتاج:", ["مخطط واضح", "تصميم بهويتك", "سرعة على الموبايل"],
                    "أرسله لصاحب محل يحتاج موقع", card_bg=CH, card_fg=DK, tick_bg=DK, tick_fg=CH, send_bg=DK, send_fg=CH,
                    logo_color=DK)
    body += R.scene(t0, None, end + R.txt(t0 + 3.6, "اكتب «موقع» بالرسائل، ونرد عليك.", 1440, 40, weight=600, kind="fade"))

    def cover():
        return R.still_page(R.touches(["search", "square", "pen", "star", "mail", "circle"], opacity=.1, seed=31)
                            + f'<div class="ab" style="right:90px;top:310px"><span style="padding:14px 34px;border-radius:44px;border:3px solid {DK};font-size:36px;font-weight:600">مواقع وتطبيقات</span></div>'
                            + f'<div class="ab" style="left:110px;top:440px;transform:scale(.8);transform-origin:top left">{browser(wire(0, DK, draw=False))}</div>'
                            + f'<div class="ab" style="right:90px;left:90px;top:1000px;font-size:96px;font-weight:800;line-height:1.22">موقع لمحلّك</div>'
                            + f'<div class="ab" style="right:90px;left:90px;top:1150px;font-size:46px;font-weight:600;line-height:1.6">من المخطط إلى الموبايل، خطوة خطوة.</div>'
                            + f'<div class="ab" style="left:90px;top:1470px">{lockup_svg(300, DK)}</div>')
    return K, R.page(body), DUR, VOICE, cover(), T


if __name__ == "__main__":
    key = sys.argv[1]
    K, html, DUR, VOICE, cover, T = {"r1": r1, "r2": r2, "r3": r3}[key]()
    out = os.path.join(HERE, key)
    stills = [0.05, 1.5] + [t + 1.6 for t in T[1:-1]] + [T[-2] + 3.0, DUR - .1]
    if "--stills" in sys.argv:
        os.environ["STILLS_ONLY"] = "1"
    K.R.render(out, html, DUR, cover_html=cover, stills=stills, voice=VOICE)
    print(key, f"{DUR:.1f}s", "scenes at", [round(t, 1) for t in T])

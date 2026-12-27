"""Draws the name as five objects. Every letter is a file of its own, so each can link to its project."""
import pathlib
OUT = pathlib.Path(__file__).parent
H, BASE = 560, 520
THEMES = {
    "dark":  dict(ink="#f0f6fc", blue="#1892bd", blue2="#0b6485", ring="#8fd3ea", green="#7cc47f", red="#ea5b45", paper="#f5c838", fold="#cf9f12", print="#2a2718", box="#f0f6fc", box2="#0d1117", pylon="#f08a5d", pylon2="#c9623a", deck="#f0f6fc", cable="#9aa7b4", still=.45, stage="#dc4f8b"),
    "light": dict(ink="#1f2328", blue="#0a7ea4", blue2="#075b77", ring="#0b3a47", green="#2f9159", red="#c8341f", paper="#f5c838", fold="#d5a51a", print="#2a2718", box="#1f2328", box2="#ffffff", pylon="#e2673f", pylon2="#b84a26", deck="#1f2328", cable="#6e7781", still=.4, stage="#a3245f"),
}

def svg(width, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {H}" width="{width}" height="{H}" role="img"><title>{title}</title>'
            f'<style>@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>')

def rect(x, y, w, h, fill, rx=0, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'

def pole(c):
    period = 132
    bands = "".join(
        f'<path d="M18 {y}L122 {y-70}V{y-70+34}L18 {y+34}Z" fill="{fill}"/>'
        for k in range(-1, 6) for y, fill in ((90 + k * period, c["red"]), (90 + 66 + k * period, c["blue"])))
    return svg(195, f'''<style>.s{{animation:up 2.6s linear infinite}}@keyframes up{{to{{transform:translateY(-{period}px)}}}}</style>
<clipPath id="g"><rect x="18" y="96" width="104" height="364"/></clipPath>
<circle cx="70" cy="24" r="12" fill="{c['ring']}"/><path d="M18 74a52 44 0 0 1 104 0Z" fill="{c['blue']}"/>{rect(8,72,124,26,c['ring'],6)}
<g clip-path="url(#g)">{rect(18,96,104,364,"#fff")}<g class="s">{bands}</g>{rect(18,96,16,364,"#000",0,'opacity=".13"')}{rect(100,96,22,364,"#000",0,'opacity=".17"')}{rect(42,96,10,364,"#fff",0,'opacity=".5"')}</g>
{rect(8,458,124,26,c['ring'],6)}{rect(0,482,140,38,c['blue'],8)}''', "I, a barber pole")

def candles(c):
    ease = 'calcMode="spline" keyTimes="0;.5;1" keySplines=".4 0 .2 1;.4 0 .2 1"'
    def small(x, up, top, low, dur, delay):
        """A candle that breathes between two heights. The lower wick always ends on the base line."""
        col = c["green"] if up else c["red"]
        anim = lambda name, f: f'<animate attributeName="{name}" values="{f(top)};{f(low)};{f(top)}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite" {ease}/>'
        return (f'<g fill="{col}"><rect x="{x+22}" width="8" y="{top-26}" height="{BASE-top+26}">{anim("y", lambda t: t-26)}{anim("height", lambda t: BASE-t+26)}</rect>'
                f'<rect x="{x}" width="52" rx="5" y="{top}" height="{BASE-22-top}">{anim("y", lambda t: t)}{anim("height", lambda t: BASE-22-t)}</rect></g>')
    spline = 'dur="6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.35;.7;1" keySplines=".4 0 .2 1;.4 0 .2 1;.4 0 .2 1"'
    body = lambda x, w, extra, rx: (f'<rect x="{x}" width="{w}" y="86" height="434" {extra} rx="{rx}"><animate attributeName="y" values="86;66;104;86" {spline}/>'
                                    f'<animate attributeName="height" values="434;454;416;434" {spline}/></rect>')
    stem = f'<rect x="54" y="10" width="12" height="130" fill="{c["green"]}"/>' + body(0, 120, f'fill="{c["green"]}"', 8) + body(92, 28, 'fill="#000" opacity=".12"', 8) + body(16, 10, 'fill="#fff" opacity=".28"', 5)
    return svg(430, stem + small(136, False, 408, 430, 3.1, 0) + small(198, True, 392, 418, 3.7, -1) + small(260, False, 420, 398, 2.9, -2) + small(322, True, 400, 424, 3.4, -.6), "L, a candlestick chart")

def receipt(c):
    p = c["print"]; rows = ""
    pattern = [(58, 26), (74, 22), (44, 26), (66, 30), (52, 22), None, (40, 44)]
    step, period = 26, 26 * 7
    for k in range(-1, 3):
        for i, r in enumerate(pattern):
            y = 100 + k * period + i * step
            if r is None: rows += f'<path d="M34 {y+5}H142" stroke="{p}" stroke-width="3" stroke-dasharray="7 6"/>'; continue
            h = 12 if i == 6 else 8
            rows += rect(34, y, r[0], h, p, 2) + rect(142 - r[1], y, r[1], h, p, 2)
    zig = "".join(f"L{352 if i % 2 else 368} {400 + 15 * i}" for i in range(1, 9))
    bars = "".join(rect(x, 424, w, 72, p) for x, w in ((182,6),(192,12),(210,4),(218,8),(232,16),(254,4),(262,8),(276,4),(286,14),(306,6),(316,10),(332,4)))
    return svg(420, f'''<style>.f{{animation:feed 3.4s cubic-bezier(.5,0,.3,1) infinite}}@keyframes feed{{0%{{transform:none}}35%,50%{{transform:translateY({step*3}px)}}90%,100%{{transform:translateY({period}px)}}}}
.led{{animation:led 3.4s steps(1) infinite}}@keyframes led{{0%,50%{{opacity:1}}40%,92%{{opacity:.25}}}}</style>
<clipPath id="v"><rect x="18" y="84" width="140" height="316"/></clipPath>
<path d="M18 80H158V400H352{zig}H18Z" fill="{c['paper']}"/>
<g clip-path="url(#v)"><g class="f">{rows}</g></g><path d="M18 520L158 400H18Z" fill="{c['paper']}"/><path d="M18 520L158 400V520Z" fill="{c['fold']}" opacity=".55"/>{bars}
{rect(0,20,176,76,c['box'],14)}{rect(14,74,148,8,c['box2'],4)}<circle class="led" cx="150" cy="46" r="8" fill="{c['green']}"/>''', "L, a receipt")

def cursor(c):
    arm = lambda flip: f'<path d="M4 20H44Q70 20 78 42Q86 20 112 20H152V66H118Q108 66 108 80V270H48V80Q48 66 38 66H4Z" {"transform=" + chr(34) + "matrix(1 0 0 -1 0 540)" + chr(34) if flip else ""}/>'
    return svg(200, f'''<style>.b{{animation:b 1.4s steps(1) infinite}}@keyframes b{{0%{{opacity:1}}74%{{opacity:{c['still']}}}}}</style>
<g class="b" fill="{c['stage']}">{arm(False)}{arm(True)}</g>''', "I, a text cursor")

def bridge(c):
    ax, top, deck = 218, 20, 366
    edge = lambda y: 34 + (y - top) / 500 * 142
    cables = "".join(f'<path d="M{ax+s*edge(y):.0f} {y}L{ax+s*(212-i*27)} {deck}"/>' for i, y in enumerate((44, 88, 134, 182, 232)) for s in (-1, 1))
    car = lambda x, col, cls: f'<g class="{cls}"><rect x="{x}" y="{deck-20}" width="42" height="14" rx="4" fill="{col}"/><rect x="{x+9}" y="{deck-31}" width="22" height="14" rx="5" fill="{col}"/><circle cx="{x+10}" cy="{deck-5}" r="5" fill="{c["deck"]}"/><circle cx="{x+32}" cy="{deck-5}" r="5" fill="{c["deck"]}"/></g>'
    return svg(447, f'''<style>.r{{animation:r 7s linear infinite}}@keyframes r{{from{{transform:translateX(0)}}to{{transform:translateX(560px)}}}}.l{{animation:l 9s linear infinite -4s}}@keyframes l{{from{{transform:translateX(0)}}to{{transform:translateX(-560px)}}}}</style>
<g stroke="{c['cable']}" stroke-width="4" fill="none">{cables}</g>
<path d="M{ax-36} {top}H{ax+36}L{ax+36+142} 520H{ax+36+58}L{ax} {top+150}L{ax-36-58} 520H{ax-36-142}Z" fill="{c['pylon']}"/>
<path d="M{ax} {top}H{ax+36}L{ax+36+142} 520H{ax+36+58}L{ax} {top+150}Z" fill="{c['pylon2']}" opacity=".45"/>
{car(-60, c['blue'], 'r')}{car(490, c['red'], 'l')}
{rect(0,deck,440,30,c['deck'],0)}<path d="M14 {deck+15}H440" stroke="{c['box2']}" stroke-width="4" stroke-dasharray="22 16"/>''', "A, the pylon of a bridge")

for theme, c in THEMES.items():
    for i, draw in enumerate((pole, candles, receipt, cursor, bridge), 1):
        (OUT / f"{i}-{theme}.svg").write_text(draw(c))

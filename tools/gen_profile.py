"""Generates the animated SVGs for the GitHub profile README of srongkosal-dev.
Usage: python gen_profile.py <output-assets-folder>
"""
import os, random, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO = "Consolas,'SF Mono',Menlo,'DejaVu Sans Mono','Courier New',monospace"
KHMER = "'Khmer UI','Leelawadee UI','Khmer Sangam MN','Noto Sans Khmer',sans-serif"
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
BLUE, BLUE2, INK, MUTED, RED, GOLD = "#3B98FF", "#8cc4ff", "#e8eef8", "#8fa0bb", "#E5323B", "#f2c14e"


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


def stars(n, w, ymax, seed):
    r = random.Random(seed)
    out = []
    for i in range(n):
        x, y = r.uniform(4, w - 4), r.uniform(4, ymax)
        s = r.choice([0.7, 0.9, 1.1, 1.5])
        tw = f' class="tw t{i % 3}"' if r.random() < 0.45 else ""
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s}" fill="#fff" opacity="{r.uniform(.3, .85):.2f}"{tw}/>')
    return "".join(out)


def tower(x, base, w, h):
    return (f"M{x - w / 2:.1f},{base} L{x - w / 2:.1f},{base - h * .42:.1f} "
            f"Q{x - w / 2:.1f},{base - h * .82:.1f} {x},{base - h} "
            f"Q{x + w / 2:.1f},{base - h * .82:.1f} {x + w / 2:.1f},{base - h * .42:.1f} L{x + w / 2:.1f},{base} Z")


def angkor(cx, base, fill):
    parts = [tower(cx, base - 30, 36, 92), tower(cx - 52, base - 24, 27, 66), tower(cx + 52, base - 24, 27, 66),
             tower(cx - 100, base - 16, 22, 48), tower(cx + 100, base - 16, 22, 48)]
    tiers = (f'<rect x="{cx - 150}" y="{base - 16}" width="300" height="16" fill="{fill}"/>'
             f'<rect x="{cx - 118}" y="{base - 26}" width="236" height="12" fill="{fill}"/>'
             f'<rect x="{cx - 70}" y="{base - 34}" width="140" height="10" fill="{fill}"/>')
    return tiers + "".join(f'<path d="{p}" fill="{fill}"/>' for p in parts)


def city(x0, x1, base, seed, maxh, fill):
    r = random.Random(seed)
    out, x = [], x0
    while x < x1:
        w = r.randint(28, 58)
        h = r.randint(36, maxh)
        out.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{fill}"/>')
        for wy in range(base - h + 8, base - 8, 12):
            for wx in range(x + 6, x + w - 6, 10):
                if r.random() < 0.28:
                    fl = ' class="fl"' if r.random() < 0.15 else ""
                    out.append(f'<rect x="{wx}" y="{wy}" width="4" height="5" fill="{GOLD}" opacity="{r.uniform(.35, .85):.2f}"{fl}/>')
        x += w + r.randint(2, 8)
    return "".join(out)


TUKTUK = f"""
  <polygon points="122,-30 190,-46 190,-6 122,-22" fill="url(#beam)"/>
  <rect x="0" y="-42" width="72" height="30" rx="5" fill="#1f4a86"/>
  <rect x="6" y="-38" width="22" height="12" rx="2" fill="#0b1a33"/>
  <rect x="34" y="-38" width="30" height="12" rx="2" fill="#0b1a33"/>
  <rect x="3" y="-58" width="3" height="18" fill="#c9d6ea"/><rect x="66" y="-58" width="3" height="18" fill="#c9d6ea"/>
  <path d="M-6,-58 Q-6,-66 2,-66 H72 Q80,-66 80,-58 Z" fill="{RED}"/>
  <path d="M-6,-58 H80" stroke="#fff" stroke-width="2" stroke-dasharray="4 4" opacity=".8"/>
  <rect x="70" y="-24" width="20" height="4" fill="#c9d6ea"/>
  <rect x="88" y="-32" width="28" height="11" rx="5" fill="#d6e2f3"/>
  <rect x="97" y="-48" width="9" height="17" rx="3" fill="#2c4a7a"/>
  <circle cx="101.5" cy="-53" r="6.5" fill="{GOLD}"/>
  <path d="M104,-44 L114,-38" stroke="#c9d6ea" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="119" cy="-27" r="3.5" fill="#fff3c4"/>
  <g class="wheel"><circle cx="16" cy="-9" r="9" fill="#0b1220" stroke="{BLUE2}" stroke-width="3"/><path d="M10,-9 H22 M16,-15 V-3" stroke="{BLUE2}" stroke-width="1.5"/></g>
  <g class="wheel"><circle cx="56" cy="-9" r="9" fill="#0b1220" stroke="{BLUE2}" stroke-width="3"/><path d="M50,-9 H62 M56,-15 V-3" stroke="{BLUE2}" stroke-width="1.5"/></g>
  <g class="wheel"><circle cx="110" cy="-9" r="9" fill="#0b1220" stroke="{BLUE2}" stroke-width="3"/><path d="M104,-9 H116 M110,-15 V-3" stroke="{BLUE2}" stroke-width="1.5"/></g>
"""

BASE_CSS = f"""
.tw{{animation:tw 3.2s ease-in-out infinite}}.t1{{animation-delay:1.1s}}.t2{{animation-delay:2.2s}}
@keyframes tw{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}
.fl{{animation:fl 4s steps(2) infinite}}@keyframes fl{{0%,100%{{opacity:.85}}50%{{opacity:.15}}}}
.wheel{{animation:spin .5s linear infinite;transform-box:fill-box;transform-origin:center}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
{RM}"""


def chip(label, x, y, i):
    w = 18 + len(label) * 9.4
    return (f'<g class="bob b{i % 3}"><rect x="{x - w / 2:.1f}" y="{y - 17}" width="{w:.1f}" height="34" rx="10" '
            f'fill="#0f1d3a" stroke="{BLUE}" stroke-opacity=".55"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="#d5e7ff">{label}</text></g>')


# ---------------- header ----------------
chips = [("PHP", 92, 62), ("Laravel", 168, 132), ("MySQL", 80, 196),
         ("React", 980, 62), ("Node.js", 1040, 142), ("JS", 948, 204)]
header = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" role="img" aria-labelledby="t d">
<title id="t">Srong Kosal</title><desc id="d">Software Developer in Phnom Penh, Cambodia. Night skyline with Angkor Wat and a tuk-tuk.</desc>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060b17"/><stop offset=".6" stop-color="#0e1f3f"/><stop offset="1" stop-color="#1b3a6b"/></linearGradient>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GOLD}" stop-opacity=".35"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  <radialGradient id="moon" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d8" stop-opacity=".45"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>
  <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff3c4" stop-opacity=".55"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></linearGradient>
  <linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}" stop-opacity="0"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></linearGradient>
  <clipPath id="r"><rect width="1200" height="380" rx="18"/></clipPath>
</defs>
<style>{BASE_CSS}
.bob{{animation:bob 6s ease-in-out infinite}}.b1{{animation-delay:-2s}}.b2{{animation-delay:-4s}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-9px)}}}}
.drive{{animation:drive 16s linear infinite}}@keyframes drive{{from{{transform:translateX(-220px)}}to{{transform:translateX(1260px)}}}}
.rise{{animation:rise 1.2s ease-out both}}@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.rise2{{animation-delay:.35s}}
</style>
<g clip-path="url(#r)">
  <rect width="1200" height="380" fill="url(#sky)"/>
  {stars(110, 1200, 250, 11)}
  <circle cx="1112" cy="70" r="70" fill="url(#moon)"/><circle cx="1112" cy="70" r="25" fill="#f6ecc9"/>
  <circle cx="1104" cy="64" r="4" fill="#e3d6ae"/><circle cx="1120" cy="80" r="3" fill="#e3d6ae"/>
  {"".join(chip(*c, i) for i, c in enumerate(chips))}
  <g>
    <text x="600" y="150" text-anchor="middle" font-family="{SANS}" font-size="82" font-weight="800" letter-spacing="7" fill="{INK}">SRONG KOSAL</text>
  </g>
  <rect x="380" y="170" width="440" height="2" fill="url(#line)"/>
  <g>
    <text x="600" y="204" text-anchor="middle" font-family="{MONO}" font-size="19" letter-spacing="4" fill="{BLUE2}">SOFTWARE DEVELOPER · PHNOM PENH, CAMBODIA</text>
  </g>
  <ellipse cx="600" cy="320" rx="260" ry="70" fill="url(#glow)"/>
  {city(0, 420, 334, 3, 105, "#0a1630")}
  {city(790, 1200, 334, 5, 105, "#0a1630")}
  <path d="M1148,334 V196 L1160,182 L1172,196 V334 Z" fill="#0a1630"/><rect x="1156" y="166" width="8" height="18" fill="#0a1630"/>
  <circle cx="1160" cy="164" r="3" fill="{RED}" class="fl"/>
  {angkor(600, 334, "#08122a")}
  <rect y="334" width="1200" height="46" fill="#050a15"/>
  <path d="M0,357 H1200" stroke="#fff" stroke-opacity=".22" stroke-width="2" stroke-dasharray="26 22"/>
  <g class="drive"><g transform="translate(0,370)">{TUKTUK}</g></g>
</g>
<rect x=".5" y=".5" width="1199" height="379" rx="18" fill="none" stroke="#22345a"/>
</svg>"""
write("header.svg", header)

# ---------------- typing line ----------------
phrases = ["Building POS systems with Bakong KHQR",
           "Laravel · React · Node.js · SQL",
           "Turning real shop problems into software",
           "Open to work in Phnom Penh, Cambodia"]
W, H, FS, CW = 760, 56, 22, 13.0
cyc = 4 * len(phrases)
groups = []
for i, p in enumerate(phrases):
    tw = round(len(p) * CW)
    x0 = round((W - tw) / 2)
    b = f"{i * 4}s"
    groups.append(f"""
<clipPath id="c{i}"><rect x="{x0}" y="0" width="{tw if i == 0 else 0}" height="{H}">
  <animate attributeName="width" values="0;{tw};{tw};0;0" keyTimes="0;0.11;0.19;0.245;1" dur="{cyc}s" begin="{b}" repeatCount="indefinite"/></rect></clipPath>
<text x="{x0}" y="36" textLength="{tw}" lengthAdjust="spacingAndGlyphs" font-family="{MONO}" font-size="{FS}" fill="{BLUE2}" clip-path="url(#c{i})">{p}</text>
<rect class="cur" x="{x0}" y="16" width="3" height="27" fill="{BLUE}" opacity="0">
  <animate attributeName="x" values="{x0};{x0 + tw + 2};{x0 + tw + 2};{x0};{x0}" keyTimes="0;0.11;0.19;0.245;1" dur="{cyc}s" begin="{b}" repeatCount="indefinite"/>
  <animate attributeName="opacity" values="1;0" keyTimes="0;0.25" calcMode="discrete" dur="{cyc}s" begin="{b}" repeatCount="indefinite"/></rect>""")
typing = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{' | '.join(phrases)}">
<style>.cur{{animation:bl 1s steps(1) infinite}}@keyframes bl{{50%{{fill-opacity:0}}}}{RM}</style>
{"".join(groups)}
</svg>"""
write("typing.svg", typing)

# ---------------- terminal ----------------
lines = [("$ ", "whoami", "p"),
         ("", "srong kosal · software developer · phnom penh, cambodia", "o"),
         ("$ ", "ls ~/projects", "p"),
         ("", "minimart-pos/   khmer-spot-shop/   pharmasys/   pagepilot/", "o"),
         ("$ ", "cat stack.txt", "p"),
         ("", "laravel  react  node.js  express  mysql  sql-server", "o"),
         ("$ ", "./hire --role=developer --city=phnom-penh", "p"),
         ("", "✓ available now · srongkosal@gmail.com", "g")]
tl = []
for i, (pr, tx, k) in enumerate(lines):
    y = 82 + i * 27
    col = {"p": INK, "o": "#9fb0c8", "g": "#5eead4"}[k]
    pre = f'<tspan fill="{BLUE}">{pr}</tspan>' if pr else ""
    tl.append(f'<text x="30" y="{y}" font-family="{MONO}" font-size="17" fill="{col}" xml:space="preserve">{pre}{tx}'
              f'<animate attributeName="opacity" values="0;0;1" keyTimes="0;{(0.3 + i * 0.45) / 4.4:.3f};1" dur="4.4s" fill="freeze"/></text>')
th = 82 + len(lines) * 27 + 8
terminal = f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{th + 22}" viewBox="0 0 900 {th + 22}" role="img" aria-label="Terminal: whoami, Srong Kosal, software developer in Phnom Penh; projects MiniMart POS, KHMER SPOT SHOP, PharmaSys, PagePilot; stack Laravel, React, Node.js, Express, MySQL, SQL Server; available now.">
<style>.cur{{animation:bl 1s steps(1) infinite}}@keyframes bl{{50%{{opacity:0}}}}{RM}</style>
<rect x=".5" y=".5" width="899" height="{th + 21}" rx="14" fill="#0a1222" stroke="#22345a"/>
<path d="M14.5,.5 H885.5 A14,14 0 0 1 899.5,14.5 V40 H.5 V14.5 A14,14 0 0 1 14.5,.5 Z" fill="#111d36"/>
<circle cx="24" cy="20" r="6" fill="#ff5f57"/><circle cx="44" cy="20" r="6" fill="#febc2e"/><circle cx="64" cy="20" r="6" fill="#28c840"/>
<text x="450" y="25" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">srong-kosal — bash — ~/projects</text>
{"".join(tl)}
<rect class="cur" x="30" y="{82 + len(lines) * 27 - 16}" width="10" height="19" fill="{BLUE}"/>
</svg>"""
write("terminal.svg", terminal)


# ---------------- project cards ----------------
def card(name, tag, title, sub1, sub2, art, css="", tsize=31):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="520" height="230" viewBox="0 0 520 230" role="img" aria-label="{title}: {sub1} {sub2}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#112347"/><stop offset="1" stop-color="#0a1428"/></linearGradient>
<clipPath id="r"><rect width="520" height="230" rx="16"/></clipPath></defs>
<style>{css}{RM}</style>
<g clip-path="url(#r)">
<rect width="520" height="230" fill="url(#bg)"/>
<circle cx="440" cy="110" r="120" fill="{BLUE}" opacity=".07"/>
<text x="28" y="44" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{BLUE2}">{tag}</text>
<rect x="28" y="54" width="34" height="2" fill="{BLUE}"/>
<text x="28" y="100" font-family="{SANS}" font-size="{tsize}" font-weight="700" fill="{INK}">{title}</text>
<text x="28" y="132" font-family="{SANS}" font-size="15" fill="#9fb0c8">{sub1}</text>
<text x="28" y="154" font-family="{SANS}" font-size="15" fill="#9fb0c8">{sub2}</text>
{art}
</g>
<rect x=".5" y=".5" width="519" height="229" rx="16" fill="none" stroke="#22345a"/>
</svg>"""
    write(name, svg)


r = random.Random(42)
qr = []
for yy in range(15):
    for xx in range(15):
        fz = (yy < 5 and xx < 5) or (yy < 5 and xx > 9) or (yy > 9 and xx < 5)
        if fz:
            on = (yy in (0, 4, 10, 14) or xx in (0, 4, 10, 14) or (yy % 10 in (2,) and xx % 10 in (2,)))
        else:
            on = r.random() < 0.5
        if on:
            qr.append(f'<rect x="{411 + xx * 5}" y="{92 + yy * 5}" width="5" height="5" fill="#0b1220"/>')
minimart_art = f"""
<g transform="translate(0,0)">
 <path d="M318,46 H392 V176 L385,182 L378,176 L371,182 L364,176 L357,182 L350,176 L343,182 L336,176 L329,182 L322,176 L318,180 Z" fill="#f4f7fc"/>
 <rect x="328" y="58" width="40" height="6" rx="2" fill="#0f2547"/>
 <rect x="328" y="76" width="54" height="4" rx="2" fill="#c3cddd"/><rect x="328" y="88" width="46" height="4" rx="2" fill="#c3cddd"/>
 <rect x="328" y="100" width="52" height="4" rx="2" fill="#c3cddd"/><rect x="328" y="112" width="40" height="4" rx="2" fill="#c3cddd"/>
 <rect x="326" y="132" width="58" height="1.5" fill="#9aa7bd"/>
 <text x="328" y="148" font-family="{SANS}" font-size="10" font-weight="700" fill="#5a6a84">TOTAL</text><text x="328" y="165" font-family="{SANS}" font-size="14" font-weight="800" fill="#0f2547">$12.75</text>
</g>
<g class="lift">
 <rect x="402" y="56" width="94" height="132" rx="10" fill="#fff"/>
 <path d="M412,56 H486 A10,10 0 0 1 496,66 V80 H402 V66 A10,10 0 0 1 412,56 Z" fill="#E1232E"/>
 <text x="449" y="73" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="800" letter-spacing="1.5" fill="#fff">KHQR</text>
 {"".join(qr)}
 <rect class="scan" x="406" y="90" width="86" height="2.5" fill="#E1232E" opacity=".8"/>
 <text x="449" y="180" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="#0f2547">$12.75</text>
</g>"""
card("card-minimart.svg", "POINT OF SALE", "MiniMart POS", "Store system with", "Bakong KHQR payments",
     minimart_art,
     ".scan{animation:scan 2.6s ease-in-out infinite}@keyframes scan{0%,100%{transform:translateY(0)}50%{transform:translateY(74px)}}"
     ".lift{animation:lift 5s ease-in-out infinite}@keyframes lift{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}")

ball = """
<g class="ball"><g transform="translate(452,98)">
 <circle r="34" fill="#fff" stroke="#0b1220" stroke-width="2"/>
 <polygon points="0,-12 11.4,-3.7 7,9.7 -7,9.7 -11.4,-3.7" fill="#0b1220"/>
 <path d="M0,-12 V-26 M11.4,-3.7 L25,-8 M7,9.7 L15,21 M-7,9.7 L-15,21 M-11.4,-3.7 L-25,-8" stroke="#0b1220" stroke-width="2"/>
 <path d="M-8,-30 L0,-26 L8,-30 A34,34 0 0 0 -8,-30 Z" fill="#0b1220"/>
 <path d="M30,-15 L25,-8 L29,1 A34,34 0 0 0 30,-15 Z" fill="#0b1220"/>
 <path d="M-30,-15 L-25,-8 L-29,1 A34,34 0 0 1 -30,-15 Z" fill="#0b1220"/>
 <path d="M24,24 L15,21 L9,30 A34,34 0 0 0 24,24 Z" fill="#0b1220"/>
 <path d="M-24,24 L-15,21 L-9,30 A34,34 0 0 1 -24,24 Z" fill="#0b1220"/>
</g></g>"""
spot_art = f"""
<g transform="translate(14,0)"><path d="M318,70 L344,54 Q358,64 372,54 L398,70 L388,92 L378,87 V176 H338 V87 L328,92 Z" fill="#1d4ed8"/>
<path d="M344,54 Q358,64 372,54" fill="none" stroke="{RED}" stroke-width="4"/>
<text x="358" y="132" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="800" fill="#fff">10</text></g>
<ellipse class="shadow" cx="452" cy="190" rx="30" ry="6" fill="#000" opacity=".35"/>
{ball}"""
card("card-spotshop.svg", "E-COMMERCE", "KHMER SPOT SHOP", "Football store with", "an admin panel", spot_art, tsize=25, css=
     ".ball{animation:bounce 1.4s cubic-bezier(.5,0,.5,1) infinite}@keyframes bounce{0%,100%{transform:translateY(54px)}50%{transform:translateY(0)}}"
     ".shadow{animation:sh 1.4s cubic-bezier(.5,0,.5,1) infinite;transform-box:fill-box;transform-origin:center}@keyframes sh{0%,100%{transform:scale(1);opacity:.4}50%{transform:scale(.55);opacity:.15}}")

pharma_art = f"""
<g transform="translate(345,82)"><circle r="34" fill="#0c3b34"/><rect x="-9" y="-24" width="18" height="48" rx="4" fill="#2fc29b"/><rect x="-24" y="-9" width="48" height="18" rx="4" fill="#2fc29b"/></g>
<g class="pill"><g transform="translate(446,120) rotate(-35)">
 <path d="M-46,0 A20,20 0 0 1 -26,-20 H0 V20 H-26 A20,20 0 0 1 -46,0 Z" fill="{RED}"/>
 <path d="M0,-20 H26 A20,20 0 0 1 26,20 H0 Z" fill="#f4f7fc"/>
 <rect x="-36" y="-13" width="22" height="5" rx="2.5" fill="#fff" opacity=".45"/>
</g></g>
<circle cx="392" cy="168" r="7" fill="#f4f7fc"/><circle cx="410" cy="182" r="5" fill="{GOLD}"/>"""
card("card-pharmasys.svg", "HEALTHCARE", "PharmaSys", "Pharmacy system", "with a Khmer interface", pharma_art,
     ".pill{animation:fl2 4s ease-in-out infinite}@keyframes fl2{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-10px) rotate(4deg)}}")

# ---------------- divider ----------------
divider = f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="24" viewBox="0 0 900 24" aria-hidden="true">
<style>.dot{{animation:run 5s linear infinite}}@keyframes run{{from{{transform:translateX(0)}}to{{transform:translateX(860px)}}}}{RM}</style>
<path d="M20,12 H880" stroke="#22345a" stroke-width="2" stroke-dasharray="2 8" stroke-linecap="round"/>
<g class="dot"><circle cx="20" cy="12" r="8" fill="{BLUE}" opacity=".18"/><circle cx="20" cy="12" r="3.5" fill="{BLUE}"/></g>
</svg>"""
write("divider.svg", divider)

# ---------------- footer ----------------
footer = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="200" viewBox="0 0 1200 200" role="img" aria-label="Thanks for visiting. Let's build something together.">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060b17"/><stop offset="1" stop-color="#13305b"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff3c4" stop-opacity=".55"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></linearGradient>
<clipPath id="r"><rect width="1200" height="200" rx="18"/></clipPath></defs>
<style>{BASE_CSS}
.back{{animation:back 18s linear infinite}}@keyframes back{{from{{transform:translateX(1380px)}}to{{transform:translateX(-200px)}}}}</style>
<g clip-path="url(#r)">
<rect width="1200" height="200" fill="url(#sky)"/>
{stars(60, 1200, 120, 99)}
<text x="600" y="78" text-anchor="middle" font-family="{SANS}" font-size="32" font-weight="700" fill="{INK}">Thanks for visiting</text>
<text x="600" y="110" text-anchor="middle" font-family="{MONO}" font-size="16" letter-spacing="2" fill="{BLUE2}">let's build something together · srongkosal@gmail.com</text>
{city(0, 300, 160, 8, 60, "#0a1630")}{city(900, 1200, 160, 9, 60, "#0a1630")}
<rect y="160" width="1200" height="40" fill="#050a15"/>
<path d="M0,180 H1200" stroke="#fff" stroke-opacity=".2" stroke-width="2" stroke-dasharray="26 22"/>
<g class="back"><g transform="translate(0,192) scale(-1,1)">{TUKTUK}</g></g>
</g>
<rect x=".5" y=".5" width="1199" height="199" rx="18" fill="none" stroke="#22345a"/>
</svg>"""
write("footer.svg", footer)
print("wrote", sorted(os.listdir(OUT)))

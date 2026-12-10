#!/usr/bin/env python3
"""Builds every animated SVG in ./assets (purple Solo-Leveling HUD theme) for Divya Priya's profile.
Run from the repo root:  python scripts/build_assets.py
The ASCII portrait is read from assets/ascii_face.txt."""
import os, random, textwrap, math
from html import escape as E

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

BG, PANEL, LINE = "#07040d", "#0f0a1a", "#2b1d47"
P1, P2, P3, P4 = "#8B5CF6", "#A855F7", "#C4B5FD", "#4c1d95"
TXT, MUTED = "#EDE9FE", "#8b7fa8"
MONO = "'Fira Code','SF Mono',Consolas,monospace"
SANS = "'Inter','Segoe UI',Helvetica,Arial,sans-serif"

def save(name, w, h, body, extra_css=""):
    css = f"""
    text{{font-family:{SANS};fill:{TXT}}}
    .m{{font-family:{MONO}}}
    .mut{{fill:{MUTED}}}
    {extra_css}
    """
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<defs>
<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{P1}"/><stop offset="1" stop-color="{P2}"/></linearGradient>
<linearGradient id="g2" x1="0" x2="1"><stop offset="0" stop-color="{P4}"/><stop offset="1" stop-color="{P3}"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>{css}</style>
<rect width="{w}" height="{h}" rx="16" fill="{BG}"/>
{body}
</svg>'''
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)

def panel(x, y, w, h, title=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
    if title:
        s += f'<text x="{x+18}" y="{y+28}" class="m" font-size="12" font-weight="700" letter-spacing="2" fill="{P3}" style="fill:{P3}">{E(title)}</text>'
    return s


# ---------------------------------------------------------------- mascot
CAT = """
....#...........#...
...###.........###..
...####.......####..
...#####################
""".strip()
def mascot():
    g = [
        "..X..........X..",
        ".XXX........XXX.",
        ".XXXXXXXXXXXXXX.",
        "XXXXXXXXXXXXXXXX",
        "XXXXXXXXXXXXXXXX",
        "XXX..XXXXXX..XXX",
        "XXX..XXXXXX..XXX",
        "XXXXXXXXXXXXXXXX",
        ".XXXXXX..XXXXXX.",
        "..XXXXXXXXXXXX..",
    ]
    s = 16; ox, oy = 60, 50
    cells = "".join(f'<rect x="{ox+x*s}" y="{oy+y*s}" width="{s}" height="{s}" fill="{P1 if (x+y)%7 else P2}"/>'
                    for y, row in enumerate(g) for x, c in enumerate(row) if c == "X")
    eyes = "".join(f'<rect class="eye" x="{ox+x*s}" y="{oy+y*s}" width="{s}" height="{s}" fill="{BG}"/>' for x, y in [(3,5),(3,6),(4,5),(4,6),(10,5),(10,6),(11,5),(11,6)])
    spark = f'<g class="sp" fill="{P1}"><rect x="20" y="30" width="8" height="8"/><rect x="340" y="40" width="8" height="8"/><rect x="330" y="200" width="6" height="6"/></g>'
    body = f'<g class="fl">{cells}{eyes}</g>{spark}<ellipse cx="{ox+8*s}" cy="236" rx="90" ry="8" fill="{P4}" opacity=".5" class="sh"/>'
    css = """.fl{animation:f 3s ease-in-out infinite}@keyframes f{50%{transform:translateY(-10px)}}
    .eye{transform-box:fill-box;transform-origin:center;animation:bl 4s infinite}@keyframes bl{0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
    .sp{animation:s 2s ease-in-out infinite}@keyframes s{50%{opacity:.2}}
    .sh{animation:sh 3s ease-in-out infinite}@keyframes sh{50%{rx:70}}"""
    save("mascot.svg", 380, 260, body, css)

# ---------------------------------------------------------------- divider

def divider():
    b = f'<line x1="0" y1="10" x2="900" y2="10" stroke="{LINE}"/><rect class="sw" x="0" y="8" width="160" height="4" rx="2" fill="url(#g)" filter="url(#glow)"/>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="20" viewBox="0 0 900 20"><defs><linearGradient id="g"><stop offset="0" stop-color="{P4}"/><stop offset=".5" stop-color="{P2}"/><stop offset="1" stop-color="{P4}"/></linearGradient><filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><style>.sw{{animation:m 4s linear infinite}}@keyframes m{{from{{transform:translateX(-160px)}}to{{transform:translateX(900px)}}}}</style>{b}</svg>'
    open(os.path.join(OUT, "divider.svg"), "w").write(svg)


# ---------------------------------------------------------------- hero
def hero():
    body = f"""
<g opacity=".35">{"".join(f'<line x1="0" y1="{y}" x2="900" y2="{y}" stroke="{LINE}" stroke-width=".5"/>' for y in range(0,220,12))}</g>
<rect x="0" y="0" width="900" height="3" fill="url(#g)"/>
<rect class="scan" x="0" y="0" width="900" height="30" fill="{P1}" opacity=".08"/>
<text x="450" y="52" text-anchor="middle" class="m" font-size="13" letter-spacing="6" style="fill:{P3}">[ SYSTEM NOTIFICATION ]</text>
<text class="glow" x="450" y="118" text-anchor="middle" font-size="58" font-weight="800" letter-spacing="4" filter="url(#glow)" style="fill:url(#g)">DIVYA PRIYA</text>
<text x="450" y="152" text-anchor="middle" class="m" font-size="15" style="fill:{TXT}">Software Developer<tspan style="fill:{P1}"> // </tspan>AI Engineer<tspan style="fill:{P1}"> // </tspan>Hackathon builder</text>
<text x="450" y="185" text-anchor="middle" class="m" font-size="12" style="fill:{MUTED}">&gt; PLAYER STATUS: BUILDING THINGS THAT MATTER<tspan class="cur" style="fill:{P2}"> █</tspan></text>
"""
    css = """
    .glow{animation:pulse 3s ease-in-out infinite}
    @keyframes pulse{0%,100%{opacity:.82}50%{opacity:1}}
    .scan{animation:scan 4s linear infinite}
    @keyframes scan{from{transform:translateY(-30px)}to{transform:translateY(220px)}}
    .cur{animation:blink 1s steps(2) infinite}
    @keyframes blink{50%{opacity:0}}
    """
    save("hero.svg", 900, 210, body, css)

# ---------------------------------------------------------------- status card
def status():
    rows = [("NAME", "Divya Priya"), ("CLASS", "Software Developer | AI Engineer"), ("GUILD", "VIT Chennai · B.Tech CSE (2024 – 2028)"),
            ("INTERNING", "Chakralaya Analytics (wearables)"), ("QUEST", "Secure GenAI CTI system: LangChain + LangGraph")]
    r = ""
    for i, (k, v) in enumerate(rows):
        y = 78 + i * 27
        r += f'<text x="330" y="{y}" class="m" font-size="12" style="fill:{MUTED}">{k}</text><text x="440" y="{y}" class="m" font-size="13" style="fill:{TXT}">{E(v)}</text><line x1="330" x2="860" y1="{y+9}" y2="{y+9}" stroke="{LINE}"/>'
    body = panel(0, 0, 900, 270) + f"""
<g transform="translate(55,45)">
 <circle cx="105" cy="100" r="92" fill="none" stroke="{P1}" stroke-width="2" class="ring" stroke-dasharray="6 8"/>
 <circle cx="105" cy="100" r="78" fill="{BG}" stroke="{P2}" stroke-width="3" filter="url(#glow)"/>
 <text x="105" y="118" text-anchor="middle" font-size="52" font-weight="800" style="fill:url(#g)">DP</text>
</g>
<text x="330" y="40" class="m" font-size="12" font-weight="700" letter-spacing="2" style="fill:{P3}">PLAYER STATUS</text>
{r}
<text x="330" y="250" class="m" font-size="12" style="fill:{P3}">LV 5</text>
<text x="370" y="250" class="m" font-size="12" style="fill:{MUTED}">5 hackathon podiums · next level at 6</text>
<rect x="330" y="220" width="530" height="12" rx="6" fill="#1a1230"/>
<rect class="xp" x="330" y="220" width="442" height="12" rx="6" fill="url(#g)" filter="url(#glow)"/>
"""
    css = """
    .xp{transform-box:fill-box;transform-origin:left;animation:fill 2.4s ease-out both}
    @keyframes fill{from{transform:scaleX(0)}to{transform:scaleX(1)}}
    .ring{transform-box:fill-box;transform-origin:center;animation:spin 24s linear infinite}
    @keyframes spin{to{transform:rotate(360deg)}}
    """
    save("status.svg", 900, 270, body, css)

# ---------------------------------------------------------------- skills
def skills():
    items = [("AI / ML", "TensorFlow · OpenCV · LangChain · LangGraph", 80), ("Backend", "Python · FastAPI · Flask · WebSockets", 82),
             ("Full-stack & mobile", "React · Flutter · TypeScript", 75), ("Cloud", "Azure · AWS · Microsoft Learn Lv 5", 70),
             ("DSA & competitive", "300+ LeetCode · CodeChef DSA 1517", 78), ("Computer vision", "RetinaNet at DRDO · OpenCV", 72)]
    b = panel(0, 0, 900, 240, "SKILL TRACKER")
    for i, (n, sub, lv) in enumerate(items):
        col, row = i % 2, i // 2
        x, y = 30 + col * 440, 58 + row * 56
        b += f"""<circle cx="{x+16}" cy="{y+14}" r="16" fill="#1a1230" stroke="{P1}"/>
<text x="{x+16}" y="{y+19}" text-anchor="middle" class="m" font-size="13" font-weight="700" style="fill:{P3}">{i+1}</text>
<text x="{x+44}" y="{y+12}" font-size="14" font-weight="600">{E(n)}</text>
<text x="{x+44}" y="{y+28}" class="m" font-size="10.5" style="fill:{MUTED}">{E(sub)}</text>
<text x="{x+390}" y="{y+12}" text-anchor="end" class="m" font-size="11" style="fill:{P3}">LV {lv}</text>
<rect x="{x+44}" y="{y+34}" width="346" height="7" rx="3.5" fill="#1a1230"/>
<rect class="b" style="animation-delay:{i*.25}s" x="{x+44}" y="{y+34}" width="{346*lv/100:.0f}" height="7" rx="3.5" fill="url(#g)"/>"""
    css = ".b{transform-box:fill-box;transform-origin:left;animation:fill 1.8s ease-out both}@keyframes fill{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
    save("skills.svg", 900, 240, b, css)

# ---------------------------------------------------------------- stats
def stats():
    data = [("1st place", 1), ("2nd place", 2), ("3rd overall", 1), ("Track win", 1), ("Top 10 / 3500+", 1)]
    b = panel(0, 0, 560, 300, "HACKATHON RESULTS") + panel(580, 0, 320, 300, "CODECHEF PYTHON SKILL TEST")
    base, mx = 250, 2
    for i, (n, v) in enumerate(data):
        x = 40 + i * 104
        h = 150 * v / mx
        b += f"""<rect class="col" style="animation-delay:{i*.2}s" x="{x}" y="{base-h}" width="56" height="{h}" rx="6" fill="url(#g)" filter="url(#glow)"/>
<text x="{x+28}" y="{base-h-8}" text-anchor="middle" class="m" font-size="14" font-weight="700" style="fill:{P3}">{v}</text>
<text x="{x+28}" y="{base+18}" text-anchor="middle" class="m" font-size="9.5" style="fill:{MUTED}">{E(n)}</text>"""
    r = 62; c = 2 * math.pi * r; pct = .73
    b += f"""<g transform="translate(740,130)">
<circle r="{r}" fill="none" stroke="#1a1230" stroke-width="16"/>
<circle class="don" r="{r}" fill="none" stroke="url(#g)" stroke-width="16" stroke-linecap="round" stroke-dasharray="{c*pct:.1f} {c:.1f}" transform="rotate(-90)" filter="url(#glow)"/>
<text y="4" text-anchor="middle" font-size="30" font-weight="800" style="fill:{TXT}">73%</text>
<text y="24" text-anchor="middle" class="m" font-size="10" style="fill:{MUTED}">Python</text></g>
<text x="740" y="240" text-anchor="middle" class="m" font-size="10.5" style="fill:{P3}">300+ LeetCode · 604 contributions</text>
<text x="740" y="262" text-anchor="middle" class="m" font-size="10.5" style="fill:{MUTED}">19 Kaggle notebooks · 13 CodeChef contests</text>"""
    css = """.col{transform-box:fill-box;transform-origin:bottom;animation:up 1.4s cubic-bezier(.2,.8,.2,1) both}
    @keyframes up{from{transform:scaleY(0)}to{transform:scaleY(1)}}
    .don{animation:dr 2.2s ease-out both}@keyframes dr{from{stroke-dasharray:0 400}}"""
    save("stats.svg", 900, 300, b, css)

# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("EventPulse", "1st Place · Reforge Hackathon, OSPC VIT Chennai", ["Hackathon", "1st place", "VIT Chennai"], 11),
    ("CivicFlow", "2nd Place · Innovative 5.0 Hackathon, Bionary Club VITC", ["Hackathon", "2nd place", "VIT Chennai"], 22),
    ("FreshRoute", "2nd Prize · Bugged Out Hackathon, IEEE RAS Club VITC", ["Hackathon", "2nd prize", "IEEE RAS"], 33),
    ("ParseFusion", "3rd Prize Overall (90+ teams) · DataQuest 3.0, ECDS VIT Chennai", ["Hackathon", "3rd overall", "90+ teams"], 44),
    ("VitalSense", "Track Winner · Dev Hub Hackathon, Fateh Educational Consultancy", ["Hackathon", "Track winner", "Dev Hub"], 55),
    ("Helio Sync", "Top 10 of 3500+ registrations · Devshouse'26, Google Developers Club VITC", ["Hackathon", "Top 10", "3500+ regs"], 66),
]
def slug(n): return n.lower().replace(" ", "-")
def cards():
    for name, desc, tags, seed in PROJECTS:
        rnd = random.Random(seed)
        banner = f'<rect width="420" height="110" fill="#0b0716"/><rect width="420" height="110" fill="url(#g2)" opacity=".18"/>'
        banner += f'<circle cx="350" cy="30" r="14" fill="{P3}" filter="url(#glow)" class="moon"/>'
        x = 0
        while x < 420:
            w = rnd.choice([16, 24, 32]); h = rnd.randint(20, 62)
            banner += f'<rect x="{x}" y="{110-h}" width="{w}" height="{h}" fill="#150d28"/>'
            if rnd.random() < .5: banner += f'<rect x="{x+w//2-2}" y="{110-h-12}" width="4" height="12" fill="#150d28"/>'
            x += w
        for _ in range(26):
            cx, cy = rnd.randint(0, 420), rnd.randint(78, 108)
            banner += f'<circle cx="{cx}" cy="{cy}" r="{rnd.choice([3,4,5])}" fill="{rnd.choice([P1,P2,P3])}" opacity=".85"/>'
        for _ in range(14):
            banner += f'<rect class="tw" style="animation-delay:{rnd.random()*3:.1f}s" x="{rnd.randint(0,420)}" y="{rnd.randint(4,50)}" width="2" height="2" fill="{P3}"/>'
        lines = textwrap.wrap(desc, 52)[:2]
        d = "".join(f'<text x="20" y="{152+i*16}" class="m" font-size="10.5" style="fill:{MUTED}">{E(l)}</text>' for i, l in enumerate(lines))
        pills, px = "", 20
        for t in tags:
            w = 14 + 7 * len(t)
            pills += f'<rect x="{px}" y="190" width="{w}" height="20" rx="10" fill="none" stroke="{P1}"/><text x="{px+w/2}" y="204" text-anchor="middle" class="m" font-size="10" style="fill:{P3}">{E(t)}</text>'
            px += w + 8
        body = f"""<clipPath id="c"><rect width="420" height="110" rx="16"/></clipPath>
<rect x=".5" y=".5" width="419" height="259" rx="14" fill="{PANEL}" stroke="{LINE}"/>
<g clip-path="url(#c)">{banner}</g>
<text x="20" y="136" font-size="16" font-weight="700">{E(name)}</text>
{d}{pills}
<rect x="20" y="222" width="130" height="26" rx="8" fill="url(#g)"/>
<text x="85" y="239" text-anchor="middle" font-size="12" font-weight="600" style="fill:#fff">View Details</text>
<text x="400" y="239" text-anchor="end" class="m" font-size="14" style="fill:{P1}">↗</text>"""
        css = ".moon{animation:p 4s ease-in-out infinite}@keyframes p{50%{opacity:.5}}.tw{animation:t 3s ease-in-out infinite}@keyframes t{50%{opacity:.1}}"
        save(f"card-{slug(name)}.svg", 420, 260, body, css)

# ---------------------------------------------------------------- timeline
def timeline():
    entries = [("2026", "Wearable App Development Intern", "at Chakralaya Analytics · 05/2026 – present", "Wearable & embedded systems: real-time IoT data, BLE, device connectivity."),
               ("2026", "SDE Intern", "at Nexrova Pvt Ltd · 02/2026 – 05/2026", "Python, FastAPI, WebSockets, AWS."),
               ("2025", "Computer Vision Intern", "at DRDO, Ministry of Defence · 05/2025 – 06/2025", "RetinaNet object detection."),
               ("2024", "Digital Marketing Intern", "at IIDE – The Digital School · 04/2024 – 05/2024", "First internship, before moving into engineering.")]
    n = len(entries)
    b = f'<line x1="50" y1="60" x2="50" y2="{20+(n-1)*92+40}" stroke="#4c1d95" stroke-width="2"/>'
    for i, (yr, role, co, desc) in enumerate(entries):
        y = 10 + i * 92
        b += f"""<circle class="dot" style="animation-delay:{i*.6}s" cx="50" cy="{y+36}" r="26" fill="#6d28d9" filter="url(#glow)"/>
<text x="50" y="{y+41}" text-anchor="middle" class="m" font-size="12" font-weight="700" style="fill:#fff">{yr}</text>
<rect x="100" y="{y}" width="780" height="72" rx="10" fill="{PANEL}" stroke="{LINE}"/>
<text x="120" y="{y+24}" font-size="15" font-weight="700">{E(role)}</text>
<text x="120" y="{y+42}" class="m" font-size="11.5" style="fill:{P1}">{E(co)}</text>
<text x="120" y="{y+60}" class="m" font-size="10.5" style="fill:{MUTED}">{E(desc)}</text>"""
    save("timeline.svg", 900, 10 + n * 92, b, ".dot{animation:d 3s ease-in-out infinite}@keyframes d{50%{opacity:.6}}")

def footer():
    pts = " ".join(f"{x},{40+14*math.sin(x/60)}" for x in range(0, 901, 15))
    body = f'<path d="M0,40 L{pts.replace(" ", " L")} L900,100 L0,100 Z" fill="url(#g2)" opacity=".5" class="wv"/><text x="450" y="64" text-anchor="middle" class="m" font-size="13" style="fill:{P3}">[ END OF SYSTEM LOG ]  ·  divyapriya382006@gmail.com</text>'
    save("footer.svg", 900, 100, body, ".wv{animation:w 5s ease-in-out infinite}@keyframes w{50%{transform:translateY(6px)}}")

# ---------------------------------------------------------------- ASCII portrait (from your own ascii_face.txt) + neofetch
def ascii_panel():
    src = open(os.path.join(OUT, "ascii_face.txt"), encoding="utf-8").read().split("\n")
    CUT = 68  # info text in the original starts at column 71
    face = [l[:CUT].rstrip() for l in src if l.strip() != "" or True][:len(src)]
    face = [l for l in face]
    ramp = " .:-=+*#%@"
    # density rank per character, so colours follow the face rather than the original glyph set
    rank = {c: i for i, c in enumerate(ramp)}
    fs, cw, lh = 11, 6.6, 12.5
    lines = []
    for y, row in enumerate(face):
        spans = ""
        for ch in row:
            if ch == " ": spans += " "; continue
            t = rank.get(ch, 5) / 9
            t = 0.45 + 0.55 * t
            r = int(76 + (233 - 76) * t); g = int(29 + (213 - 29) * t); b = int(149 + (255 - 149) * t)
            spans += f'<tspan style="fill:#{r:02x}{g:02x}{b:02x}">{E(ch)}</tspan>'
        lines.append(f'<text xml:space="preserve" x="24" y="{34 + y*lh:.1f}" class="m" font-size="{fs}">{spans}</text>')
    info = [("OS", "GitHubOS 2026"), ("Host", "VIT Chennai"), ("Role", "Software Developer | AI Engineer"),
            ("Kernel", "Full-Stack AI Core"), ("IDE", "VSCode 1.96.0"),
            ("Internships", "Chakralaya, Nexrova, DRDO, IIDE"), ("Awards", "5x Hackathon Podium"), ("Cloud", "Azure, AWS"),
            ("Lang.Code", "Python, C, C++, Java, Go"), ("Lang.Web", "HTML, CSS, Flutter"), ("Lang.Real", "English, Tamil, Hindi, French"),
            ("Contact", "divyapriya382006@gmail.com"), ("LinkedIn", "divya-priya38"), ("GitHub", "divyapriya382006")]
    x0 = 24 + CUT * cw + 30
    inf = f'<text x="{x0}" y="40" class="m" font-size="14" font-weight="700" style="fill:{P2}">divya@priya</text><text x="{x0}" y="54" class="m" font-size="11" style="fill:{LINE}">{"─"*34}</text>'
    for i, (k, v) in enumerate(info):
        inf += f'<text x="{x0}" y="{80+i*22}" class="m" font-size="12"><tspan style="fill:{P1}" font-weight="700">{k}</tspan><tspan style="fill:{MUTED}">: </tspan><tspan style="fill:{TXT}">{E(v)}</tspan></text>'
    for i, c in enumerate([P4, "#6d28d9", P1, P2, "#c084fc", P3, "#ddd6fe", TXT]):
        inf += f'<rect x="{x0+i*26}" y="{80+len(info)*22+8}" width="22" height="14" rx="3" fill="{c}"/>'
    w = int(x0 + 400); h = int(34 + len(face) * lh + 20)
    body = "".join(lines) + inf + f'<rect class="scan" x="0" y="0" width="{w}" height="26" fill="{P1}" opacity=".07"/>'
    css = f".scan{{animation:sc 5s linear infinite}}@keyframes sc{{from{{transform:translateY(-26px)}}to{{transform:translateY({h}px)}}}}"
    save("neofetch.svg", w, h, body, css)

if __name__ == "__main__":
    hero(); status(); skills(); stats(); cards(); mascot(); timeline(); divider(); footer(); ascii_panel()
    print("done")

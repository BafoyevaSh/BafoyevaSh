"""Draws the README pictures into assets/: python scripts/draw.py"""

from pathlib import Path

ASSETS = Path(__file__).parent.parent / "assets"
SANS = "ui-sans-serif,system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "light": dict(bg="#FFF6F3", card="#FFFFFF", ink="#2B1A24", soft="#6B5560", line="#EBD5D3", a="#8A2F5D", b="#B8432C", on="#FFFFFF"),
    "dark": dict(bg="#1B141C", card="#2A202C", ink="#FBEFF3", soft="#BBA8B3", line="#43333F", a="#E58AB3", b="#FF9B7A", on="#2B1A24"),
}
CHAT = [
    ("Who is Shali?", "A software engineer, mostly backend"),
    ("What does Shali build?", "APIs, and the AI agents that use them"),
    ("What is under them?", "Python, FastAPI and PostgreSQL"),
]
WORK = [
    ("APIs", "Services that answer bad", "input with a clear error"),
    ("Data", "Files and databases turned", "into tables you can query"),
    ("AI agents", "They write the SQL, run it", "and answer with a chart"),
    ("MCP servers", "Tools an agent can call,", "within the person's rights"),
    ("Live voice", "Speech streamed in and", "turned into text"),
    ("Tests", "So a bug that is fixed", "stays fixed"),
]
TOOLS = ["Python", "FastAPI", "PostgreSQL", "Redis", "LangGraph", "MCP"]
LOOP = 17


def svg(height, title, c, style, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {height}" role="img" aria-label="{title}">
<title>{title}</title>
<defs><linearGradient id="g"><stop stop-color="{c["a"]}"/><stop offset="1" stop-color="{c["b"]}"/></linearGradient>
<clipPath id="frame"><rect width="1000" height="{height}" rx="20"/></clipPath></defs>
<style>{style}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<g clip-path="url(#frame)" font-family="{SANS}"><rect width="1000" height="{height}" fill="{c["bg"]}"/>
{body}
</g></svg>
'''


def show(name, start, end):
    """Keyframes that show a thing from one second of the loop to another."""
    a, b = start / LOOP * 100, end / LOOP * 100
    return (f"@keyframes {name}{{0%,{a:.2f}%{{opacity:0;transform:translateY(14px)}}{a + 2:.2f}%,{b:.2f}%{{opacity:1;transform:none}}"
            f"{b + 1:.2f}%,100%{{opacity:0;transform:none}}}}.{name}{{animation:{name} {LOOP}s infinite both}}\n")


def chat(c):
    """The name on the left; on the right, someone asks about Shali and gets answers."""
    style = f'''
.dots{{opacity:0}}.dots circle{{animation:bob .9s ease-in-out infinite alternate}}@keyframes bob{{to{{transform:translateY(-6px)}}}}
.stroke{{stroke-dasharray:1;animation:stroke {LOOP}s infinite both}}@keyframes stroke{{0%{{stroke-dashoffset:1}}9%,100%{{stroke-dashoffset:0}}}}
'''
    bubbles = ""
    for i, (question, answer) in enumerate(CHAT):
        t, y = .3 + i * 3.6, 34 + i * 122
        style += show(f"q{i}", t, 16.4) + show(f"d{i}", t + .9, t + 1.9) + show(f"a{i}", t + 2.1, 16.4)
        w = len(question) * 10 + 44
        bubbles += (f'<g class="q{i}"><rect x="430" y="{y}" width="{w}" height="48" rx="24" fill="{c["card"]}" stroke="{c["line"]}"/>'
                    f'<text x="{430 + w / 2}" y="{y + 31}" fill="{c["ink"]}">{question}</text></g>')
        dots = "".join(f'<circle cx="{894 + n * 16}" cy="{y + 86}" r="5" fill="{c["b"]}" style="animation-delay:-{.9 - n * .25:.2f}s"/>' for n in range(3))
        bubbles += f'<g class="dots d{i}">{dots}</g>'
        w = len(answer) * 10 + 44
        bubbles += (f'<g class="a{i}"><rect x="{960 - w}" y="{y + 59}" width="{w}" height="48" rx="24" fill="url(#g)"/>'
                    f'<text x="{960 - w / 2}" y="{y + 90}" font-weight="600" fill="{c["on"]}">{answer}</text></g>')
    body = f'''<text x="46" y="222" font-size="112" font-weight="800" letter-spacing="-4" fill="{c["ink"]}">Shali</text>
<path class="stroke" pathLength="1" d="M52 256C110 238 160 270 214 252S300 246 322 254" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round"/>
<g font-size="19.5" text-anchor="middle">{bubbles}</g>'''
    return svg(420, "A chat about Shali: a software engineer, mostly backend, who builds APIs and the AI agents that use them.", c, style, body)


def glyphs(c):
    """One small moving sign for each kind of work, drawn in a 72 by 40 box."""
    def rect(x, y, w, h, cls, delay=0.0, fill="url(#g)"):
        return f'<rect class="{cls}" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}"/>'

    ends = f'<circle cx="8" cy="20" r="7" fill="{c["a"]}"/><circle cx="64" cy="20" r="7" fill="{c["b"]}"/>'
    return [
        f'<path d="M12 4L2 20L12 36M60 4L70 20L60 36" fill="none" stroke="{c["a"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle class="pass" cx="24" cy="20" r="5" fill="{c["b"]}"/>',
        "".join(rect(0, 2 + n * 14, 72, 8, "fill", n * .3) for n in range(3)),
        "".join(rect(2 + n * 18, 40 - h, 12, h, "grow", n * .2) for n, h in enumerate((18, 28, 22, 40))),
        f'<path class="link" d="M18 20H54" stroke="{c["soft"]}" stroke-width="3" stroke-dasharray="6 6"/>{ends}',
        "".join(rect(n * 11, 20 - h / 2, 6, h, "wave", -n * .23) for n, h in enumerate((14, 30, 40, 22, 36, 26, 12))),
        f'<path class="tick" pathLength="1" d="M8 21L28 38L64 3" fill="none" stroke="{c["b"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
    ]


def work(c):
    """Six cards: what Shali does on the backend."""
    style = """
rect,path,circle{transform-box:fill-box}
.pass{animation:pass 1.4s ease-in-out infinite alternate}@keyframes pass{to{transform:translateX(24px)}}
.fill{transform-origin:0 0;animation:fill 4s ease-out infinite both}@keyframes fill{0%{transform:scaleX(.1)}35%,90%{transform:none}100%{transform:scaleX(.1)}}
.grow{transform-origin:0 100%;animation:grow 4s ease-out infinite both}@keyframes grow{0%{transform:scaleY(.1)}30%,90%{transform:none}100%{transform:scaleY(.1)}}
.link{animation:link .8s linear infinite}@keyframes link{to{stroke-dashoffset:-12}}
.wave{transform-origin:50% 50%;animation:wave .7s ease-in-out infinite alternate}@keyframes wave{to{transform:scaleY(.3)}}
.tick{stroke-dasharray:1;animation:tick 4s ease-out infinite both}@keyframes tick{0%{stroke-dashoffset:1}25%,100%{stroke-dashoffset:0}}"""
    cards = ""
    for i, ((name, one, two), glyph) in enumerate(zip(WORK, glyphs(c))):
        x, y = 24 + i % 3 * 324, 24 + i // 3 * 208
        cards += (f'<g transform="translate({x} {y})"><rect width="304" height="188" rx="16" fill="{c["card"]}" stroke="{c["line"]}"/>'
                  f'<g transform="translate(24 24)">{glyph}</g><text x="24" y="106" font-size="25" font-weight="700" fill="{c["ink"]}">{name}</text>'
                  f'<text font-size="18.5" fill="{c["soft"]}"><tspan x="24" y="138">{one}</tspan><tspan x="24" y="163">{two}</tspan></text></g>')
    return svg(444, "What Shali does on the backend: " + ", ".join(w[0] for w in WORK), c, style, cards)


def tools(c):
    """A ribbon of tools that never stops; three copies in a row hide the seam."""
    x, pills = 0, ""
    for i, tool in enumerate(TOOLS):
        w = len(tool) * 14 + 52
        look = 'fill="url(#g)"' if i % 3 == 0 else f'fill="{c["card"]}" stroke="{c["line"]}"'
        pills += (f'<rect x="{x}" y="22" width="{w}" height="56" rx="28" {look}/>'
                  f'<text x="{x + w / 2}" y="58" fill="{c["on"] if i % 3 == 0 else c["ink"]}">{tool}</text>')
        x += w + 16
    style = f".ribbon{{animation:ribbon 20s linear infinite}}@keyframes ribbon{{to{{transform:translateX(-{x}px)}}}}"
    body = f'''<g class="ribbon" font-size="23" font-weight="600" text-anchor="middle">{pills}<g transform="translate({x})">{pills}</g><g transform="translate({2 * x})">{pills}</g></g>'''
    return svg(100, "Tools: " + ", ".join(TOOLS), c, style, body)


if __name__ == "__main__":
    for theme, colours in THEMES.items():
        for name, draw in (("chat", chat), ("work", work), ("tools", tools)):
            (ASSETS / f"{name}-{theme}.svg").write_text(draw(colours), encoding="utf-8")

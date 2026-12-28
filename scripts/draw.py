"""Draws the moving pictures of the README into assets/: python scripts/draw.py"""

from pathlib import Path

ASSETS = Path(__file__).parent.parent / "assets"
FONT = "ui-sans-serif,system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
LIGHT = dict(bg="#FBF6F1", ink="#2B1B2E", soft="#6B5870", line="#DCCBD3", card="#FFFFFF", acc="#8A2F5D", on="#FFFFFF", tint="#F3E4EA")
DARK = dict(bg="#1C1420", ink="#F6ECF2", soft="#BFAAB9", line="#4A3850", card="#291E2F", acc="#E58AB3", on="#1C1420", tint="#3A2638")


def shown(name, start, end=95, frm="opacity:0", to="opacity:1", takes=3):
    """Keyframes: `frm` until `start` percent of the loop, then `to`, and back at `end`."""
    return f"@keyframes {name}{{0%,{start}%{{{frm}}}{start + takes}%,{end}%{{{to}}}{min(end + 4, 100)}%,100%{{{frm}}}}}"


def picture(width, height, label, colours, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">'
            f'<title>{label}</title><style>text{{font-family:{FONT};fill:{colours["ink"]}}}.s{{fill:{colours["soft"]}}}{css}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}.cover,.dot{opacity:0}}</style>'
            f'<rect width="{width}" height="{height}" rx="18" fill="{colours["bg"]}"/>{body}</svg>\n')


def header(c):
    steps = ["Create the meeting", "Open a board", "Add a task with the link"]
    css = "".join([
        ".a{animation:12s ease-in-out infinite both}.p{transform-box:fill-box;transform-origin:center}",
        shown("ask", 1), shown("card", 24, frm="opacity:0;transform:translateY(14px)", to="opacity:1;transform:none", takes=4),
        "@keyframes type{0%,4%{transform:translateX(0)}20%,100%{transform:translateX(400px)}}",
        "@keyframes press{0%,46%{transform:scale(1)}48%{transform:scale(.93)}51%,100%{transform:scale(1)}}",
        "@keyframes label{0%,51%{opacity:1}53%,95%{opacity:0}99%,100%{opacity:1}}", shown("done", 79),
        "@keyframes work{0%,52%{opacity:0}54%,77%{opacity:1}79%,100%{opacity:0}}",
        "@keyframes carry{0%,60%{opacity:0;transform:translateY(0)}62%{opacity:1;transform:translateY(0)}69%{opacity:1;transform:translateY(76px)}71%,100%{opacity:0;transform:translateY(76px)}}",
        *(shown(f"row{i}", 28 + i * 4) for i in range(3)),
        *(shown(f"fill{i}", 54 + i * 8, frm="opacity:0;transform:scale(.4)", to="opacity:1;transform:scale(1)") for i in range(3)),
        *(shown(f"tick{i}", 55 + i * 8, frm="stroke-dashoffset:20", to="stroke-dashoffset:0") for i in range(3)),
        "@keyframes rise{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}.r{animation:rise .8s ease-out both}",
    ])

    def a(name, more=""):
        return f'class="a {more}" style="animation-name:{name}"'

    rows = ""
    for i, step in enumerate(steps):
        y = 170 + i * 38
        rows += (f'<g {a(f"row{i}")}><circle cx="534" cy="{y}" r="11" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
                 f'<text x="558" y="{y + 5}" font-size="16">{step}</text></g>'
                 f'<circle {a(f"fill{i}", "p")} cx="534" cy="{y}" r="12" fill="{c["acc"]}"/>'
                 f'<path {a(f"tick{i}")} d="M528.500 {y}l4 4.500 7.500-8.500" fill="none" stroke="{c["on"]}" stroke-width="2.400" '
                 'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="20"/>')
    body = f'''
<g class="r"><text x="48" y="158" font-size="68" font-weight="700">Shali</text></g>
<g class="r" style="animation-delay:.2s"><text x="50" y="198" font-size="21" class="s">Software engineer</text></g>
<g class="r" style="animation-delay:.4s"><text x="50" y="228" font-size="17" class="s">Python backends and AI agents that do real work</text></g>
<clipPath id="b"><rect x="508" y="40" width="404" height="56" rx="16"/></clipPath>
<g {a("ask")}><g clip-path="url(#b)"><rect x="508" y="40" width="404" height="56" fill="{c["tint"]}"/>
<text x="528" y="74" font-size="16">Book a meeting and put its link in a task</text>
<g {a("type", "cover")}><rect x="524" y="42" width="392" height="52" fill="{c["tint"]}"/><rect x="524" y="58" width="2" height="21" fill="{c["acc"]}"/></g></g></g>
<g {a("card")}><rect x="508" y="116" width="404" height="206" rx="16" fill="{c["card"]}" stroke="{c["line"]}" stroke-width="1.500"/>
<text x="528" y="144" font-size="13" class="s">Three steps, one confirm</text>{rows}
<path d="M888 170V246" stroke="{c["line"]}" stroke-width="2" stroke-dasharray="2 5"/>
<circle {a("carry", "dot")} cx="888" cy="170" r="5" fill="{c["acc"]}"/>
<g {a("press", "p")}><rect x="780" y="274" width="116" height="36" rx="18" fill="{c["acc"]}"/>
<text class="a" x="838" y="297" text-anchor="middle" font-size="15" font-weight="600" style="animation-name:label;fill:{c["on"]};opacity:0">Confirm</text>
<text class="a" x="838" y="297" text-anchor="middle" font-size="15" font-weight="600" style="animation-name:work;fill:{c["on"]};opacity:0">Working…</text>
<text x="838" y="297" text-anchor="middle" font-size="15" font-weight="600" class="a" style="animation-name:done;fill:{c["on"]}">All done</text></g></g>'''
    return picture(960, 352, "Shali, software engineer. A request becomes a plan, is confirmed once, and its steps are done.", c, css, body)


LAYERS = [("Screen", ["React", "TypeScript", "Tailwind"]), ("API", ["FastAPI", "Django", "Pydantic"]),
          ("Agent", ["LangGraph", "MCP", "Evals"]), ("Jobs", ["Celery", "Redis"]), ("Data", ["PostgreSQL", "SQLAlchemy"])]


def stack(c):
    """A request goes down through the layers and its answer comes back up; each layer lights as it passes."""
    step, top = 54, 50
    css = [f"@keyframes go{{0%{{transform:translateY(0)}}45%,50%{{transform:translateY({step * 4}px)}}95%,100%{{transform:translateY(0)}}}}",
           ".g{animation:go 9s linear infinite}.l{animation:9s linear infinite both}"]
    body = f'<path d="M64 {top}V{top + step * 4}" stroke="{c["line"]}" stroke-width="2"/>'
    for i, (name, tools) in enumerate(LAYERS):
        y, down, up = top + i * step, i * 11.25, 95 - i * 11.25
        lit = sorted({round(down, 2), round(up, 2)})
        frames = "".join(f"{max(t - 3, 0)}%{{opacity:0}}{t}%{{opacity:1}}{min(t + 7, 100)}%{{opacity:0}}" for t in lit) if i < 4 else "42%{opacity:0}45%,50%{opacity:1}57%{opacity:0}"
        css.append(f"@keyframes l{i}{{{frames}}}")
        body += (f'<circle cx="64" cy="{y}" r="6" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
                 f'<text x="96" y="{y + 6}" font-size="17" font-weight="600">{name}</text>')
        for k, tool in enumerate(tools):
            x = 210 + k * 236
            box = f'x="{x}" y="{y - 19}" width="220" height="38" rx="12"'
            body += (f'<rect {box} fill="{c["card"]}" stroke="{c["line"]}" stroke-width="1.500"/>'
                     f'<rect {box} fill="{c["tint"]}" stroke="{c["acc"]}" stroke-width="2" opacity="0" class="l" style="animation-name:l{i}"/>'
                     f'<text x="{x + 110}" y="{y + 5}" text-anchor="middle" font-size="15">{tool}</text>')
    body += f'<g class="g dot"><circle cx="64" cy="{top}" r="13" fill="{c["acc"]}" opacity=".22"/><circle cx="64" cy="{top}" r="7" fill="{c["acc"]}"/></g>'
    return picture(960, top * 2 + step * 4, "The layers I work on: screen, API, agent, jobs and data", c, "".join(css), body)


if __name__ == "__main__":
    for theme, colours in (("light", LIGHT), ("dark", DARK)):
        (ASSETS / f"header-{theme}.svg").write_text(header(colours), encoding="utf-8")
        (ASSETS / f"stack-{theme}.svg").write_text(stack(colours), encoding="utf-8")

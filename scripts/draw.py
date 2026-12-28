"""Draws the README header into assets/: python scripts/draw.py"""

from pathlib import Path

ASSETS = Path(__file__).parent.parent / "assets"
FONT = "ui-sans-serif,system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "light": dict(ink="#1F2328", soft="#59636E", line="#D1D9E0", a="#8A2F5D", b="#D9573F"),
    "dark": dict(ink="#F0F6FC", soft="#9198A1", line="#3D444D", a="#E58AB3", b="#FF9B7A"),
}
TOOLS = ["FastAPI", "LangGraph", "MCP", "PostgreSQL", "React"]
STRANDS = 2 * len(TOOLS) - 1
MIDDLE = 120


def header(c):
    """Strands run in from the left, cross, and part to the tools; light runs along them without a stop."""
    lines = lights = labels = ""
    for i in range(STRANDS):
        off = i - STRANDS // 2
        named = i % 2 == 0
        start, end = MIDDLE - off * 15, MIDDLE + off * 22
        path = f"M400 {start}C500 {start} 540 {MIDDLE + off * 3} 620 {MIDDLE + off * 3}S750 {end} 870 {end}"
        seconds = 5 + (i * 7 % 5) * .6
        lines += f'<path d="{path}" stroke="{c["line"]}" stroke-width="1.200"/>'
        lights += (f'<path d="{path}" pathLength="300" stroke="url(#g)" stroke-width="{2.4 if named else 1.4}" stroke-linecap="round" '
                   f'stroke-dasharray="{46 if named else 24} {104 if named else 126}">'
                   f'<animate attributeName="stroke-dashoffset" from="150" to="0" dur="{seconds / 2:.1f}s" begin="-{i * .7:.1f}s" repeatCount="indefinite"/></path>')
        if named:
            labels += f'<text x="884" y="{end + 5}" font-size="14" fill="{c["soft"]}">{TOOLS[i // 2]}</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 240" role="img" aria-label="Shali, software engineer">
<title>Shali, software engineer</title>
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="400" x2="870" y1="0" y2="0"><stop stop-color="{c["a"]}"/><stop offset="1" stop-color="{c["b"]}"/></linearGradient>
<linearGradient id="f" gradientUnits="userSpaceOnUse" x1="400" x2="870" y1="0" y2="0"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".25" stop-color="#fff"/></linearGradient>
<mask id="m" maskUnits="userSpaceOnUse" x="380" y="0" width="500" height="240"><rect x="380" width="500" height="240" fill="url(#f)"/></mask></defs>
<g font-family="{FONT}"><text x="4" y="128" font-size="60" font-weight="700" letter-spacing="-1.500" fill="{c["ink"]}">Shali</text>
<text x="6" y="160" font-size="19" fill="{c["soft"]}">Software engineer, backend and AI</text>{labels}</g>
<g mask="url(#m)" fill="none">{lines}{lights}</g>
</svg>
'''


if __name__ == "__main__":
    for theme, colours in THEMES.items():
        (ASSETS / f"header-{theme}.svg").write_text(header(colours), encoding="utf-8")

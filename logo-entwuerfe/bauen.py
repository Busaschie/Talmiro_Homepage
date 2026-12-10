"""Erzeugt die drei Logo-Entwürfe (Zeichen und Querformat) als SVG."""
from pathlib import Path

HIER = Path(__file__).parent
SCHWARZ = "#141413"

ZEICHEN = {
    # A: fünf Tonbalken, oben bündig, ergeben ein T
    "a-stimme": "".join(
        f'<rect x="{x}" y="32" width="32" height="{h}" rx="16"/>'
        for x, h in zip((16, 64, 112, 160, 208), (48, 80, 192, 80, 48))
    ),
    # B: Scheibe mit zwei Ausschnitten, übrig bleibt ein T
    "b-rund": '<path d="M17.8 108 A112 112 0 0 1 238.2 108 H188 A36 36 0 0 0 152 144 V237.4 '
              'A112 112 0 0 1 104 237.4 V144 A36 36 0 0 0 68 108 Z"/>',
    # C: A ohne Querstrich, darin ein Punkt (der eine passende Mensch)
    "c-treffer": '<path d="M108 32 H148 L236 224 H196 L128 76 L60 224 H20 Z"/><circle cx="128" cy="188" r="28"/>',
}


def wortmarke(punkt_a: bool) -> tuple[str, int]:
    """TALMIRO aus geometrischen Strichen, Versalhöhe 100. Gibt SVG und Breite zurück."""
    quer = "" if punkt_a else '<path d="M21 68 H65"/>'
    punkt = f'<circle cx="43" cy="77" r="11" fill="{SCHWARZ}" stroke="none"/>' if punkt_a else ""
    buchstaben = [
        (70, '<path d="M0 6.5 H70 M35 6.5 V100"/>'),
        (86, '<path d="M7 100 L43 7 L79 100"/>' + quer + punkt),
        (56, '<path d="M6.5 0 V93.5 H56"/>'),
        (96, '<path d="M7 100 V8 L48 70 L89 8 V100"/>'),
        (13, '<path d="M6.5 0 V100"/>'),
        (66, '<path d="M6.5 100 V6.5 H38 A22.5 22.5 0 0 1 38 51.5 H6.5 M36 51.5 L62 100"/>'),
        (100, '<circle cx="50" cy="50" r="43.5"/>'),
    ]
    x, teile = 0, []
    for breite, form in buchstaben:
        teile.append(f'<g transform="translate({x} 0)">{form}</g>')
        x += breite + 32
    stil = f'fill="none" stroke="{SCHWARZ}" stroke-width="13" stroke-linejoin="bevel"'
    return f'<g {stil}>{"".join(teile)}</g>', x - 32


def svg(breite: int, inhalt: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {breite} 256" width="{breite}" height="256" '
            f'role="img" aria-label="Talmiro">{inhalt}</svg>\n')


for name, form in ZEICHEN.items():
    zeichen = f'<g fill="{SCHWARZ}">{form}</g>'
    (HIER / f"{name}.svg").write_text(svg(256, zeichen), encoding="utf-8")
    wort, w = wortmarke(punkt_a=name == "c-treffer")
    quer = zeichen + f'<g transform="translate(304 78)">{wort}</g>'
    (HIER / f"{name}-quer.svg").write_text(svg(304 + w + 16, quer), encoding="utf-8")

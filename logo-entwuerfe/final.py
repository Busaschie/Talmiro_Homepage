"""Endfassung „T mit Kopf“: Zeichen, Kleinversion, Querformat, gestapelt. Schreibt nach ../logo und ../src/assets."""
from pathlib import Path

from bauen import SCHWARZ, wortmarke

HIER = Path(__file__).parent
LOGO = HIER.parent / "logo"
ASSETS = HIER.parent / "src" / "assets"
SCHWARZ_WEISS = "#FFFFFF"

# Hauptzeichen: zwei Linien (Stärke 30, Spalt 10) und der Punkt, als gefüllte Flächen
ZEICHEN = (
    '<path d="M32 77 H62 A61 61 0 0 1 123 138 V216 A15 15 0 0 1 93 216 V138 A31 31 0 0 0 62 107 H32 A15 15 0 0 1 32 77 Z"/>'
    '<path d="M224 77 H194 A61 61 0 0 0 133 138 V216 A15 15 0 0 0 163 216 V138 A31 31 0 0 1 194 107 H224 A15 15 0 0 0 224 77 Z"/>'
    '<circle cx="128" cy="56" r="29"/>'
)
RAHMEN = "15 25 226 208"  # eng um das Zeichen, 2 Einheiten Luft

# Kleinversion (Favicon): ein geschlossener, kräftiger Stamm
KLEIN = (
    '<path d="M30 80 H76 A58 58 0 0 1 128 112 A58 58 0 0 1 180 80 H226 A18 18 0 0 1 226 116 H180 '
    'A22 22 0 0 0 158 138 V216 A18 18 0 0 1 140 234 H116 A18 18 0 0 1 98 216 V138 A22 22 0 0 0 76 116 H30 A18 18 0 0 1 30 80 Z"/>'
    '<circle cx="128" cy="50" r="33"/>'
)
RAHMEN_KLEIN = "6 6 244 244"


def svg(viewbox: str, inhalt: str) -> str:
    _, _, b, h = viewbox.split()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" width="{b}" height="{h}" role="img" '
            f'aria-label="Talmiro"><title>Talmiro</title>{inhalt}</svg>\n')


def gruppe(farbe: str, form: str) -> str:
    return f'<g fill="{farbe}">{form}</g>'


def schreibe(pfad: Path, text: str) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text(text, encoding="utf-8", newline="\n")


wort, breite = wortmarke(punkt_a=False)
for farbe, name in ((SCHWARZ, "schwarz"), (SCHWARZ_WEISS, "weiss")):
    zeichen = gruppe(farbe, ZEICHEN)
    w = wort.replace(SCHWARZ, farbe)
    schreibe(LOGO / f"talmiro-zeichen-{name}.svg", svg(RAHMEN, zeichen))
    schreibe(LOGO / f"talmiro-zeichen-klein-{name}.svg", svg(RAHMEN_KLEIN, gruppe(farbe, KLEIN)))
    # Querformat: Versalhöhe 100 mittig neben dem Zeichen (Höhe 208)
    quer = f'<g transform="translate(-15 -25)">{zeichen}</g><g transform="translate(290 62)">{w}</g>'
    schreibe(LOGO / f"talmiro-quer-{name}.svg", svg(f"-8 -8 {290 + breite + 16} 224", quer))
    gestapelt = (f'<g transform="translate({breite / 2 - 128} -25)">{zeichen}</g>'
                 f'<g transform="translate(0 256)">{w}</g>')
    schreibe(LOGO / f"talmiro-gestapelt-{name}.svg", svg(f"-24 -24 {breite + 48} 404", gestapelt))

# Website: gleiche Dateinamen wie bisher
schreibe(ASSETS / "logo-talmiro.svg", svg(RAHMEN, gruppe(SCHWARZ, ZEICHEN)))
schreibe(ASSETS / "logo-talmiro-hell.svg", svg(RAHMEN, gruppe(SCHWARZ_WEISS, ZEICHEN)))
schreibe(ASSETS / "logo-favicon.svg", svg(RAHMEN_KLEIN, gruppe(SCHWARZ, KLEIN)))
schreibe(HIER.parent / "scripts" / "og-mark.svg", svg(RAHMEN, gruppe(SCHWARZ, ZEICHEN)))

schreibe(LOGO / "LIES-MICH.md", """# Talmiro-Logo „T mit Kopf“

- Farben: Schwarz #141413 auf hellem, Weiß #FFFFFF auf dunklem Grund. Keine weiteren Farben.
- Freiraum rundum: mindestens ein Punkt-Durchmesser des Zeichens.
- Mindestgröße: Zeichen 24 px, darunter die Kleinversion (`talmiro-zeichen-klein-*`); Querformat ab 120 px Breite.
- Nicht verzerren, nicht drehen, Punkt nicht verschieben, keine Schatten.
- Quelle: `logo-entwuerfe/final.py`. Eine Markenrecherche steht noch aus.
""")

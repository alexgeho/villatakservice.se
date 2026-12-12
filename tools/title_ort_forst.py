#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Title med orten först (10.12.2026, ägarens «ok»).

SearchPilot-test 2025: orten först i title på lokala sidor gav +8,5 % organisk trafik.
«Takbyte i Bromma – lertegel, småstugor och solceller» → «Bromma – takbyte: lertegel, småstugor och solceller».

Bara <title> och og:title ändras – H1, URL och brödtext är som förut. Bara titlar i formen
«<Tjänst> i/på <Ort> – <resten>» (ortsidor och Stockholm-hubbar); hubbarna har handskrivna titlar i HUB.
10.12 (andra steget): även ortsidor utan «i/på» («Golvslipning Bromma – …» → «Bromma – golvslipning: …»),
bara <tjänst>-<ort>.html där orten stämmer med filnamnet. GSC-titlarna i seo_overrides.py (OVERRIDES) rörs inte.
Körs ALLRA SIST i generate.py (efter seo_score_fix.py). Idempotent.

Användning: python3 tools/title_ort_forst.py           (skriver)
            python3 tools/title_ort_forst.py --check   (exit 1 om någon sida ännu har gamla formen)
"""
import glob, html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLE_MAX = 60

# «<Tjänst> i/på <Ort> – <resten>»; tjänsten får inte innehålla tankstreck (då är titeln redan omgjord).
OLD = re.compile(r"^(?P<svc>[^–]+?) (?P<prep>i|på) (?P<ort>[A-ZÅÄÖ][^–]*?) – (?P<tail>.+)$")

# Hubbar och startsida: handskrivna (svenska som låter naturligt, samma ord som förut).
HUB = {
    "index.html": "Bromma och Stockholm – takl&auml;ggare: takbyte, takrenovering",
    "dalarna.html": "Dalarna – takläggare i Borlänge, Falun &amp; hela regionen",
    "attefallshus.html": "Stockholm – attefallshus: bygga nyckelfärdigt, mått och lov",
    "badrumsrenovering.html": "Stockholm – badrumsrenovering: tätskikt, fall och intyg",
    "bygg.html": "Stockholm – bygg &amp; renovering: tillbyggnad och renovering",
    "byggfirma.html": "Stockholm – byggfirma: total entreprenad för villa",
    "fasadrenovering.html": "Stockholm – fasadrenovering: panel, puts och isolering",
    "fonsterbyte.html": "Stockholm – fönsterbyte: nya fönster eller renovering",
    "friggebod.html": "Stockholm – friggebod: nya regler, upp till 30 m²",
    "fritidshus.html": "Stockholm – bygga fritidshus nyckelfärdigt",
    "golvlaggning.html": "Stockholm – golvläggning: parkett, trägolv och slipning",
    "koksrenovering.html": "Stockholm – köksrenovering: el, VVS, fläkt och ROT",
    "malare.html": "Stockholm – fasadmålare och målare: fasad, fönster, inomhus",
    "nybyggnad-villa.html": None,  # automatisk form räcker
    "papptak.html": "Stockholm – papptak: byta &amp; lägga papptak",
    "platslagare.html": "Stockholm – plåtslagare för tak, rännor, bleck och beslag",
    "plattak.html": "Stockholm – plåttak: nytt plåttak &amp; plåtarbeten",
    "snickare.html": "Stockholm – snickare för altan, väggar, dörrar och inredning",
    "takbesiktning.html": "Stockholm – besikta tak: besiktning av tak på villa",
    "takbyte.html": "Stockholm – takbyte på villa: fast pris &amp; ROT",
    "takmalning.html": "Stockholm – takmålning: målning av plåttak med ROT",
    "takrenovering.html": "Stockholm – takrenovering: reparation av tak och plåt",
    "taktvatt.html": "Stockholm – taktvätt: ta bort mossa skonsamt",
    "tillbyggnad.html": "Stockholm – tillbyggnad av villa: bygga till hus",
    "villarenovering.html": "Stockholm – villarenovering: totalrenovering av villa",
}


def lcfirst(s):
    return s[:1].lower() + s[1:] if len(s) > 1 and s[1:2].islower() else s


def new_title(fn, raw):
    """raw = titeln som den står i HTML (entiteter kvar). Returnerar ny titel eller None."""
    if HUB.get(fn):
        return HUB[fn] if raw != HUB[fn] else None
    m = OLD.match(raw)
    if m:
        return f"{m['ort']} – {lcfirst(m['svc'])}: {m['tail']}"
    # «<Tjänst> <Ort> – <resten>» utan i/på: bara ortsidor, orten = filnamnets ortdel, inte GSC-overrides.
    m = NOPREP.match(raw)
    if not m or fn in overrides() or "-" not in fn[:-5]:
        return None
    slug = fn[:-5].split("-", 1)[1]
    pre, ort = m["pre"], None
    words = pre.split(" ")
    prefix = fn[:-5].split("-", 1)[0]
    for i in range(1, len(words)):
        cand = " ".join(words[i:])
        if cand[:1].isupper() and fold(cand).startswith(slug) and fold(" ".join(words[:i])) == prefix:
            ort, svc = cand, " ".join(words[:i])
            break
    if not ort:
        return None
    t = f"{ort} – {lcfirst(svc)}: {m['tail']}"
    # kolonet gör titeln 1 tecken längre: «gratis offert» → «gratis besök» (står på sidan), annars sista «, ROT» bort
    if len(html.unescape(t)) > TITLE_MAX:
        t = t.replace(", gratis offert", ", gratis besök") if t.endswith(", gratis offert") else re.sub(r", [^,]+$", "", t)
    return t


NOPREP = re.compile(r"^(?P<pre>[A-ZÅÄÖ][^–]*?) – (?P<tail>.+)$")


def fold(s):
    s = html.unescape(s).lower()
    for a, b in (("å", "a"), ("ä", "a"), ("ö", "o"), ("é", "e"), (" ", "-")):
        s = s.replace(a, b)
    return s


_OV = None


def overrides():
    global _OV
    if _OV is None:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        from seo_overrides import OVERRIDES
        _OV = set(OVERRIDES)
    return _OV


def main(check=False):
    changed, todo = [], []
    for fp in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
        fn = os.path.basename(fp)
        s = open(fp, encoding="utf-8").read()
        tm = re.search(r"<title>(.*?)</title>", s, re.S)
        if not tm:
            continue
        old = tm.group(1)
        new = new_title(fn, old)
        if not new:
            continue
        if len(html.unescape(new)) > TITLE_MAX and len(html.unescape(new)) >= len(html.unescape(old)):
            print(f"  ! {fn}: {len(html.unescape(new))} tecken – lämnas", file=sys.stderr)
            continue
        if check:
            todo.append(fn)
            continue
        s = s.replace(f"<title>{old}</title>", f"<title>{new}</title>", 1)
        s = s.replace(f'<meta property="og:title" content="{old}"', f'<meta property="og:title" content="{new}"', 1)
        open(fp, "w", encoding="utf-8").write(s)
        changed.append((fn, html.unescape(old), html.unescape(new)))
    if check:
        print(f"title_ort_forst: {len(todo)} sidor med gammal form")
        return 1 if todo else 0
    print(f"title_ort_forst: {len(changed)} titlar med orten först")
    if "-v" in sys.argv:
        for fn, o, n in changed:
            print(f"  {fn}: {o}  →  {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))

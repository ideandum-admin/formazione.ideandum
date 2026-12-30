#!/usr/bin/env python3
"""
Genera la landing di una tappa di "Ideandum on Tour" (incontri dal vivo).

Uso:
    python3 scripts/genera_on_tour.py data/on-tour/<tappa>.json

Le prenotazioni si aprono SOLO quando la scheda contiene tutti i campi
data (AAAA-MM-GG), ora (HH:MM), sede, event_id e webhook_url. Finché ne manca
uno la pagina mostra "Prenotazioni in apertura", senza modulo, e resta noindex.

Non usare il webhook unico dei webinar: manda agli iscritti il link Zoom.
"""
import datetime
import html
import json
import re
import sys
from pathlib import Path

from genera_landing import MESI, ROOT, WEBHOOK_UNICO, paragrafi, testo

GIORNI = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
CHIUSO = """      <div class="f-closed">
        <p><b>Le prenotazioni aprono a breve.</b></p>
        <p>Stiamo definendo gli ultimi dettagli dell'incontro. Per informazioni puoi chiamarci al numero verde.</p>
        <a class="btn-submit" href="tel:800684485"><i class="fas fa-phone-alt"></i> 800 684485</a>
      </div>
"""


def genera(p: Path) -> Path:
    d = json.loads(p.read_text(encoding="utf-8"))
    if not re.fullmatch(r"[a-z0-9-]+", d["slug"]):
        sys.exit("Slug non valido.")
    if d["webhook_url"] == WEBHOOK_UNICO:
        sys.exit("Il webhook unico dei webinar manda il link Zoom: serve un webhook dedicato.")
    if d["webhook_url"] and not d["webhook_url"].startswith("https://hooks.zapier.com/"):
        sys.exit("webhook_url non valido.")
    aperte = all(d.get(c) for c in ("data", "ora", "sede", "event_id", "webhook_url"))

    e = html.escape
    quando, quando_card = d["periodo"], f'{d["periodo"]}, data e orario in arrivo'
    if d.get("data"):
        g = datetime.date.fromisoformat(d["data"])
        quando = f"{g.day} {MESI[g.month - 1]}"
        quando_card = f"{GIORNI[g.weekday()]} {g.day} {MESI[g.month - 1].lower()} {g.year}"
        if d.get("ora"):
            quando += f' ore {d["ora"]}'
            quando_card += (f', dalle {d["ora"]} alle {d["ora_fine"]}' if d.get("ora_fine") else f', ore {d["ora"]}')
        else:
            quando_card += ', orario in arrivo'
    dove = d.get("sede") or f'{d["citta"]}, sede in arrivo'

    schede = "\n".join(
        f'      <article class="rel">\n        <img src="{e(r["foto"])}" alt="{e(r["nome"])}">\n'
        f'        <div><h3>{e(r["nome"])}</h3><p class="ruolo">{e(r["ruolo"])}</p><p>{testo(r["bio"])}</p></div>\n'
        "      </article>" for r in d["relatori"])
    leve = "\n".join(f'      <li>{testo(x)}</li>' for x in d["leve"])
    benefici = "\n".join(
        f'      <li><h3>{testo(a["titolo"])}</h3><p>{testo(a["descrizione"])}</p></li>' for a in d["benefici"])
    programma = "\n".join(
        f'      <li><time>{e(a["ora"])}</time><div><h3>{testo(a["titolo"])}</h3><p>{testo(a["descrizione"])}</p></div></li>'
        for a in d["programma"])

    valori = {
        "ROBOTS": "" if aperte else '<meta name="robots" content="noindex">',
        "TITOLO_PAGINA": e(d["titolo_pagina"]), "META_DESCRIPTION": e(d["meta_description"]),
        "CITTA": e(d["citta"]), "LUOGO": e(d.get("luogo") or "a " + d["citta"]), "QUANDO": e(quando), "QUANDO_CARD": e(quando_card), "DOVE": e(dove),
        "TITOLO": testo(d["titolo"]), "SOTTOTITOLO": testo(d["sottotitolo"]),
        "TITOLO_BARRA": e(d["titolo"].replace("**", "")),
        "POSTI": e(d.get("posti") or "Ingresso gratuito, posti limitati"),
        "CON": e(" e ".join(r["nome"] for r in d["relatori"])), "RELATORI_SCHEDE": schede,
        "TITOLO_LEVE": testo(d["titolo_leve"]), "LEVE": leve, "CHIUSURA_LEVE": testo(d["chiusura_leve"]),
        "TITOLO_TESTO": testo(d["titolo_testo"]), "TESTO": paragrafi(d["testo"]),
        "TITOLO_BENEFICI": testo(d["titolo_benefici"]), "BENEFICI": benefici, "PROGRAMMA": programma,
        "CHIUSO": "" if aperte else CHIUSO, "FORM_HIDDEN": "" if aperte else " hidden",
        "WEBHOOK_URL": d["webhook_url"].replace("'", "") if aperte else "",
        "EVENT_ID": d["event_id"].replace("'", "’"),
    }
    out = (ROOT / "_template" / "on-tour.html").read_text(encoding="utf-8")
    for k, v in valori.items():
        out = out.replace("{{" + k + "}}", v)
    rimasti = re.findall(r"\{\{\w+\}\}", out)
    if rimasti:
        sys.exit(f"Segnaposto non sostituiti: {rimasti}")
    dest = ROOT / d["slug"] / "index.html"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    return dest


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(f"Landing generata: {genera(Path(sys.argv[1]))}")

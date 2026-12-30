# formazione.ideandum.com

Sito statico delle landing webinar di Ideandum.

## Struttura

```
_assets/            font, immagini, css e tracking.js condivisi (online)
_template/          modello della landing con segnaposto {{...}} (non online)
data/webinar/       una scheda JSON per ogni webinar (non online)
data/esempi/        schede di esempio (non online)
scripts/            generatore delle landing (non online)
<slug>/index.html   landing generate (online su formazione.ideandum.com/<slug>/)
.github/workflows/  pubblicazione automatica via FTP a ogni push su main
```

## Nuovo webinar

1. Creare `data/webinar/<slug>.json` (vedi `data/esempi/pazienti-web.json`).
2. `python3 scripts/genera_landing.py data/webinar/<slug>.json`
3. Commit e push su `main` → la pagina va online su `formazione.ideandum.com/<slug>/`.

Nei testi della scheda si può usare `**grassetto**`.

Ogni landing invia al webhook Zapier, oltre ai dati del form, `event_id` e `consenso_newsletter`.

**Webhook unico** per tutti i nuovi webinar: `https://hooks.zapier.com/hooks/catch/2042357/41itfwa/` (Zap "Webinar – Zap unico").
Lo Zap cerca `event_id` nel foglio **WEBINAR AUTOMAZIONE** del file "2026 - BDU" e ne prende titolo, data, ora, link Zoom e gruppo MailerLite.

Istruzioni per il primo setup: vedi `ISTRUZIONI-WEBMASTER.md`.

## Analisi del potenziale dello studio

- Tool: `analisi-potenziale/index.html` → `formazione.ideandum.com/analisi-potenziale/`
- Pagina grazie: `grazie-analisi-potenziale/index.html` → `formazione.ideandum.com/grazie-analisi-potenziale/`
- Il form invia al webhook `https://hooks.zapier.com/hooks/catch/2042357/454t4o7/` (Zap classico; il vecchio Workflow beta "Analisi potenziale studio – contatti" è spento), che salva il contatto nel foglio "Analisi potenziale studio – Contatti" (`14t30yguMlco6a9OSbG_R9Mb8jicXwoOQ1TJBWeQLTSs`) e lo iscrive al gruppo MailerLite "Analisi potenziale studio" (`203941933757761142`).
- Benchmark del calcolo (250.000 € per riunito, pesi delle aree) in cima allo script della pagina.

## Ideandum on Tour (incontri dal vivo)

- Scheda: `data/on-tour/<tappa>.json` · modello: `_template/on-tour.html` · generatore: `python3 scripts/genera_on_tour.py data/on-tour/<tappa>.json`
- Le prenotazioni si aprono solo quando la scheda contiene `data`, `ora`, `sede`, `event_id` e `webhook_url`. Fino ad allora la pagina mostra "Le prenotazioni aprono a breve" ed è noindex.
- **Non usare il webhook unico dei webinar**: lo Zap manda il link Zoom. Serve un webhook dedicato agli incontri dal vivo.
- La landing è costruita sul titolo ufficiale dell'evento (Greta, 30/12/2026). "Ci sono cose che è bello aprire insieme" resta la frase del pieghevole. Blocchi nella scheda: `leve`, `testo`, `benefici`, `programma`, `relatori`.

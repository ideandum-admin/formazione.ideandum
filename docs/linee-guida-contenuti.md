# Linee guida contenuti – Webinar Ideandum (formazione.ideandum.com)

Regole raccolte dalle conversazioni del progetto. Valgono per landing, annunci Meta, newsletter, WhatsApp, video e YouTube.
Pubblico: titolari di studio dentistico e il loro team. Non sono esperti di marketing.

**Precedenza:** queste linee guida sono la fonte aggiornata. Se una skill (prepara, avvia o chiudi webinar) dice una cosa diversa, vale quello che c'è scritto qui. Le regole nuove si aggiungono qui, non nelle skill.

## 1. Tono di voce Ideandum (vincolante)

- **Diretto e concreto, ma ottimista.** Non allarma, non predica, non si mette sopra il lettore.
- **Da pari a pari**: come qualcuno che conosce dall'interno i problemi del dentista imprenditore e li racconta senza fronzoli.
- **Lunghezza media, niente fuffa**: ogni frase deve guadagnarsi il posto. Le prime versioni lunghe vengono sempre tagliate, quindi parti già asciutto.
- **Intro originale e ad effetto**: una domanda, un'immagine concreta, un'osservazione inaspettata. Mai "nel mondo di oggi", "come tutti sappiamo".
- **Sempre "intelligenza artificiale"**, per esteso, in tutti i testi (landing, annunci, grafiche, newsletter, WhatsApp): mai "AI" né "IA" (Luigi, 30/11/2026). I nomi dei prodotti, come ChatGPT, restano.
- **Linguaggio semplice, sempre**, soprattutto sul web marketing: zero termini tecnici (SEO, algoritmo, funnel, "post", "contenuti" vanno spiegati o evitati). Un concetto difficile si spiega con una conseguenza pratica che il dentista riconosce. Quando serve, "più terra terra".
- **Leve aspirazionali**: crescita, riconoscimento, studio che funziona. Mai far sembrare lo studio in difficoltà o disperato (bocciati: "lavori bene ma…", "sembri disperato", "stai intercettando quelli sbagliati").
- **Rivolgersi sempre al dentista / titolare**, così si sente chiamato in causa. Negli annunci il riferimento ai dentisti deve essere chiaro, ma il testo **non deve iniziare con la parola "Dentista"**.
- **Struttura tipo**: 1) intro che aggancia → 2) sviluppo concreto, con esempi o dati → 3) la buona notizia / cambio di prospettiva → 4) CTA chiara.

### Da evitare
- Tono da insegnante o da guru.
- Liste numerate tipo "3 cose che devi sapere".
- Promesse miracolose, copywriting aggressivo, urgenza artificiale.
- Far sentire il lettore ignorante o in ritardo, o accusarlo.
- Elenchi "se ti riconosci in queste situazioni".
- Dati inventati: usare solo quelli dichiarati (es. "13 anni", "centinaia di studi") o forniti da Luigi. Se la landing contiene dati incoerenti, segnalarlo invece di scegliere.

## 2. Modo di lavorare con Luigi

- **Concept prima del copy**: proporre opzioni (titoli, angoli, concept video) e scrivere solo dopo la scelta.
- Proporre **più opzioni con angolazioni diverse** (es. dato reale, domanda diretta, beneficio, curiosità), indicando quale testerei per prima e perché.
- Luigi corregge in modo puntuale (riordini, tagli, singole frasi): applicare solo quelle modifiche, senza riscrivere tutto.
- Spesso fornisce un esempio di riferimento: va applicato in modo coerente.
- Prima del codice vuole **vedere il testo**.

## 3. Landing webinar

- Nessuna scritta "Registrazione non disponibile" nelle landing (Luigi, 20/11/2026).
- Struttura fissa: badge data/ora "In diretta ONLINE" → titolo → sottotitolo → relatori con foto → testo descrittivo (2–3 paragrafi) → "Di cosa parleremo nel webinar" (3–4 argomenti, titolo + descrizione) → info (circa 60 minuti, online, link dopo l'iscrizione) → form → "Non puoi perderla se" (3 motivi brevi) → chi è Ideandum → Parlano di noi → footer.
- Titoli lunghi e parlati vanno bene ("Se i pazienti dal web ti chiedono solo 'Quanto costa?'…"); sottotitolo che spiega cosa si porta a casa.
- Contestualizzare il tema nel periodo dell'anno quando ha senso (es. settembre = ripartenza, preventivi rimandati).
- "Non puoi perderla se": frasi brevi, in positivo.
- **Campo "Ruolo" del modulo**: tra le opzioni deve esserci sempre **"Clinic Manager"** (Greta, 29/12/2026), subito dopo "Odontoiatra Titolare di Studio". È nei modelli `_template/index.html`, `on-tour.html` e `piattaforma.html`, quindi entra da solo in ogni nuova pagina generata (dal 29/12/2026 è anche in tutte le landing già online): non toglierlo e, se una landing viene fatta a mano o da un altro modello, aggiungilo.
- Aspetti tecnici: vedi README del repository (GTM e Pixel inline, webhook unico, `event_id`, `consenso_newsletter`, redirect a /grazie-webinar/).

## 4. Annunci Meta

- Testo breve e diretto; se Luigi dice "non mi piace", di solito vuole **più diretto, più concreto, più corto**.
- Schema: domanda o immagine concreta → 1–2 frasi di sviluppo → data e ora del webinar con chi lo tiene → 🦷 → "👉 Iscriviti gratis, posti limitati".
- Il riferimento ai dentisti si vede subito, ma il testo non inizia con "Dentista".
- Per campagne in calo: proporre 2 angoli diversi da testare in parallelo.

### Impostazione annunci per ogni webinar
- **3 angoli diversi** per webinar (es. problema concreto, beneficio, curiosità/dato), sempre.
- **L'angolo A usa sempre il titolo esatto del webinar** (titolo della landing) come titolo in grafica; B e C restano angolazioni diverse (deciso da Luigi l'11/11/2026).
- **Testi diversi per gruppo**: Freddo più introduttivo (chi non ci conosce: contesto, chi siamo in mezza riga), Caldo più diretto (chi ci conosce già: data, tema, iscriviti).
- Totale: 3 annunci nel Freddo + 3 nel Caldo, tutti in bozza.
- **Pubblicazione** (Greta, 3/12/2026): il gruppo di inserzioni del webinar si pubblica **in pausa**, gli annunci al suo interno **attivi** (non in pausa). Per far partire la campagna basta accendere il gruppo.

### Struttura della campagna e budget (dal 20/11/2026)
- Campagna **"Webinar - 2026"** (ID 52607304109722), con budget sui gruppi (non sulla campagna).
- **Un gruppo per ogni webinar** ("Webinar AAAA.MM.GG – <Nome breve>") con **budget fisso di 20 €/giorno** e **nessun limite**: niente spesa minima né tetto di spesa (decisione di Luigi del 20/11/2026). Si copia dal gruppo del webinar precedente: pubblico = interessi dentisti **+ chi ci conosce** (interazioni pagina FB e IG, visualizzazioni video, lista MailerLite, iscritti webinar 180 gg), esclusi gli iscritti degli ultimi 7 giorni; ottimizzazione su conversioni, evento pixel "Webinar"; Advantage+ pubblico e posizionamenti attivi. Obiettivo: iscritti a basso costo (riferimento 5–10 €).
- Il giorno prima di ogni webinar (12:30) l'attività programmata mette in pausa il suo gruppo.
- Gruppo "Webinar – Nuovo pubblico" (52602074974122): non si tocca a ogni avvio; eventuali annunci lì solo su richiesta di Luigi.
- Storico: dal 21/10/2026 si usava la campagna CBO "Webinar - 2026 - Budget per webinar (CBO)" (52600961859122, 80 €/giorno) con spese minime per gruppo; superata (il gruppo del webinar del 1/12 era già nella campagna "Webinar - 2026"; regola formalizzata il 20/11/2026). Perché il pubblico misto: con il pubblico "freddo" che escludeva chi ci conosce (15–21/10) il costo per iscritto era salito a 19–28 €, contro i 5–7 € dei gruppi con pubblico misto.

### Carosello "Prossimi Eventi Gratuiti" sul sito (ideandum.com/marketing-odontoiatria/#eventi)
- Il carosello è un widget HTML di Elementor (codice in `eventi-sito/widget-elementor.html`, incollato una volta da Luigi) che legge `https://formazione.ideandum.com/eventi-sito/prossimi-webinar.js`. Non si modifica più Elementor a ogni webinar.
- A ogni nuovo webinar: esportare da Canva la grafica quadrata **a sfondo bianco (modello Chiaro)** del webinar, salvarla 800×800 webp in `_assets/img/eventi/<slug>.webp`, aggiungere l'evento in `data/eventi-sito.json`, lanciare `python3 scripts/genera_eventi_sito.py`, commit e push. Per il sito si usa sempre la grafica con sfondo bianco (modello Chiaro), **mai quella rosa** né altre a sfondo colorato, qualunque sia l'angolo a cui appartiene (regola di Greta, 10/12/2026).
- Ogni immagine porta alla landing con UTM `utm_source=sito-ideandum&utm_medium=sito&utm_campaign=carosello&utm_content=carosello-prossimi-eventi` (aggiunti dallo script).
- Gli eventi spariscono da soli dal carosello il giorno dopo la data e passano al carosello "Eventi Passati" (widget `eventi-sito/widget-eventi-passati.html`, click verso /piattaforma/ con `utm_content=carosello-eventi-passati`). Anteprima: https://formazione.ideandum.com/eventi-sito/anteprima.html
- La pagina https://formazione.ideandum.com/eventi-passati/ si genera da `data/eventi-passati.json` con `python3 scripts/genera_eventi_passati.py` (non modificare a mano `eventi-passati/index.html`).

### Parametri UTM (aggiornati il 12/11/2026)
Solo i cinque parametri classici, che Luigi può scrivere anche a mano ovunque. Il link resta la landing pulita; negli annunci Meta i parametri vanno nel campo "Parametri URL" della creatività (`url_tags`).

| Parametro | Valore | Esempio |
|---|---|---|
| utm_source | piattaforma; negli annunci Meta la compila Meta: `{{site_source_name}}` | fb, ig (annunci) · instagram, facebook, linkedin (organico) · newsletter · whatsapp |
| utm_medium | `paid` per tutti gli annunci a pagamento, `organic` per i post social organici | `paid`, `organic`, `email` (newsletter), `community` (WhatsApp), `partner` |
| utm_campaign | slug del webinar, uguale in tutti i canali | `passaggio-generazionale` |
| utm_content | negli annunci: **pubblico-formato-descrizione**, minuscole e trattini; nei post organici: tipo-descrizione | `remarketing-immagine-angolo-a`, `freddo-immagine-angolo-a`, `remarketing-video-franco-pensieroso` · `storia-promemoria` |
| utm_term | solo negli annunci: posizionamento, compilato da Meta: `{{placement}}` | Facebook_Mobile_Feed, Instagram_Stories… |

- Pubblico in `utm_content`: `remarketing` nei gruppi per webinar, `freddo` nel gruppo "Webinar – Nuovo pubblico".
- Stringa tipo per un annuncio: `utm_source={{site_source_name}}&utm_medium=paid&utm_campaign=<slug>&utm_content=remarketing-immagine-angolo-a&utm_term={{placement}}` (decisa da Luigi il 12/11/2026).
- Post organico scritto a mano: `utm_source=instagram&utm_medium=organic&utm_campaign=<slug>&utm_content=storia-promemoria`.
- Lo stesso annuncio in due gruppi cambia solo il pubblico all'inizio di `utm_content`.
- Annunci creati prima del 12/11/2026: `utm_medium` = `remarketing` o `freddo` (fino all'11/11 anche `utm_campaign` = formato). Il report li legge ancora.

### Attività programmate (dall'11/11/2026)
Decisione di Luigi: tutto ciò che va fatto a una data precisa (tranne le newsletter, che programma lui in MailerLite) si fa con attività programmate di Claude (barra laterale "Scheduled" → "New task" → "Create with Claude"). Le tre attività girano ogni giorno e valgono per tutti i webinar, quindi non vanno ricreate a ogni avvio. Servono collegati: Meta Ads, Zapier (Google Sheets) e la pagina schede.

1. **Pausa annunci webinar — ogni giorno alle 12:30.** Legge la tabella WEBINAR AUTOMAZIONE (file "2026 - BDU", foglio WEBINAR AUTOMAZIONE); se c'è un webinar con data di domani e stato "attivo", in Meta Ads (account 113096912423590) mette in pausa il gruppo di inserzioni e gli annunci il cui nome inizia con "Webinar AAAA.MM.GG" di quel webinar, verifica che risultino in pausa e manda un riepilogo a Luigi. Se non ci sono webinar il giorno dopo, non fa nulla.
2. **Controllo tracciamento — ogni giorno alle 9.** Per ogni webinar avviato 2 giorni prima (campo `avviato_il` nella pagina schede) controlla in IDEHUB (RAW_CONTACTS) che le iscrizioni con quell'event_id abbiano l'URL della landing con le UTM nella colonna UTM (AB) o, se vuota, in Note; se mancano, avvisa subito Luigi spiegando cosa manca.
3. **Chiusura webinar — ogni giorno alle 10.** Considera solo i webinar in WEBINAR AUTOMAZIONE con data di ieri o dei 3 giorni precedenti e stato diverso da "concluso" (mai quelli più vecchi, che possono essere stati chiusi a mano senza aggiornare lo stato); per ognuno esegue la chiusura (skill chiudi-webinar-ideandum): se la registrazione Zoom non è ancora pronta si ferma e riprova il giorno dopo; se il video è già su YouTube ma mancano i capitoli, aggiunge i capitoli. Manda a Luigi il link YouTube appena c'è.

Nell'avvio di un webinar quindi non si programma più niente a mano: basta che l'event_id, la data e lo stato "attivo" siano in tabella e che `avviato_il` sia nella scheda.

### Mail agli iscritti (dal 3/11/2026)
Chi si iscrive dalla landing entra nel gruppo MailerLite del webinar (consenso obbligatorio nel modulo) e riceve, oltre al WhatsApp:

| Mail | Quando | Come |
|---|---|---|
| Conferma con link | subito | automazione MailerLite unica, con i campi webinar_titolo, webinar_data, webinar_ora, webinar_link scritti dallo Zap |
| Promemoria | 2 giorni prima, ore 9 | campagna al gruppo del webinar |
| Promemoria | giorno prima, ore 9 | campagna al gruppo del webinar |
| Avviso | giorno stesso, ore 11 | campagna al gruppo del webinar |

- Stile "mail personale" come le newsletter, firma Armida, un solo link: il link Zoom di iscrizione (colonna E della tabella, uguale per tutti).
- Le bozze dei promemoria le crea Claude all'avvio del webinar; la programmazione la fa Luigi.
- Perché campagne a data fissa e non un'automazione con ritardi: tempi esatti e nessun errore per chi è iscritto a più webinar.

### Grafiche (Canva)
- Le grafiche si fanno **in Canva**, partendo dai design esistenti: mai ricrearle da zero fuori da Canva.
- Ogni webinar ha un design "Webinar - AAAA.MM.GG - <Nome>" (anteprima sito, post, storia, copertina YouTube, creatività). Per gli annunci si crea una copia "Webinar - AAAA.MM.GG - <Nome> - ADS" con le pagine quadrato + storia, una coppia per angolo.
- **Copertina YouTube**: dall'11/11/2026 si crea come ultima pagina (1280×720) dello stesso design "– ADS" delle grafiche (decisione di Luigi), partendo dalla copertina del webinar precedente (la prima è DAHZN2FONXc, GAIA 24/11/2026). Testo grande bianco = titolo della landing, riga sotto = nome breve o tema del webinar. Luigi la controlla insieme alle grafiche prima dell'"ok grafiche"; il link va nella scheda (`youtube_cover_link`) e dopo il webinar diventa la miniatura del video su YouTube.
- Se il design del webinar non esiste, si duplica quello del webinar precedente più simile (stesso stile, relatori simili) e si aggiornano testi, data e foto.
- **Stile chiaro** (il più usato): sfondo bianco con fascia diagonale grigia #E9E9E9, relatore scontornato a destra/in basso, titolo nero corsivo con parole chiave in grassetto, sottotitolo con parole chiave in grassetto, etichetta nera della data "10 NOVEMBRE | 13.00" (testo bianco), simbolo onde + "FREE WEBINAR per dentisti", logo ideandum.
- **Stile sfumato**: sfondo con aura viola/rosa/blu, relatori in bicromia, testo bianco grande, stessa etichetta nera per la data.
- Kit del brand in Canva: "Ideandum". Documento di riferimento: "IDEANDUM ITALIA - BRAND GUIDELINES".
- La generazione automatica di design di Canva (con kit del brand) è stata provata e scartata: font fuori brand, immagini stock, dati inventati. Non usarla.

### Modelli per le creatività (Canva "Template Campagne Ideandum", DAHYLLZt2rA)
Preparati da Luigi. Ogni angolo A/B/C di un webinar usa un modello **diverso**; tra un webinar e il successivo cambia l'abbinamento angolo→modello.
| Modello | Pagine | Stile |
|---|---|---|
| Aura | 1 quadrato, 2 storia | sfondo sfumato viola/rosa/blu, titolo bianco con parole chiave nere su riquadri bianchi, "WEBINAR ONLINE · data", pulsante ISCRIVITI con mano, relatore scontornato |
| Chiaro | 3 quadrato, 4 storia | bianco con diagonale grigia, titolo nero corsivo, sottotitolo, etichetta nera data, FREE WEBINAR per dentisti |
| Rosa | 5 quadrato, 6 storia | fondo rosa pieno #E42980, relatore in bicromia, testo bianco allineato a destra, data/ora/online in condensato |
| Live | 8 quadrato (7 è 4:5, non usato) | fondo scuro con anello luminoso, "•LIVE WEBINAR", titolo maiuscolo, nomi relatori in rosa, data e "su Piattaforma zoom" |
- Nel modello Aura i riquadri bianchi dietro le parole chiave sono forme separate: quando cambia il titolo vanno spostati e ridimensionati sulle nuove parole chiave (controllare l'anteprima).
- Le modifiche si fanno sempre su una copia, mai sul file dei modelli.

### Foto dei relatori
- Archivio: design Canva "Foto team - risorse umane" (DAF_TrHtOgY), foto già scontornate e divise per persona (nomi aggiunti da Luigi). Greta Portinari per ora non c'è.
- Armida Parigi, Franco Valerio e Chiara sono relatori frequenti: **mai la stessa foto del webinar precedente**, e se possibile foto diverse tra gli angoli A, B, C dello stesso webinar. Preferire mezzo busto, sguardo in camera.
- Le foto usate per ogni webinar si annotano nel file `docs/archivio-relatori.md` (relatore, foto, webinar).

## 5. Newsletter (MailerLite): mail personale di Armida

Obiettivo: la newsletter deve sembrare una mail scritta a mano da una persona, non da un'agenzia (finisce più facilmente nella scheda Principale di Gmail e invoglia a rispondere), ma deve far capire **subito** che è l'invito a un webinar.

- **Un solo invio per webinar** (decisione di Greta del 14/12/2026): la Newsletter 1, l'invito, con **un solo oggetto, niente test A/B** (dal 30/11/2026 non si può più fare, decisione di Luigi). La Newsletter 2 (promemoria 2 giorni prima) non si fa più, perché non portava abbastanza iscritti. Restano i 3 promemoria agli iscritti (sezione "Mail agli iscritti"), che sono un'altra cosa. Data consigliata: circa 2 settimane prima del webinar, senza accavallarsi con l'invito del webinar precedente.
- **Chi scrive**: Armida Parigi, in prima persona, anche quando i relatori sono altri ("Ne parlo insieme a…" se è relatrice; "Ne parla <relatore>…" se non lo è). Mittente "Armida Parigi – Ideandum", firma "A presto," + "Armida". Se Luigi indica un altro firmatario, usa quello.
- **Apertura = invito, subito**: dopo "Ciao," una riga breve che invita, poi una riga in grassetto su un paragrafo a sé: `**WEBINAR · <titolo della landing> · <giorno della settimana> <giorno> <mese> alle <ora>, online**`. WEBINAR in maiuscolo è voluto.
  - Newsletter 1: la riga d'apertura **cambia a ogni webinar**, legata al tema, con tono empatico e rassicurante (es. approvato: "affidare a un figlio lo studio che hai costruito è una delle scelte più belle e più delicate che ci siano, e ne parliamo in un webinar:"). Proponi 2-3 alternative se non è chiaro quale usare.
- **Corpo della Newsletter 1** (circa 120-180 parole): con chi e di cosa si parla (per un relatore esterno mezza frase presa **solo** dalla landing; Chiara Tessarotto = "la mia collega"); poi esperienza e beneficio concreto, con tono empatico e rassicurante (si può dire che "abbiamo accompagnato centinaia di studi"); chiusura "Dura un'ora, è gratuito e il link arriva su WhatsApp: [puoi iscriverti qui]." In grassetto 2-3 passaggi chiave brevi, oltre alla riga WEBINAR.
- **Da non fare nel corpo**: elenchi di situazioni-tipo ("il paziente che…, il figlio che…, il titolare che…"), numeri e percentuali che suonano come gergo da consulente, frasi astratte. Luigi li ha tolti più volte.
- **P.S. dopo la firma**: la richiesta di risposta, mirata a chi ha un interesse reale (es. "P.S. Se nel tuo studio il passaggio è già cominciato, o ci state pensando, rispondimi con la tua domanda: la porto al webinar.").
- **Oggetti**: frasi normali, senza emoji né maiuscole. Newsletter 1: un solo oggetto (nessun test A/B dal 30/11/2026); in revisione si possono proporre a Luigi 2 alternative dalle angolazioni davvero diverse (es. domanda personale al titolare "Chi prenderà il tuo posto in studio?", situazione concreta "Lo studio passa al figlio: come prepararlo"), indicando quale preferisci e perché. L'oggetto **richiama sempre il tema del webinar** (Luigi, 30/11/2026).
- **Anteprima (preheader)**: data, ora e relatore, es. "Martedì 1 dicembre alle 13, online, con Chiara Tessarotto."
- **Vietato**: emoji, altre parole in maiuscolo, "posti limitati" e ogni urgenza, pulsanti, immagini, liste, più di un link oltre a quello per annullare l'iscrizione.
- **Revisione con Luigi**: mostragli sempre la mail **completa** come arriverà (oggetti, anteprima, mittente, testo con "Ciao,", firma e P.S.), mai solo i pezzi cambiati.
- Impaginazione HTML e invio: vedi `docs/procedura-webinar.md`.

## 6. WhatsApp alla community

- Struttura: saluto (intro **sempre diversa**, la community si annoia) → data e relatori → aggancio problema/beneficio → dettagli pratici (gratuito, online, posti limitati, registrazione non disponibile) → link → chiusura.
- Molte emoji, tono **caldo e intimo, poco promozionale** (è WhatsApp, non una campagna): niente spunte a elenco né domande che mettono pressione.
- La mini descrizione deve invogliare, mai generica.
- Se il messaggio lo invia un partner, riscriverlo in prima persona plurale neutra, senza riferimenti alla community Ideandum.

## 7. Video, Reel e Storie

- Prima i concept (5–6 opzioni), poi lo script del concept scelto.
- Autenticità prima della perfezione: video brevi parlati in camera (15–20 s) da Luigi o colleghi, seguiti da sondaggio o approfondimento. Bocciati i calendari editoriali strutturati e le storie promozionali.
- Ironia e situazioni da studio funzionano (es. "2 Cuori e un Riunito", il meteorologo delle finanze). I titoli dei video devono richiamare il mondo dentale.
- Niente paura legata a scadenze precise (es. "a novembre arrivano le tasse"): meglio scadenze generiche.
- Per i Reel: colpo di scena entro 8–10 secondi, CTA in una frase più overlay "Iscriviti gratis 👆".

## 8. YouTube (registrazioni)

- Titolo breve, pratico, diretto, ottimista.
- Descrizione: intro → ⏱️ COSA TROVI IN QUESTO VIDEO → 🦷 A CHI È RIVOLTO → 🔗 RISORSE UTILI (sempre "🌐 Ideandum (marketing per studi dentistici): https://www.ideandum.com" più eventuali partner) → ⏱️ CAPITOLI con timestamp (dal file SRT dei sottotitoli automatici di YouTube, pronti qualche ora dopo il caricamento: i capitoli si aggiungono alla descrizione in un secondo momento) → hashtag di settore.
- File SRT da rinominare prima del caricamento per evitare confusione.
- Caricamento sempre **non in elenco** (unlisted), categoria Istruzione (27), lingua italiano, miniatura = design Canva "Webinar - AAAA.MM.GG - <Nome> - YouTube". Tag fissi del canale: marketing odontoiatrico, web marketing, marketing, pubblicità, advertising, marketing per dentisti, marketing studi odontoiatrici, apertura studio dentistico, ideanum, consulenza marketing dentista (più 2-4 tag sul tema).
- Dopo il caricamento il video va: nella piattaforma (`data/piattaforma-video.json`, in alto) e nel foglio "2026 - BDU" › WEBINAR YOUTUBE, con una riga subito sotto l'ultimo webinar (prima delle righe vuote e della sezione INTERVISTE): A vuota, B macro tema, C titolo, D link `https://youtu.be/<id>`, E data GG/MM/AAAA.
- Procedura completa del giorno dopo il webinar: skill chiudi-webinar-ideandum (registrazione Zoom → YouTube non in elenco con copertina → link a Luigi → piattaforma → foglio WEBINAR YOUTUBE → landing in /eventi-passati/<slug>/ → capitoli; nessuna mail di ringraziamento).

## 9. CTA per tipo di contenuto (social Ideandum)

- Case history, Il dato, Video socio → call gratuita di 15 minuti.
- Protocolli, KPI, 5 Elementi → pagina Masterclass "Generare Valore".
- Testimonianza → portfolio del sito.
- Contenuti operativi → piattaforma gratuita formazione.ideandum.com/piattaforma ("Lo trovi tutto sulla nostra piattaforma gratuita → link").
- Webinar → "Iscriviti gratis, posti limitati".

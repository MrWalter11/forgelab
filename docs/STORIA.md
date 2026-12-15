# Forge Lab · STORIA

Storia del marchio, del sito e dell'Instagram, dalla nascita al 15 dicembre 2026. Fonti: la chat «SimForge» (nascita del marchio, 2/12), la chat di gestione Forge Lab (dal 2/12), la sessione «bozze settimanali» del 10/12 (via `social/log.md` e i commit), `social/log.md`.

Indice
1. Regole di lavoro
2. Nascita del marchio (2/12)
3. Sito e dominio
4. Instagram e Meta Business Suite
5. Primi 9 post e calendario
6. Foto ad alta risoluzione e motore di SimForge
7. Reel: modelli e versioni
8. Primo mese e programmazione (3/12)
9. Hashtag, Reel non programmabili, promemoria
10. Risultati e cambi di strategia (4–12/12)
11. Sunlit Noir, Roma e il passaggio alle riprese vere
12. Errori e correzioni
13. Idee ferme e sospesi
14. Progetto Claude e documentazione

## 1. Regole di lavoro
- Walter parla italiano; contenuti social in inglese con una riga in italiano.
- Niente esce senza il suo ok esplicito. Foto sempre sue.
- Commit solo a nome MrWalter11 <MrWalter11@users.noreply.github.com>, senza Co-Authored-By/Claude-Session.
- Mai modificare il codice di Forge Studio né di SimForge Desktop.
- Livello di impegno: medio di default; a fine risposta dire se serve alto (Walter decide).
- Promemoria ed eventi solo su Google Calendar (calendario waltershot@gmail.com, raggiungibile solo quando scrive dall'app Claude del telefono).

## 2. Nascita del marchio (2/12)
Nella chat «SimForge»: nome Forge Lab, sottotitolo "Film-inspired tools for photographers", logo A2 (anello arancione #F4A00C, esagono-diaframma #D97706, "FL" in Montserrat 800), colori #111111 / #F4A00C / #D97706 / #F2EDE4 / #9A9389, font Montserrat ExtraBold + Inter. @forgelab.app non disponibile su Instagram → scelto **@forgelab.tools**. Creata la skill `forge-lab-social`. "Fujifilm" solo nei contenuti su SimForge e ricette (marchio di terzi, uso descrittivo).

## 3. Sito e dominio
- Dominio **forgelab.tools** su Namecheap (2/12), 4 record A verso GitHub Pages (185.199.108–111.153), CNAME www → mrwalter11.github.io.
- All'inizio il dominio non risolveva (registrazione nuova) e poi il certificato non era pronto (ERR_CERT_COMMON_NAME_INVALID): si sono risolti da soli; HTTPS verificato, **Enforce HTTPS** attivato da Walter.
- Schede delle app completate su index.html: Forge Studio, Forge Carousel, ConnectMe ("ConnectMe by Forge Lab", solo Fujifilm, descrizione puramente descrittiva). Link del sito nella bio Instagram, titolo del link "Recipes & apps".

## 4. Instagram e Meta Business Suite
- Account Creator (non Azienda: libreria musicale completa nei Reel).
- Business Suite collegata. Dal browser integrato dell'app desktop di Claude **non si possono caricare file**: Walter aggiunge le immagini ("Add photo/video"), Claude scrive didascalia, data e ora e preme Schedule (mai Publish).
- Note pratiche: campo data mm/dd/yyyy; ora con spinbutton regolati con frecce; dopo Schedule la rotella può restare ferma anche se il post è salvato; controllo affidabile in Content → Scheduled; modifica: titolo → Post details → "…" → Edit post; per riscrivere la didascalia selezionare il box via JS e ribattere tutto.
- Walter ha installato l'app Meta Business Suite sul telefono (programmare, cancellare programmati).

## 5. Primi 9 post e calendario
- Prima idea: 3 post a settimana (lun ricetta, mer tip/app, ven foto). Regola fissa (2/12): anche i post foto hanno la slide prima/dopo.
- Caroselli 1080×1350: foto con ricetta, prima/dopo, scheda ricetta, slide marchio; tip in slide di testo.
- Griglia: Walter ama pulizia e precisione; schema a colonne Prima/dopo · Tip · Reel, allineata quando il numero di post è multiplo di 3. Copertine dei Reel in stile griglia (centro 3:4 = slide 1 dei post).
- Rimossi due contenuti con foto vecchie (Pietra Leccese, Neon Rain) su richiesta di Walter.

## 6. Foto ad alta risoluzione e motore di SimForge
- Le anteprime db_XXXX di SimForge sono 480×720: sfocate per le slide. Walter ha caricato **96 foto in 5 zip** (DSCF1663, DSCF2002, DSCF3673, DSCF3996, DSCF4544). Ritaglio identico all'anteprima con `match_crop.py` (cv2.matchTemplate > 0,99), rendering a 1600×2400.
- Ricette applicate con `renderRecipeOn` di SimForge (WebGL in Chrome headless con SwiftShader).

## 7. Reel: modelli e versioni
- Musica: mai nel file; si aggiunge dall'app Instagram (unica con tutta la libreria). Brani senza diritti solo se si vuole programmare da Business Suite.
- `reel.py` v1 (2/12): "Same photo. / One recipe.", scambi, tendina arancione, impostazioni, logo. Raw Asphalt e Tungsten Blues.
- `reel_summer.py`: Summer '74, 5 foto estive dagli zip, Nostalgic Neg. caldo.
- Tungsten Blues: foto DSCF2301 scartata ("non rende giustizia") → DSCF4286 (fontana del Nettuno), testo spostato per non coprire la statua.
- `reel_field.py` (8/12): Reel "SimForge sul campo" dalla registrazione schermo di Walter a San Pietro (ricetta Roma creata sul posto), 12 s su richiesta di Walter, foto ammorbidita (copertina A).
- `reel.py` v2 (8/12, `REEL_V2=1`): si parte dal DOPO al fotogramma 0, scambi ogni 7 fotogrammi, chiusura "Save this recipe.", ricetta completa in didascalia. Raw Asphalt e Tungsten Blues rifatti (9,6 s).
- `reel_split.py` (10/12, sessione del giovedì): Sunlit Noir v1, clip + 3 foto.
- `reel_split2.py` (12/12): Sunlit Noir v2 su indicazione di Walter: clip X-T5 (schermo reclinabile) in B&N → due foto orizzontali del vecchio (una da destra, una da sinistra) → donna → clip X100VI in B&N → silhouette (dal formato intero al taglio verticale) → scheda ricetta. Clip HDR iPhone convertiti in SDR e B&N; foto non toccate.

## 8. Primo mese e programmazione (3/12)
- Walter vuole partire subito con un Reel e pubblicare ogni 2 giorni nel primo mese (ciclo Reel → Tip → Prima/dopo), poi sabato Reel / lunedì Tip / mercoledì Prima/dopo dal 3/1/2027.
- I 9 post vecchi programmati sono stati cancellati da Business Suite e ricreati: 6 caroselli alle 18:30 (6, 8, 12, 14, 18, 20 dicembre). Cartella sul PC: Documenti\Forge Lab\primo-mese.
- Riga italiana "tre volte a settimana" corretta prima della programmazione.

## 9. Hashtag, Reel non programmabili, promemoria
- 3/12: Walter scopre che Instagram accetta al massimo **5 hashtag**. I 6 caroselli già programmati avevano 9–12 hashtag: corretti tutti in Business Suite; didascalie, attività del giovedì e skill aggiornate.
- L'app Instagram di @forgelab.tools **non offre "Programma"** per i Reel (né nella schermata di condivisione né in Altre opzioni). Soluzione: bozza con musica + pubblicazione a mano alle 18:30; promemoria Google Calendar con notifica alle 18:15 (scelta di Walter). Sostituire il video in una bozza: possibile dall'editor (aggiungi clip / elimina il vecchio).

## 10. Risultati e cambi di strategia (4–12/12)
- Summer '74: zero visualizzazioni nella prima mezz'ora (account con 0 follower), poi 493, 87% dalle Storie, salti 75,9%, visione media 3 s.
- 4/12: niente collaborazioni con il profilo personale; Storie di rilancio e inviti sì. Post bilingue per gruppi Facebook preparato (due varianti).
- 9/12: etichetta IA: informativa, non cambia la distribuzione; penalizzati solo i contenuti IA realistici non dichiarati. Sconsigliato metterla su Forge Lab (sarebbe falsa).
- 9/12: Walter nota che i Reel lunghi dei concorrenti "fanno colla": domanda aperta all'inizio, risposta alla fine. Idea di formato "un parametro alla volta" (non ancora fatta).
- 12/12: Raw Asphalt v2: salti 76,8% nonostante il nuovo aggancio, ma 64% non follower. Walter: crescita insoddisfacente, follower solo amici → **solo Reel**, caroselli del 14/18/20 cancellati. Promozione a pagamento rimandata.

## 11. Sunlit Noir, Roma e il passaggio alle riprese vere
- Ipotesi (12/12): i Reel di sole foto vengono scartati; servono riprese vere. Calendario: 13 Sunlit Noir v2 (clip veri), 15 Roma, 17 Tungsten Blues (confronto).
- Per i prossimi Reel Walter girerà 2–3 clip da 3–5 s quando scatta.

## 12. Errori e correzioni
- Dettagli inventati nelle didascalie (luoghi, persone): rimossi; regola di non inventare.
- "Forge Carousel per post come questo" era falso: corretto.
- Testi delle slide con i giorni della settimana: tolti dopo il cambio di ritmo.
- Testo dei Reel sopra il soggetto (ciclisti, statua): spostato, adattamento automatico.
- Reel Roma: la prima versione usava la foto "croccante"; ammorbidita come la copertina A.
- Riga di Summer '74 nel registro sovrascritta per errore il 8/12: corretta il 12/12.
- Il Reel "SimForge sul campo" usa una foto iPhone processata dal motore di SimForge (coincide con l'anteprima dell'app), non uno scatto Fuji: dichiarato a Walter, niente #x100vi.

## 13. Idee ferme e sospesi
- Formato "un parametro alla volta" (Reel 20–35 s).
- Promozione a pagamento (3–5 €/giorno, obiettivo visite al profilo) dopo un Reel con salti più bassi.
- Caroselli in riserva: Charcoal (Acros + R), carosello Raw Asphalt, Teal Drama, Tuscan Dust, WB shift.
- Foto Fuji per il Reel di Roma (Walter cerca uno scatto simile da fare con X RAW Studio).
- App "giocattolo" vintage in stile Labbet (10/12, non deciso).

## 14. Progetto Claude e documentazione
- 15/12: creati STATO.md, docs/STORIA.md, docs/ALLEGATI.txt, forgelab-istruzioni.txt e il backup sul PC (Desktop\backup app\Forge Lab backup), sullo stesso modello di SimForge. STATO.md si legge a inizio sessione e si aggiorna con un commit; nel progetto non si caricano copie.

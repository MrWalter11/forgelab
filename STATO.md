# Forge Lab · STATO

> Da leggere all'inizio di ogni sessione, prima di rispondere. A fine sessione, o dopo ogni cambiamento importante, va aggiornato con un commit su main (autore MrWalter11, senza righe Claude). Se qualcosa qui non torna con il repository o con `social/log.md`, vale il repository: correggi questo file.

Aggiornato: 16 dicembre 2026

## Cos'è
Forge Lab è il marchio ombrello delle app di Walter (SimForge, Forge Studio, Forge Carousel, ConnectMe). Sottotitolo: *Film-inspired tools for photographers*.
- **Sito:** https://forgelab.tools (questo repo, GitHub Pages, HTTPS con Enforce HTTPS). Dominio su Namecheap, rinnovo automatico e privacy attivi.
- **Instagram:** @forgelab.tools, account Creator, collegato a Meta Business Suite (business_id 1692546525596410, asset_id 1458212380714658).
- **Procedura e regole del marchio:** skill `forge-lab-social` (copia in `docs/skill-forge-lab-social.md`; la versione valida è quella salvata da Walter).
- **Registro dei contenuti:** `social/log.md` (calendario, stati, note sui risultati).
- **Storia completa:** `docs/STORIA.md`. **Allegati e backup:** `docs/ALLEGATI.txt`.

## Situazione al 15/12/2026
- **Strategia:** dal 12/12 solo Reel, niente caroselli (decisione di Walter). Ritmo del primo mese: un contenuto ogni 2 giorni alle 18:30.
- **Pubblicati:** Reel Summer '74 (4/12), carosello "Ecco Forge Lab" (6/12), carosello Acqua di Salento (8/12), Reel Raw Asphalt v2 (10/12), carosello Dynamic Range (12/12), Reel Sunlit Noir v2 (13/12), Reel Roma (15/12).
- **Bozza:** Reel "Gold Hour" (ricetta creata sul telefono, `reel_preset.py`), proposto per il 19/12, in attesa dell'ok.
- **In calendario:** Reel Roma "SimForge sul campo" (15/12), Reel Tungsten Blues v2 (17/12). Promemoria su Google Calendar (waltershot@gmail.com) alle 18:15 per ogni Reel.
- **Annullati:** caroselli Teal Drama (14/12), WB shift (18/12), Tuscan Dust (20/12): cancellati da Business Suite e dal calendario.
- **Follower:** circa 10, quasi tutti amici. Crescita insoddisfacente: strategia in revisione.

## Cosa dicono i numeri
| Reel | Visualizz. | Non follower | Salti | Visione media | Note |
|---|---|---|---|---|---|
| Summer '74 (v1, titolo fermo) | 493 | 38% | 75,9% | 3 s su 12 | 87% dalle Storie del profilo personale |
| Raw Asphalt (v2, aggancio dal fotogramma 0) | 236 | 64% | 76,8% | 3 s | like e commenti sopra la media, 0 follow |
| Sunlit Noir v2 (clip veri X-T5/X100VI + foto) | 362 | 98,1% | **67,6%** (sotto la media) | 3 s | 8 like, 3 commenti, 0 salvataggi, 0 follow; 25–34 anni 45% |
| Roma "SimForge sul campo" (registrazione schermo) | 73 (in 18 h) | 80,8% | 77,2% | 3 s | metà degli spettatori persa nei primi 2 s; 60% dalla tab Reels; 0 follow |
- Il nuovo aggancio su sole foto **non** ha abbassato i salti. Ipotesi aperta: i Reel di sole foto ferme vengono scartati; servono **riprese vere** (fotocamera in mano, luogo, display). Sunlit Noir v2 (clip veri della fotocamera in mano) è il primo Reel sotto il 70% di salti (67,6%): l'ipotesi delle riprese vere regge. Roma (registrazione dello schermo) torna al 77%. Problema aperto: la visione media resta 3 s e nessun Reel ha portato follow o salvataggi.
- Promozione a pagamento: rimandata finché un Reel non ha salti più bassi; poi test piccolo (obiettivo "visite al profilo", pubblico Fujifilm/fotografia).

## Regole fisse (vedi la skill per i dettagli)
- Niente esce senza l'ok esplicito di Walter. Foto sempre sue, mai immagini generate o prese online.
- Al massimo **5 hashtag** per post e Reel (limite Instagram da dicembre 2025).
- I **Reel non si possono programmare** dall'app Instagram di questo account: Walter salva la bozza con la musica e pubblica a mano alle 18:30. I caroselli si programmano da Business Suite.
- Profilo personale di Walter: **niente collaborazioni**; Storie di rilancio e inviti ad amici sì.
- Testi delle slide senza giorni della settimana. Mai inventare luogo o storia di una foto.
- Video iPhone come intro: mai toccare i colori delle foto; al massimo adattare il video (es. HDR → SDR).
- Non modificare mai il codice di Forge Studio né di SimForge Desktop. Commit solo a nome MrWalter11.

## Strumenti (`social/tools/`)
- `reel.py` (una foto; `REEL_V2=1` = aggancio dal fotogramma 0), `reel_summer.py` (più foto), `reel_field.py` (registrazione schermo + prima/dopo), `reel_split.py` e `reel_split2.py` (clip della fotocamera + foto, split destra/sinistra), `reel_covers.py` e `reel_cover_single.py` (copertine stile griglia), `make_posts.py` (caroselli), `render_*.py` (motore SimForge `renderRecipeOn` in Chrome headless), `match_crop.py`.
- Foto: le anteprime in `www/photos` di SimForge sono 480×720; per le slide e i Reel servono gli originali DSCF di Walter (db_XXXX = DSCFXXXX).

## Attività programmata
- "Forge Lab · bozze settimanali (giovedì)", ore 9:31 (Roma), trig_01KGQkdDwpnRTWWSTq7HLmBD. **Da aggiornare**: oggi prepara ancora Reel, Tip e Prima/dopo; con la nuova strategia deve preparare solo Reel e chiedere a Walter i clip girati.

## Prossimi passi
1. Fatto il 16/12: insight di Sunlit Noir v2 e Roma letti (vedi tabella). Prossimo: insight di Tungsten Blues e Gold Hour.
2. Se le riprese vere funzionano: Walter gira 2–3 clip da 3–5 s per uscita; Reel nuovi con `reel_split2.py`.
3. Aggiornare l'attività del giovedì e la skill alla strategia "solo Reel".
4. Calendario dopo il 17/12 da decidere (riserva: Charcoal B&N, Teal Drama e Tuscan Dust già renderizzati).
5. Crescita senza profilo personale: commenti di qualità su account di ricette Fuji, gruppi/Reddit con valore prima del link, creator piccoli di ricette Fuji, beta di SimForge come aggancio.

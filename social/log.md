# Forge Lab · registro dei contenuti

Stati: `bozza` (preparato, in attesa dell'ok di Walter) · `programmato` · `pubblicato`.
Prima di preparare nuovi contenuti, controlla qui ricette e temi già usati.

**Ritmo.** Primo mese (4 dicembre 2026 – 1 gennaio 2027): un contenuto ogni 2 giorni alle 18:30, ciclo Reel → Tip → Prima/dopo.
Dal 3 gennaio 2027: sabato Reel, lunedì Tip, mercoledì Prima/dopo (il ciclo si aggancia senza rompere la griglia).
Griglia: prima/dopo a sinistra, tip al centro, Reel a destra; allineata dopo ogni prima/dopo.
Reel: l'app Instagram di questo account non offre la programmazione; Walter salva il Reel come bozza (con la musica) e lo pubblica a mano alle 18:30, con promemoria su Google Calendar alle 18:15. Tip e prima/dopo: programmati da Meta Business Suite.

Hashtag: massimo 5 per post e Reel (limite di Instagram da dicembre 2025).

| # | Data | Giorno | Tipo | Tema / ricetta | Simulazione | Foto | Stato |
|---|------|--------|------|----------------|-------------|------|-------|
| 1 | 2026-12-04 | Ven | Reel | Summer '74 (5 foto estive) | Nostalgic Neg. | DSCF2513, 2055, 2526, 2530, 2263 | pubblicato (493 visualizzazioni, salti 75,9%) |
| 2 | 2026-12-06 | Dom | Tip | Presentazione Forge Lab (4 app) | — | — | pubblicato (carosello "Ecco Forge Lab") |
| 3 | 2026-12-08 | Mar | Prima/dopo | Acqua di Salento | Reala Ace | DSCF2059 | pubblicato (carosello) |
| 4 | 2026-12-10 | Gio | Reel | Raw Asphalt | Classic Chrome | DSCF1324 | pubblicato, v2 (236 visualizzazioni, 64% non follower, salti 76,8%) |
| 5 | 2026-12-12 | Sab | Tip | Dynamic Range (DR100/200/400) | — | — | pubblicato (carosello) |
| 6 | 2026-12-13 | Dom | Reel | Sunlit Noir | Monochrome (ricetta B&N di Walter) | clip X-T5 e X100VI + 4 foto (reel_split2.py) | pubblicato, v2 (362 visualizzazioni, 98% non follower, salti 67,6%, visione media 3 s, 0 follow) |
| 7 | 2026-12-14 | Lun | Prima/dopo | Teal Drama | Classic Neg. | DSCF2323 | annullato (12/12: si passa ai soli Reel) |
| 8 | 2026-12-15 | Mar | Reel | Roma "SimForge sul campo" | — | San Pietro, registrazione schermo (reel_field.py) | pubblicato (73 visualizzazioni in 18 h, salti 77,2%, visione media 3 s, 0 follow) |
| 9 | 2026-12-17 | Gio | Reel | Tungsten Blues | Eterna | DSCF4286 (fontana del Nettuno) | in calendario, v2: rifare la bozza IG, pubblicare a mano alle 18:30; promemoria 18:15 |
| 10 | 2026-12-18 | Ven | Tip | Spostamento del bilanciamento del bianco | — | — | annullato (12/12: si passa ai soli Reel) |
| 11 | 2026-12-20 | Dom | Prima/dopo | Tuscan Dust | Nostalgic Neg. | DSCF4391 | annullato (12/12: si passa ai soli Reel) |
| 12 | da decidere (Walter) | — | Reel | "Gold Hour": ricetta creata sul telefono in SimForge | PRO Neg. Std | clip iPhone (Walter crea la ricetta) + IMG_9369–9374 (reel_preset.py) | approvato il 16/12 (in SimForge la ricetta si chiama "Red sunset"; video iPhone corretto nel colore per accordarsi alle foto); data e ora le decide Walter |

Dopo il 17/12: calendario da decidere, solo Reel (un'uscita ogni 2 giorni alle 18:30).

**Riserva (già renderizzati, non in calendario):** Charcoal (Acros + R, DSCF4121), Teal Drama (Classic Neg., DSCF2323), Tuscan Dust (Nostalgic Neg., DSCF4391); carosello Raw Asphalt (sostituito dal Reel).


## Note (12 dicembre 2026)
- Calendario Reel: 13 Sunlit Noir (v2, reel_split2.py: clip X-T5 e X100VI in B&N + 4 foto), 15 Roma (reel_field.py), 17 Tungsten Blues. Tutti alle 18:30, promemoria 18:15.
- Raw Asphalt v2: 236 visualizzazioni, 64% non follower, salti 76,8% (nessun miglioramento), visione media 3 s, like e commenti sopra la media. Ipotesi: i Reel di sole foto ferme vengono scartati; servono riprese vere (fotocamera, luogo, mani).
- Decisione di Walter: per ora solo Reel, niente caroselli. Caroselli del 14, 18 e 20 dicembre cancellati da Business Suite e dal calendario.
- Promozione a pagamento rimandata: prima servono Reel con percentuale di salti più bassa.

## Note Reel (8 dicembre 2026)
- Summer '74: 493 visualizzazioni (87% dalle Storie), salti 75,9%, visione media 3 s su 12: il problema era l'aggancio iniziale (titolo e chip fermi).
- Nuovo modello (REEL_V2=1 in reel.py): si parte dal DOPO al fotogramma 0 con scambi prima/dopo, testo breve subito visibile, impostazioni dopo la tendina, chiusura "Save this recipe."; didascalia con la ricetta completa.
- Raw Asphalt e Tungsten Blues rifatti con il nuovo modello (9,6 s).
- Reel "SimForge sul campo" (Roma, San Pietro, registrazione schermo): 12 s, usato per ora nelle Storie (reel_field.py).

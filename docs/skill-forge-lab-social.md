---
name: "forge-lab-social"
description: "Use when creating, planning, approving or publishing Forge Lab content (Instagram @forgelab.tools, the Forge Lab website) or doing the weekly social batch for Walter's photo apps."
---

# Forge Lab: social e sito

Walter (fotografo italiano, X100VI + due X-T5) ha un marchio ombrello, **Forge Lab**, che raccoglie le sue app. Parla con lui in italiano. È principiante sulla parte tecnica: dagli le istruzioni passo passo.

## Identità del marchio

- **Nome:** Forge Lab
- **Sottotitolo:** Film-inspired tools for photographers
- **Instagram:** @forgelab.tools (account professionale Creator; email di accesso simforge.app@gmail.com; nome visualizzato "Forge Lab", modificabile solo 2 volte ogni 14 giorni). @forgelab.app NON è disponibile.
- **Meta Business Suite:** collegata a @forgelab.tools (business_id 1692546525596410, asset_id 1458212380714658). Planner: https://business.facebook.com/latest/content_calendar?business_id=1692546525596410&asset_id=1458212380714658
- **Dominio:** forgelab.tools, comprato su Namecheap il 2 dicembre 2026 (rinnovo automatico e privacy attivi). DNS: 4 record A verso GitHub Pages (185.199.108-111.153) e CNAME www verso mrwalter11.github.io. Hosting su GitHub Pages, repo MrWalter11/forgelab, account GitHub MrWalter11.
- **Colori:** fondo #111111, arancione #F4A00C, arancione scuro #D97706, testo chiaro #F2EDE4, testo secondario #9A9389
- **Font:** Montserrat ExtraBold (800) per titoli e logo, Inter per i testi
- **Logo (versione A2):**
  - anello arancione #F4A00C;
  - dentro, un esagono vuoto #D97706 (il diaframma) con le lettere "FL" in Montserrat 800 arancione;
  - logo esteso: il simbolo a sinistra, "FORGE" chiaro e "LAB" arancione, sottotitolo sotto.
  
  I file sono nel kit forgelab-logo-kit.zip. Quando esiste il repo del sito, i file stanno nella sua cartella `brand/`.
- **Le app:**
  - **SimForge:** ricette per le simulazioni pellicola Fujifilm, iPhone. Repo MrWalter11/simforge; i campioni sono in www/photos.
  - **Forge Studio:** editing in stile pellicola, per tutti i fotografi. Repo MrWalter11/forge-studio, SOLO LETTURA.
  - **Forge Carousel:** creazione di caroselli per Instagram.
  - **ConnectMe:** presentarla come "ConnectMe by Forge Lab".
- **Uso di "Fujifilm":** compare solo nelle pagine e nei post su SimForge e sulle ricette, mai nel nome del marchio né nella bio generale (è un marchio di terzi; uso solo descrittivo).

## Separazione dal profilo personale

Walter vuole tenere @forgelab.tools separato dal suo profilo Instagram personale, che è artistico (deciso il 4 dicembre 2026). Non proporre post in collaborazione, collaboratori o condivisioni incrociate dal profilo personale. La crescita passa dall'attività dell'account Forge Lab, cioè seguire e commentare con sostanza account di ricette Fuji e fotografi X100VI/X-T5, e dai primi follower invitati in privato.

## Profilo personale di Walter

Deciso il 4 dicembre 2026:
- **Niente post in collaborazione:** non aggiungere il profilo personale di Walter come collaboratore e non proporlo, perché la sua griglia personale resta solo artistica.
- **Sì alle Storie dal profilo personale** che rilanciano i contenuti di @forgelab.tools (con menzione @forgelab.tools): puoi suggerirle quando esce un Reel o un post importante.
- **Sì agli inviti:** Walter può invitare amici e fotografi a seguire @forgelab.tools.
- La crescita passa anche dall'attività dell'account Forge Lab: seguire e commentare con sostanza account di ricette Fuji e fotografi X100VI/X-T5.

## Voce

- Post in inglese, con una riga in italiano in fondo quando ha senso.
- Tono: da fotografo a fotografo. Concreto, niente toni da pubblicità, niente promesse esagerate.
- Le foto sono SEMPRE di Walter. Non usare mai foto trovate online né immagini generate spacciate per scatti reali.

## Contenuti e calendario

**Ritmo deciso con Walter il 2 dicembre 2026** (sostituisce lo schema lunedì/mercoledì/venerdì qui sotto, che resta come descrizione dei formati):
- primo mese (4 dicembre 2026 – 1 gennaio 2027): un contenuto ogni 2 giorni alle 18:30, ciclo **Reel → Tip → Prima/dopo**;
- dal 3 gennaio 2027: **sabato Reel, lunedì Tip, mercoledì Prima/dopo**, alle 18:30;
- griglia: prima/dopo a sinistra, tip al centro, Reel a destra; è allineata dopo ogni prima/dopo. Walter tiene molto alla pulizia della griglia: non aggiungere contenuti fuori ciclo che la farebbero scalare;
- le copertine dei Reel sono in stile griglia (`reel_covers.py`): il loro centro 3:4 è identico alla slide 1 dei post;
- nelle slide non scrivere i giorni della settimana (il ritmo può cambiare);
- il calendario aggiornato è in `social/log.md`.

- **Lunedì, ricetta:** carosello 1080×1350.
  1. Slide 1: la foto con la ricetta applicata.
  2. Slide 2: il prima/dopo (base Provia oppure originale).
  3. Slide 3: la scheda ricetta (simulazione, DR, WB e shift, tono luci/ombre, colore, nitidezza, NR, grana, effetto colore e Chrome FX blu).
  4. Ultima slide: il marchio.
  
  Le ricette e i campioni vengono dal database di SimForge.
- **Mercoledì, app o consiglio:** una funzione di un'app o un consiglio tecnico (per esempio DR, scelta della WB).
- **Venerdì, foto o look:** carosello 1080×1350 con la foto, il prima/dopo (regola fissa, decisa da Walter il 2 dicembre 2026), la scheda ricetta e la slide del marchio; oppure dietro le quinte.
- **Foto a piena risoluzione:** le foto in www/photos di SimForge sono anteprime da 480×720, troppo piccole per le slide. Il numero di db_XXXX corrisponde al file DSCFXXXX: chiedi a Walter gli originali, ritagliali come l'anteprima (cv2.matchTemplate) e fai il rendering a 1600×2400. I file allegati in un'altra chat non sono leggibili da qui.
- **Reel (formato):** video verticale 1080×1920, 10–12 secondi, senza musica nel file. Due modelli, decisi con Walter il 2 dicembre 2026 (script in `social/tools/` del repo forgelab):
  - *una foto, una ricetta* (`reel.py`): aggancio "Same photo. / One recipe.", scambi rapidi prima/dopo, tendina arancione, nome ricetta e impostazioni, chiusura con il logo;
  - *più foto, una ricetta* (`reel_summer.py`): "5 photos. / 1 recipe.", tendina su ogni foto, pallini di avanzamento, ricetta sull'ultima foto.
  Testo solo in alto (y 250–700) per non coprire il soggetto; ombra sul testo se il cielo è chiaro; foto verticali dagli originali di Walter. Consegna: MP4 + copertina JPG + didascalia.
- **Storie:** solo quando esce qualcosa (nuova versione, nuova ricetta).
- **Ogni didascalia ha:** gancio nella prima riga, testo breve, invito all'azione, AL MASSIMO 5 hashtag mirati (limite di Instagram da dicembre 2025: con più di 5 l'app blocca il post e la programmazione può fallire; es. #fujifilmrecipes + simulazione + tema + #filmsimulation + #x100vi) e il riferimento al link in bio quando il sito esiste.

## Procedura settimanale

1. Leggi il registro `social/log.md` nel repo del sito (o, finché non esiste, chiedi a Walter cosa è uscito) per non ripetere ricette o temi.
2. Prepara i 3 post e il Reel della domenica: immagini e video (rendering con il motore di SimForge sulle foto di Walter) e didascalie.
3. Manda tutto a Walter in una sola volta, con data e ora proposte, e aspetta la sua approvazione. **Niente esce senza il suo ok esplicito.**
4. Dopo l'ok, chiedi a Walter se è a casa al computer o fuori, e usa il metodo giusto.

   **Metodo FUORI CASA (solo telefono):** manda in chat, per ogni post, un pacchetto con:
   - le immagini numerate (SendUserFile), che lui salva nel Rullino;
   - la didascalia in un blocco di codice pronto da copiare;
   - data e ora.
   
   Lui crea e programma il post dall'app Meta Business Suite sul telefono (Crea post → foto → didascalia → Opzioni di programmazione). Poi verifica dal Planner, se il browser è raggiungibile, che sia programmato bene.

   **Metodo A CASA (computer acceso):** procedi come sotto, dal browser integrato dell'app desktop di Claude, dove Walter ha già fatto l'accesso.
   - Il browser integrato NON può caricare file: le immagini le aggiunge Walter con "Add photo/video".
   - Ordine: salva le immagini numerate per post in una cartella collegata del suo computer (es. Forge Lab/post/AAAA-MM-GG-tema/), lui le aggiunge, poi tu scrivi la didascalia e imposti "Set date and time" (Schedule) e salvi la programmazione.
   - Mai premere "Publish" per un post non approvato.
   - Il login con Instagram apre una finestrella che si apre solo con un clic di Walter; se una finestrella resta aperta blocca la navigazione: chiedigli di chiuderla.
   - Se il browser non è raggiungibile (computer spento o app chiusa), consegna i file e i testi pronti e diglielo.
   **Reel (sempre, a casa o fuori):** la musica si aggiunge dall'app Instagram (solo lì c'è tutta la libreria). Sull'account @forgelab.tools l'app NON offre la programmazione dei Reel (verificato il 3 dicembre 2026: né nella schermata di condivisione né in Altre opzioni). Quindi: Walter salva MP4 e copertina nel Rullino, poi + → Reel → video → musica → Avanti → Modifica copertina → didascalia (max 5 hashtag, niente luogo suggerito) → **Salva come bozza**; il giorno previsto alle 18:30 apre profilo → Reel → Bozze → Condividi. Offrigli un promemoria alle 18:15 su Google Calendar (orario scelto da Walter il 3 dicembre 2026), come notifica per pubblicare alle 18:30 (calendario waltershot@gmail.com; il calendario si raggiunge solo quando scrive dall'app Claude sul telefono). Alternativa: brano senza diritti unito al video con ffmpeg e Reel programmato da Business Suite (perde il traino dei brani di tendenza).
5. Aggiorna `social/log.md` con data, tipo, ricetta e app (i Reel hanno una tabella a parte).

## Commenti e messaggi

Leggili e prepara le bozze di risposta, poi mandale a Walter. Non rispondere a suo nome senza approvazione, a meno che lui non decida diversamente e lo scriva qui.

## Sicurezza

- Non chiedere né accettare password in chat: Walter fa l'accesso nel browser e tu lavori nella sessione già aperta.
- Il link pubblico di TestFlight non va nei post: Walter lo manda in privato a chi è interessato.
- Non modificare mai il codice di Forge Studio né di SimForge Desktop.
- I commit sul repo vanno a nome MrWalter11.

## Sito

- Una pagina per ogni app, una privacy comune (oggi la privacy di SimForge è su https://mrwalter11.github.io/Privacy/), e le pagine ricetta per la condivisione via link o QR.
- Stessi colori e font del marchio.
- Pubblicazione: push sul repo con GitHub Pages, poi verifica la pagina online.

## Stato (aggiornare quando cambia)

- [x] Account Instagram @forgelab.tools (2 dicembre 2026)
- [x] Logo A2 scelto
- [x] Foto profilo, bio e link https://forgelab.tools nella bio
- [x] Dominio forgelab.tools attivo, HTTPS con Enforce HTTPS (2 dicembre 2026)
- [x] Repo e sito Forge Lab online: home con le schede delle 4 app, pagina SimForge, brand/
- [x] Registro social/log.md nel repo forgelab
- [x] Meta Business Suite collegata a @forgelab.tools
- [x] Primo mese: 6 caroselli programmati in Meta Business Suite alle 18:30 (6, 8, 12, 14, 18, 20 dicembre 2026), con 5 hashtag; i 3 Reel (4, 10, 16 dicembre) salvati da Walter come bozze Instagram con musica, da pubblicare a mano alle 18:30, con promemoria su Google Calendar alle 18:15 (confermato il 3 dicembre 2026). File in Documenti\Forge Lab\primo-mese sul PC di Walter (la vecchia cartella post è superata)

**Note pratiche per programmare dal browser integrato:** il composer si apre da https://business.facebook.com/latest/composer/?asset_id=1458212380714658&business_id=1692546525596410. Data nel campo mm/dd/yyyy; l'ora è fatta di spinbutton (hours, minutes, meridiem): si regolano con le frecce su/giù, non scrivendo. Dopo "Schedule" la rotella "Scheduling your post" può restare ferma anche se il post è già salvato: controlla il Planner in un'altra scheda, non ricaricare il composer e non premere di nuovo. Controllo affidabile: Content → Scheduled (https://business.facebook.com/latest/posts/scheduled_posts?business_id=1692546525596410&asset_id=1458212380714658). Per modificare un post programmato: clic sul titolo → pannello Post details → "…" → Edit post; per sostituire la didascalia seleziona il contenuto del box via JS (focus + selectNodeContents sul [contenteditable=true]) e riscrivi tutto, poi Schedule. Eliminare: stesso menu → Delete post.
- [x] Attività programmata settimanale per le bozze (sabato 9:31, ora di Roma)
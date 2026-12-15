# Strumenti per i contenuti di Forge Lab

I percorsi di default sono quelli della sessione cloud (`/home/claude/...`): adattali o usa le variabili d'ambiente.

- `render_all.py` – applica tutte le ricette del database di SimForge alle foto in `www/photos` (Chrome headless, motore `renderRecipeOn`).
- `render_custom.py` – applica una ricetta del database (per numero di foto, es. 2056 = Summer '74) a foto qualsiasi in `www/in/`.
- `render_recipe_custom.py` – applica una ricetta scritta a mano (dizionario dei parametri) a una foto (usato per "Roma").
- `match_crop.py` – trova nell'originale DSCFXXXX il ritaglio usato per l'anteprima db_XXXX (cv2.matchTemplate).
- `make_posts.py` + `slide.css` + `posts_def.py` – caroselli 1080×1350 (foto, prima/dopo, scheda ricetta, marchio, slide di testo) e didascalie.
- `reel.py` – Reel di una ricetta su una foto. Variabili: REEL_OUT, REEL_PHOTO, REEL_TITLE, REEL_SUB, REEL_CHIPS ("|"), REEL_NAME, REEL_DY. `REEL_V2=1`: si parte dal DOPO al fotogramma 0, scambi prima/dopo, chiusura "Save this recipe.".
- `reel_summer.py` – Reel su più foto con una ricetta ("5 photos. / 1 recipe.").
- `reel_field.py` – Reel "SimForge sul campo": risultato subito, registrazione schermo accelerata (scatta, regola, salva), tendina prima/dopo, chiusura.
- `reel_split.py` – clip della fotocamera + foto verticale + due orizzontali in split + scheda ricetta (Sunlit Noir v1).
- `reel_split2.py` – Sunlit Noir v2: clip X-T5 → split destra/sinistra → verticale → clip X100VI → foto orizzontale che si stringe in verticale → scheda ricetta. Clip iPhone HDR convertiti prima con ffmpeg (zscale + tonemap hable + hue=s=0).
- `reel_covers.py`, `reel_cover_single.py` – copertine in stile griglia (il centro 3:4 coincide con la slide 1 dei post).

Regole: testo nella parte alta (y 250–700) per non coprire il soggetto e restare fuori dall'interfaccia dei Reel; ombra sul testo quando il fondo è chiaro; nessuna musica nel file (si aggiunge dall'app Instagram); 30 fps, una scena per file, unione con concat.

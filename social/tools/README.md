# Strumenti per i contenuti di Forge Lab

Script usati il 2 dicembre 2026 per i primi 9 post e i primi 2 Reel. I percorsi sono quelli della sessione cloud (`/home/claude/...`): adattali.

- `render_all.py` – applica tutte le ricette del database di SimForge alle foto in `www/photos` (Chrome headless, motore `renderRecipeOn`).
- `render_custom.py` – applica una ricetta (per numero di foto del database, es. 2056 = Summer '74) a foto qualsiasi messe in `www/in/`.
- `match_crop.py` – trova nell'originale DSCFXXXX il ritaglio usato per l'anteprima db_XXXX (cv2.matchTemplate).
- `make_posts.py` + `slide.css` + `posts_def.py` – slide 1080×1350 (foto, prima/dopo, scheda ricetta, marchio, slide di testo) e didascalie.
- `reel.py` – Reel 1080×1920 di una ricetta su una foto: aggancio "Same photo. / One recipe.", scambi rapidi prima/dopo, tendina arancione, nome ricetta e impostazioni, chiusura con il logo.
- `reel_summer.py` – Reel su più foto con una ricetta ("5 photos. / 1 recipe."), tendina su ogni foto, pallini di avanzamento.

Regole: testo solo nella parte alta (y 250–700) per non coprire il soggetto e restare fuori dall'interfaccia dei Reel; ombra sul testo quando il cielo è chiaro; nessuna musica nel file (si aggiunge dall'app Instagram).

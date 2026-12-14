# teachmusic.it – sito statico (GitHub Pages)

Basato sul template di mmandanici.it (stessi font, colori e pentagramma).

## Struttura
- `index.html`, `404.html`, `CNAME`, `.nojekyll`
- una cartella per pagina (`chi-siamo/index.html`, `blog/index.html`, ...): gli indirizzi restano quelli di WordPress (`/chi-siamo/`, `/blog/`...) e non servono redirect
- `style.css`, `ritocchi.css` (template), `teach.css` (componenti nuovi)
- `fonts/`, `img/`
- `gen.py`: genera tutte le pagine; menu e piè di pagina si modificano **una volta sola** nello script

## Anteprima in locale
Gli indirizzi sono assoluti (`/style.css`), quindi serve un piccolo server:

    python3 -m http.server 8000      # poi apri http://localhost:8000

## Da completare
1. Immagini: scaricare da `teachmusic.it/wp-content/uploads/` e salvare in `img/` come
   `musiced-lab.jpg` (locandina corso) e `meet-and-code.png` (logo Meet and Code).
2. Cercare nei file i riquadri tratteggiati "Testo da migrare" e sostituirli con i testi del vecchio sito.
3. Verificare l'e-mail di contatto in `gen.py` (`EMAIL`), poi rilanciare `python3 gen.py`.
4. Pagina Privacy: inserire l'informativa dell'associazione.

## Pubblicazione
1. Repository su GitHub (es. `teachmusic-site`), carica tutti i file.
2. Settings → Pages → Deploy from a branch → `master` (o `main`), cartella `/ (root)`.
3. Dominio: il file `CNAME` contiene `teachmusic.it`. Presso chi gestisce il DNS:
   record A su apex → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   record CNAME `www` → `<utente>.github.io`
4. Dopo la propagazione DNS, in Settings → Pages attiva **Enforce HTTPS**.

Attenzione: `mmandanici.it` e `teachmusic.it` devono stare in **due repository diversi**
(un repository Pages ha un solo CNAME).

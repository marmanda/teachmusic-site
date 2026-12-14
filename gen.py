#!/usr/bin/env python3
"""Genera le pagine di teachmusic.it a partire dal template di mmandanici.it.
Uso:  python3 gen.py   ->  scrive le pagine nella cartella corrente.
Header e footer sono definiti qui una volta sola: per cambiare il menu si modifica NAV e si rilancia lo script."""
import os

EMAIL = "info@teachmusic.it"   # <-- DA VERIFICARE: inserire l'indirizzo reale dell'associazione
INSTAGRAM = "https://www.instagram.com/teachmusiceducation"
YOUTUBE = "https://www.youtube.com/@teachmusic9116"

NAV = [
    ("chi-siamo", "Chi siamo"),
    ("servizi", "Servizi"),
    ("risorse", "Ricerca"),
    ("admis", "ADMIs"),
    ("blog", "Blog"),
    ("contatti", "Contatti"),
]

def page(slug, title, desc, body, active=None):
    nav = "\n".join(
        f'        <a href="/{s}/"{" class=\"active\"" if s == active else ""}>{t}</a>' for s, t in NAV
    )
    html = f"""<!DOCTYPE html>
<html lang="it">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="stylesheet" href="/style.css">
  <link rel="stylesheet" href="/ritocchi.css">
  <link rel="stylesheet" href="/teach.css">
</head>

<body>

  <header>
    <div class="header-container">
      <div class="logo"><a href="/">TeAch Music APS</a></div>
      <nav class="nav">
{nav}
      </nav>
    </div>
  </header>

  <div class="container">
{body}
  </div>

  <footer>
    <div class="footer-container">
      <p>Contatti: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="footer-social">
        <a href="{INSTAGRAM}" rel="noopener">Instagram</a>
        <span aria-hidden="true">·</span>
        <a href="{YOUTUBE}" rel="noopener">YouTube</a>
      </p>
      <p class="footer-privacy"><a href="/privacy/">Privacy</a></p>
    </div>
  </footer>

</body>

</html>
"""
    d = slug.strip("/")
    path = os.path.join(d, "index.html") if d else "index.html"
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

def todo(text="Testo da migrare dal sito WordPress."):
    return f'    <p class="da-completare">{text}</p>'

def interna(titolo, intro, active, corpo=None):
    return f"""    <h1>{titolo}</h1>
    <p>{intro}</p>
    <hr class="pentagramma">
{corpo or todo()}"""

# ---------------------------------------------------------------- HOME
home = """    <section class="hero-testo">
      <h1>La musica è di tutti</h1>
      <h2>Noi la rendiamo accessibile</h2>
      <a href="/suoni-senza-barriere/" class="bottone">Sostienici</a>
    </section>

    <hr class="pentagramma">

    <div class="intro-associazione">
      <h2><strong>TeAch Music</strong> è un’associazione che promuove l’<strong>accesso universale alla musica</strong> attraverso <strong>formazione, ricerca e innovazione tecnologica</strong>.</h2>
      <p>Docenti, musicisti, terapisti, programmatori e designer che hanno deciso di unire le proprie competenze per creare <strong>esperienze musicali accessibili</strong>.</p>
    </div>

    <hr>

    <div class="project">
      <div class="left-col">
        <img src="/img/logo.jpg" alt="TeAch Music">
      </div>
      <div class="right-col">
        <h3>Innovazione digitale per ispirare la creatività di tutti</h3>
        <p>Formazione, strumenti e laboratori per rendere la musica accessibile a tutte e a tutti.</p>
        <a href="/musiced-lab/" class="bottone">Scopri MusicEd Lab</a>
      </div>
    </div>

    <hr class="pentagramma">

    <h2>Eventi e opportunità formative</h2>
    <p>Scopri i prossimi eventi e progetti che animano la nostra associazione, con occasioni uniche per coinvolgerti e approfondire la tecnologia musicale.</p>

    <div class="tre-colonne eventi">
      <article class="scheda evento">
        <p class="data">19 Ottobre 2026</p>
        <h3>Meet and code 2026: L’orchestra invisibile</h3>
        <p class="luogo">IC Lucilio – Sessa Aurunca (CE)</p>
        <p>Un laboratorio di coding creativo e <em>motion tracking</em> in cui gli alunni potranno suonare e dirigere un’orchestra digitale muovendo le mani nell’aria grazie a sensori e IA.</p>
      </article>

      <article class="scheda evento">
        <p class="data">29 Ottobre 2026</p>
        <h3>Meet and code 2026: Generative Sound Lab</h3>
        <p class="luogo">ABF Trescore Balneario</p>
        <p>Un Hackathon dove gli studenti useranno il <em>Prompt Engineering</em> e l’IA Generativa per fondere culture, lingue e sonorità diverse in tracce musicali inedite.</p>
      </article>

      <article class="scheda evento">
        <p class="data">24 Ottobre 2026</p>
        <h3>Harmony Days</h3>
        <p class="luogo">Milano</p>
        <p>Premiazione per la menzione speciale nel bando Area Cura 2026 – “La musica che fa bene ai bambini”.</p>
      </article>
    </div>

    <hr>

    <h2>Progetti</h2>
    <p>Scopri i nostri progetti dedicati alla tecnologia musicale, con approfondimenti dettagliati e aggiornamenti continui per appassionati e professionisti del settore.</p>

    <div class="tre-colonne">
      <article class="scheda">
        <img src="/img/musiced-lab.jpg" alt="MusicEd Lab" loading="lazy">
        <p class="categoria">Inclusione</p>
        <h3><a href="/musiced-lab/">MusicEd Lab</a></h3>
        <p>Come possiamo rendere la formazione davvero utile per chi lavora ogni giorno nell’educazione e nella musica? MusicEd Lab è un ambiente di apprendimento e confronto aperto a docenti, educatori, studenti e creativi.</p>
        <a href="/musiced-lab/">Scopri di più</a>
      </article>

      <article class="scheda">
        <img src="/img/meet-and-code.png" alt="Meet and Code" loading="lazy">
        <p class="categoria">Grant</p>
        <h3><a href="/innovazione-e-inclusione-teach-music-aps-si-aggiudica-due-finanziamenti-europei-meet-and-code-per-i-laboratori-di-intelligenza-artificiale-e-musica/">Due finanziamenti europei Meet and Code</a></h3>
        <p>TeAch Music si è aggiudicata due grant ufficiali del programma europeo Meet and Code, promosso e sostenuto da TechSoup, Haus des Stiftens gGmbH e SAP, per i laboratori di Intelligenza Artificiale e Musica.</p>
        <a href="/innovazione-e-inclusione-teach-music-aps-si-aggiudica-due-finanziamenti-europei-meet-and-code-per-i-laboratori-di-intelligenza-artificiale-e-musica/">Scopri di più</a>
      </article>
    </div>

    <div class="bottoni">
      <a href="/blog/" class="bottone">Vedi tutti</a>
    </div>

    <hr class="pentagramma">"""
page("", "TeAch Music APS", "TeAch Music APS promuove l’accesso universale alla musica attraverso formazione, ricerca e innovazione tecnologica.", home)

# ------------------------------------------------------- PAGINE INTERNE
page("chi-siamo", "Chi siamo – TeAch Music APS", "Chi è TeAch Music APS.",
     interna("Chi siamo",
             "TeAch Music è un’associazione di docenti, musicisti, terapisti, programmatori e designer che uniscono le proprie competenze per creare esperienze musicali accessibili.",
             "chi-siamo"), "chi-siamo")

page("servizi", "Servizi – TeAch Music APS", "I servizi di TeAch Music APS.",
     interna("Servizi", "Formazione, laboratori e strumenti per l’educazione musicale accessibile.", "servizi"), "servizi")

page("risorse", "Ricerca – TeAch Music APS", "Ricerca e risorse di TeAch Music APS.",
     interna("Ricerca", "Pubblicazioni, progetti di ricerca e risorse.", "risorse"), "risorse")

page("admis", "ADMIs – TeAch Music APS", "ADMIs: Accessible Digital Music Instruments.",
     interna("ADMIs",
             "Accessible Digital Music Instruments: risorse libere da utilizzare in classe e per la musicoterapia.",
             "admis",
             todo("Schede degli strumenti da migrare dal sito WordPress. Nel frattempo si può rimandare alla pagina ADMIs di mmandanici.it.")
             + '\n    <div class="bottoni"><a href="https://mmandanici.it/ADMIs.html" class="bottone" rel="noopener">Vai alle risorse ADMIs</a></div>'),
     "admis")

page("contatti", "Contatti – TeAch Music APS", "Contatta TeAch Music APS.",
     interna("Contatti",
             "Scrivici per informazioni su formazione, laboratori e progetti.",
             "contatti",
             f'    <div class="bottoni"><a href="mailto:{EMAIL}" class="bottone">{EMAIL}</a></div>\n'
             + todo("Aggiungere qui dati dell’associazione (sede, codice fiscale) e, se serve un modulo, collegare Formspree o Web3Forms.")),
     "contatti")

page("musiced-lab", "MusicEd Lab – TeAch Music APS", "MusicEd Lab: ambiente di apprendimento e confronto per docenti, educatori, studenti e creativi.",
     interna("MusicEd Lab",
             "Come possiamo rendere la formazione davvero utile per chi lavora ogni giorno nell’educazione e nella musica? È nato così MusicEd Lab: un ambiente di apprendimento e confronto aperto a docenti, educatori, studenti e creativi.",
             None,
             todo("Testo completo del progetto e immagine del corso da migrare dal sito WordPress.")), None)

page("suoni-senza-barriere", "Suoni senza barriere – Sostienici", "Sostieni TeAch Music APS.",
     interna("Suoni senza barriere",
             "Sostieni i progetti di TeAch Music per rendere la musica accessibile a tutte e a tutti.",
             None,
             todo("Testo, IBAN e informazioni sulle donazioni (e sul 5×1000) da migrare dal sito WordPress.")), None)

page("privacy", "Privacy – TeAch Music APS", "Informativa sulla privacy.",
     interna("Privacy", "Informativa sul trattamento dei dati personali.", None,
             todo("Informativa da migrare. Il sito statico non usa cookie propri né strumenti di tracciamento.")), None)

# ------------------------------------------------------------------ BLOG
SLUG_MC = "innovazione-e-inclusione-teach-music-aps-si-aggiudica-due-finanziamenti-europei-meet-and-code-per-i-laboratori-di-intelligenza-artificiale-e-musica"
blog = f"""    <h1>Blog</h1>
    <p>Notizie, progetti e aggiornamenti di TeAch Music.</p>
    <hr class="pentagramma">

    <ul class="post-lista">
      <li>
        <p class="categoria">Grant</p>
        <h3><a href="/{SLUG_MC}/">Innovazione e inclusione: TeAch Music APS si aggiudica due finanziamenti europei Meet and Code per i laboratori di Intelligenza Artificiale e Musica</a></h3>
        <p>Grande traguardo per TeAch Music: l’associazione si è aggiudicata due grant ufficiali del programma europeo Meet and Code, promosso e sostenuto da TechSoup, Haus des Stiftens gGmbH e SAP.</p>
      </li>
      <li>
        <p class="categoria">Inclusione</p>
        <h3><a href="/musiced-lab/">MusicEd Lab</a></h3>
        <p>Un ambiente di apprendimento e confronto aperto a docenti, educatori, studenti e creativi.</p>
      </li>
    </ul>
{todo("Aggiungere gli articoli precedenti: ogni articolo è una cartella con il suo index.html, copiando la pagina qui sopra.")}"""
page("blog", "Blog – TeAch Music APS", "Notizie e progetti di TeAch Music APS.", blog, "blog")

post = f"""    <p class="categoria">Grant</p>
    <h1>Innovazione e inclusione: TeAch Music APS si aggiudica due finanziamenti europei Meet and Code</h1>
    <p>Grande traguardo per TeAch Music: l’associazione si è aggiudicata due grant ufficiali del programma europeo Meet and Code, promosso e sostenuto da TechSoup, Haus des Stiftens gGmbH e SAP. Grazie a questo doppio riconoscimento, TeAch Music porterà l’innovazione digitale in due laboratori dedicati all’Intelligenza Artificiale e alla musica.</p>
    <hr class="pentagramma">
{todo("Resto dell’articolo da migrare dal sito WordPress.")}
    <div class="bottoni"><a href="/blog/" class="bottone">Torna al blog</a></div>"""
page(SLUG_MC, "Due finanziamenti europei Meet and Code – TeAch Music APS",
     "TeAch Music APS si aggiudica due grant Meet and Code per i laboratori di Intelligenza Artificiale e Musica.", post, "blog")

# ------------------------------------------------------------------- 404
page("404-tmp", "Pagina non trovata", "Pagina non trovata.",
     """    <h1>Pagina non trovata</h1>
    <p>La pagina che cerchi non esiste o è stata spostata.</p>
    <div class="bottoni"><a href="/" class="bottone">Torna alla home</a></div>""")
os.replace("404-tmp/index.html", "404.html")
os.rmdir("404-tmp")
print("fatto")

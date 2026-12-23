"""Pagine per Google: una per ogni pedale (inglese e italiano), una per lingua (es, fr, de, pt) e la sitemap.

Uso:  python3 tools/pagine_seo.py        (dalla cartella principale del repository)
Scrive docs/pedals/<pedale>/, docs/it/pedali/<pedale>/, docs/pedals/, docs/it/pedali/, docs/es|fr|de|pt/ e docs/sitemap.xml.
Lo stile è quello di docs/index.html.  Le pagine si rifanno ogni volta da qui: non modificarle a mano.
"""
import datetime, html, json, os, re

SITE = "https://francescorizzo-cyber.github.io/patchpilot/"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
TODAY = datetime.date.today().isoformat()
RELEASES = "https://github.com/francescorizzo-cyber/patchpilot/releases/latest"
PLAY = "https://play.google.com/store/apps/details?id=it.rizzo.patchpilot"

STYLE = re.search(r"<style>.*?</style>", open(os.path.join(ROOT, "index.html"), encoding="utf-8").read(), re.S).group(0)

# nome, tipo, basso
PEDALS = [
    ("Zoom MS-50G", "classic_t", False),
    ("Zoom MS-60B", "classic", True), ("Zoom MS-70CDR", "classic_t", False),
    ("Zoom G1on", "classic", False), ("Zoom G1Xon", "classic", False), ("Zoom B1on", "classic", True), ("Zoom B1Xon", "classic", True),
    ("Zoom G3", "classic", False), ("Zoom G3X", "classic", False), ("Zoom B3", "b3", True),
    ("Zoom MS-50G+", "plus_t", False), ("Zoom MS-60B+", "plus", True), ("Zoom MS-70CDR+", "plus", False),
    ("Zoom MS-80IR+", "plus", False), ("Zoom MS-200D+", "plus", False), ("Zoom MS-90LP+", "plus", False),
    ("Zoom G2 FOUR", "four", False), ("Zoom G2X FOUR", "four", False), ("Zoom B2 FOUR", "four", True),
    ("Zoom G1 FOUR", "fourc", False), ("Zoom G1X FOUR", "fourc", False), ("Zoom B1 FOUR", "fourc", True), ("Zoom B1X FOUR", "fourc", True),
    ("Zoom G3n", "fourc", False), ("Zoom G3Xn", "fourc", False), ("Zoom G5n", "fourc", False), ("Zoom B3n", "fourc", True),
    ("Zoom G6", "g6", False), ("Zoom G11", "g6s", False), ("Zoom B6", "g6s", True),   # (21/12/2026) G11 e B6 come il G6
    ("Boss Katana MkII", "brand", False), ("Boss GT-100", "brand", False), ("Boss GT-1000 / GT-1000CORE", "brand", False),
    ("Valeton GP-200", "brand", False), ("Boss Katana MkI", "brand_m", False), ("NUX Mighty Lite BT MkII", "brand_m", False),
    ("Line 6 HX Stomp", "midi", False),
]


def slug(name):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", name.lower().replace("+", " plus").replace("/", " "))).strip("-")


def short(name):
    return name.split(" / ")[0]


# ------------------------------------------------------------------ testi per tipo di pedale

CAP = {
    "en": {
        "classic_t": dict(rec="✅", read="✅ all 50 patches", backup="✅ all patches, at every connection", sets="✅ effects, switches and knobs in one go — it can also add or swap effects", tuner="—", status="💎 tried by the developer on a real pedal: it all works, saving included"),
        "b3": dict(rec="✅", read="✅ all patches, with the 3 effects and their names", backup="✅ all patches, at every connection", sets="✅ knobs, switches and effects live — it can also add or swap effects", tuner="—", status="💎 tried by the developer on a real pedal: it all works, saving included"),
        "g6": dict(rec="✅", read="✅ all patches", backup="✅ all patches, at first connection", sets="✅ knobs, switches and effects; adds, changes, moves and removes effects; renames and saves the patch in the pedal, moves and clears patches, bank names; output EQ, display, tuner, looper and drum machine from the chat", tuner="✅ type and calibration from the chat", status="💎 tried by the developer on a real pedal, with USB cable and Bluetooth (BTA-1) on Android and iPhone/iPad"),
        "g6s": dict(rec="✅", read="✅ all patches", backup="✅ all patches, at first connection", sets="✅ knobs, switches and effects; adds, changes, moves and removes effects; renames and saves the patch in the pedal, moves and clears patches, bank names; output EQ, display, tuner, looper and drum machine from the chat", tuner="✅ type and calibration from the chat", status="✅ same commands as the G6: USB cable or Bluetooth (BTA-1), on Android, iPhone/iPad and computer"),
        "classic": dict(rec="✅", read="✅ all patches", backup="✅ all patches, at every connection", sets="✅ effects, switches and knobs in one go — it can also add or swap effects", tuner="—", status="🧪 in test: works like the MS-50G, with a “send the log” button"),
        "plus": dict(rec="✅", read="✅ all patches", backup="✅ all patches, at first connection", sets="✅ knobs, switches and effects, one change at a time", tuner="✅", status="🧪 in test"),
        "plus_t": dict(rec="✅", read="✅ all patches", backup="✅ all patches, at first connection", sets="✅ knobs, switches and effects, one change at a time", tuner="✅", status="💎 tried by the developer on a real pedal"),
        "four": dict(rec="✅", read="✅ all patches", backup="✅ all patches, at first connection", sets="✅ knobs, switches and effects, one change at a time", tuner="✅", status="🧪 in test"),
        "fourc": dict(rec="✅", read="✅ all patches", backup="✅ all patches, at first connection", sets="✅ knobs, switches and effects, one change at a time", tuner="—", status="🧪 in test"),
        "g": dict(rec="choose it once", read="✅ all patches", backup="✅ all patches, at first connection", sets="✅ knobs, switches and effects, one change at a time", tuner="—", status="🧪 not yet tried on a real pedal"),
        "brand": dict(rec="✅", read="✅ the patch in use", backup="✅ the patch in use", sets="✅ knobs and switches, one change at a time", tuner="—", status="🧪 in test"),
        "brand_m": dict(rec="choose it once", read="✅ the patch in use", backup="✅ the patch in use", sets="✅ knobs and switches, one change at a time", tuner="—", status="🧪 in test"),
        "midi": dict(rec="—", read="—", backup="—", sets="patch change for each song of the setlist (standard MIDI)", tuner="—", status="standard MIDI"),
    },
    "it": {
        "classic_t": dict(rec="✅", read="✅ tutte le 50 patch", backup="✅ tutte le patch, a ogni collegamento", sets="✅ effetti, interruttori e manopole in un colpo — può anche aggiungere o sostituire effetti", tuner="—", status="💎 provato dallo sviluppatore su un pedale vero: funziona tutto, salvataggio compreso"),
        "b3": dict(rec="✅", read="✅ tutte le patch, con i 3 effetti e i loro nomi", backup="✅ tutte le patch, a ogni collegamento", sets="✅ manopole, interruttori ed effetti dal vivo — può anche aggiungere o sostituire effetti", tuner="—", status="💎 provato dallo sviluppatore su un pedale vero: funziona tutto, salvataggio compreso"),
        "g6": dict(rec="✅", read="✅ tutte le patch", backup="✅ tutte le patch, al primo collegamento", sets="✅ manopole, interruttori ed effetti; aggiunge, cambia, sposta e toglie effetti; rinomina e salva la patch nel pedale, sposta e svuota patch, nomi dei banchi; EQ di uscita, display, accordatore, looper e batteria dalla chat", tuner="✅ tipo e calibrazione dalla chat", status="💎 provato dallo sviluppatore su un pedale vero, col cavo USB e in Bluetooth (BTA-1) su Android e iPhone/iPad"),
        "g6s": dict(rec="✅", read="✅ tutte le patch", backup="✅ tutte le patch, al primo collegamento", sets="✅ manopole, interruttori ed effetti; aggiunge, cambia, sposta e toglie effetti; rinomina e salva la patch nel pedale, sposta e svuota patch, nomi dei banchi; EQ di uscita, display, accordatore, looper e batteria dalla chat", tuner="✅ tipo e calibrazione dalla chat", status="✅ stessi comandi del G6: cavo USB o Bluetooth (BTA-1), su Android, iPhone/iPad e computer"),
        "classic": dict(rec="✅", read="✅ tutte le patch", backup="✅ tutte le patch, a ogni collegamento", sets="✅ effetti, interruttori e manopole in un colpo — può anche aggiungere o sostituire effetti", tuner="—", status="🧪 in prova: funziona come l'MS-50G, con il pulsante «invia il registro»"),
        "plus": dict(rec="✅", read="✅ tutte le patch", backup="✅ tutte le patch, al primo collegamento", sets="✅ manopole, interruttori ed effetti, un cambio alla volta", tuner="✅", status="🧪 in prova"),

        "plus_t": dict(rec="✅", read="✅ tutte le patch", backup="✅ tutte le patch, al primo collegamento", sets="✅ manopole, interruttori ed effetti, un cambio alla volta", tuner="✅", status="💎 provato dallo sviluppatore su un pedale vero"),
        "four": dict(rec="✅", read="✅ tutte le patch", backup="✅ tutte le patch, al primo collegamento", sets="✅ manopole, interruttori ed effetti, un cambio alla volta", tuner="✅", status="🧪 in prova"),
        "fourc": dict(rec="✅", read="✅ tutte le patch", backup="✅ tutte le patch, al primo collegamento", sets="✅ manopole, interruttori ed effetti, un cambio alla volta", tuner="—", status="🧪 in prova"),
        "g": dict(rec="si sceglie una volta", read="✅ tutte le patch", backup="✅ tutte le patch, al primo collegamento", sets="✅ manopole, interruttori ed effetti, un cambio alla volta", tuner="—", status="🧪 non ancora provato su un pedale vero"),
        "brand": dict(rec="✅", read="✅ la patch in uso", backup="✅ la patch in uso", sets="✅ manopole e interruttori, un cambio alla volta", tuner="—", status="🧪 in prova"),
        "brand_m": dict(rec="si sceglie una volta", read="✅ la patch in uso", backup="✅ la patch in uso", sets="✅ manopole e interruttori, un cambio alla volta", tuner="—", status="🧪 in prova"),
        "midi": dict(rec="—", read="—", backup="—", sets="cambio patch per ogni brano della scaletta (MIDI standard)", tuner="—", status="MIDI standard"),
    },
}

T = {
    "en": dict(
        lang="en", home=SITE, list_url=SITE + "pedals/", list_dir="pedals", other="it",
        title="{m} editor for Android, Windows, Mac & Linux – AI tone assistant, patch backup | PedalChat",
        desc="Free {m} editor: PedalChat recognises your {m}, backs up your patches and sets the sound you describe — “warmer”, “more reverb”, “80s delay” — right on the pedal. The AI works offline for simple things and online for complex ones, in 13 languages, tone from a song. Android, Windows, macOS, Linux.",
        h1="{m} editor with AI: describe the sound",
        lead="Plug your <strong>{m}</strong> into your phone or computer with the USB cable: PedalChat recognises it, <strong>saves a backup</strong> and lets you <strong>describe the sound</strong> — <span class=say>warmer</span> <span class=say>more reverb</span> <span class=say>80s delay</span> — then sets it on the pedal. No menus, no manual.",
        lead_midi="PedalChat changes the patch of your <strong>{m}</strong> for every song of your setlist, with standard MIDI messages: in stage mode you see the song in big letters and the pedal follows.",
        bass=" A bass multi-effects pedal: the AI talks about lows, mids and highs just the same.",
        what="What PedalChat does on the {m}",
        rows=["Recognised by itself", "Reads the patches", "Automatic backup", "PedalChat sets the sound", "Tuner", "Status"],
        talk="Talk to it",
        talk_p="Write to the AI the way you'd talk to a guitarist friend: <span class=say>70s crunch</span> <span class=say>bright clean for arpeggios</span> <span class=say>too muddy</span> <span class=say>like before but cleaner</span>. Simple things are done by the <strong>offline AI</strong> on the phone, with no internet and for free; complex ones by the <strong>online AI</strong>. In 13 languages: <span class=say>more distorted</span> <span class=say>delay at 120 bpm, dotted eighths</span> <span class=say>turn off the chorus</span> <span class=say>delay mix to 30%</span>.",
        safe="Your saved sounds are never overwritten: PedalChat changes the patch in use, like turning the pedal's own knobs. Factory reset and file deletion are blocked forever.",
        dl="Download for Windows · Mac · Linux", android="Android: Google Play", more="Everything PedalChat does",
        others="🔜 Coming: they already connect and work in testing", all="All pedals: 5 tested on a real pedal, 30+ coming",
        faq=[("Is there an Android app for the {m}?", "Yes: PedalChat for Android recognises the {m} as soon as you plug in the USB-C / OTG cable, with the AI that sets the sound (offline for simple things, online for complex ones) and tone from a song. It is distributed only on Google Play; PedalChat also runs on Windows, macOS and Linux."),
             ("Can I back up my {m} patches?", "Yes. {backup}. The backup is a file with date and time that you can export and share."),
             ("Is PedalChat made by the pedal maker?", "No. PedalChat is an independent project, not affiliated with Zoom, Boss/Roland, Valeton, NUX or Line 6.")],
        list_title="Supported pedals: Zoom, Boss, Valeton, NUX, Line 6 – editor and AI tone assistant | PedalChat",
        list_desc="PedalChat pedals — tested on a real Zoom MS-50G, MS-50G+, MS-70CDR, B3 and G6, more coming: Zoom MultiStomp, MultiStomp+, G1on, G3, G1/B1 FOUR, G2 FOUR, G3n, G5n, G6, G11, B6, Boss Katana, GT-100, GT-1000, Valeton GP-200, NUX Mighty Lite, Line 6 HX Stomp. Editor, backup and AI tone assistant.",
        list_h1="Supported pedals", list_lead="Choose your pedal to see what PedalChat does with it.",
        home_name="PedalChat", indep="PedalChat is an independent project, not affiliated with ZOOM Corporation, Boss/Roland, Valeton, NUX or Line 6. Brand and model names are trademarks of their owners.",
    ),
    "it": dict(
        lang="it", home=SITE + "it/", list_url=SITE + "it/pedali/", list_dir="it/pedali", other="en",
        title="Editor {m} per Android, Windows, Mac e Linux – assistente del suono AI, backup patch | PedalChat",
        desc="Editor gratuito per {m}: PedalChat riconosce il tuo {m}, fa il backup delle patch e imposta il suono che descrivi — «più caldo», «più riverbero», «delay anni '80» — direttamente sul pedale. AI offline per le cose semplici e online per quelle complesse, in 13 lingue, suono da un brano. Android, Windows, macOS, Linux.",
        h1="Editor {m} con l'AI: descrivi il suono",
        lead="Collega il tuo <strong>{m}</strong> al telefono o al computer con il cavo USB: PedalChat lo riconosce, <strong>salva il backup</strong> e ti lascia <strong>descrivere il suono</strong> — <span class=say>più caldo</span> <span class=say>più riverbero</span> <span class=say>delay anni '80</span> — poi lo imposta sul pedale. Niente menu, niente manuale.",
        lead_midi="PedalChat cambia la patch del tuo <strong>{m}</strong> per ogni brano della scaletta, con i messaggi MIDI standard: in modalità palco vedi il brano a caratteri grandi e il pedale segue.",
        bass=" È un multieffetto per basso: l'AI parla di bassi, medi e alti allo stesso modo.",
        what="Cosa fa PedalChat sul {m}",
        rows=["Si riconosce da solo", "Legge le patch", "Backup automatico", "PedalChat imposta il suono", "Accordatore", "Stato"],
        talk="Parlagli",
        talk_p="Scrivi all'AI come parleresti a un amico chitarrista: <span class=say>crunch anni '70</span> <span class=say>pulito brillante per arpeggi</span> <span class=say>troppo impastato</span> <span class=say>come prima ma più pulito</span>. Le cose semplici le fa l'<strong>AI offline</strong> sul telefono, senza internet e gratis; quelle complesse l'<strong>AI online</strong>. In 13 lingue: <span class=say>più distorto</span> <span class=say>delay a 120 bpm ottavi puntati</span> <span class=say>spegni il chorus</span> <span class=say>Mix del delay al 30%</span>.",
        safe="I suoni che hai salvato non vengono mai sovrascritti: PedalChat cambia la patch in uso, come girare le manopole del pedale. Ripristino di fabbrica e cancellazione di file sono bloccati per sempre.",
        dl="Scarica per Windows · Mac · Linux", android="Android: Google Play", more="Tutto quello che fa PedalChat",
        others="🔜 In arrivo: si collegano già e funzionano in prova", all="Tutti i pedali: 5 provati su un pedale vero, oltre 30 in arrivo",
        faq=[("Esiste un'app Android per il {m}?", "Sì: PedalChat per Android riconosce il {m} appena colleghi il cavo USB-C / OTG, con l'AI che imposta il suono (offline per le cose semplici, online per quelle complesse) e il suono da un brano. Si scarica solo da Google Play; PedalChat funziona anche su Windows, macOS e Linux."),
             ("Posso fare il backup delle patch del {m}?", "Sì. {backup}. Il backup è un file con data e ora che puoi esportare e condividere."),
             ("PedalChat è fatto dal produttore del pedale?", "No. PedalChat è un progetto indipendente, non collegato a Zoom, Boss/Roland, Valeton, NUX o Line 6.")],
        list_title="Pedali supportati: Zoom, Boss, Valeton, NUX, Line 6 – editor e assistente del suono AI | PedalChat",
        list_desc="I pedali di PedalChat — provati su Zoom MS-50G, MS-50G+, MS-70CDR, B3 e G6 veri, altri in arrivo: Zoom MultiStomp, MultiStomp+, G1on, G3, G1/B1 FOUR, G2 FOUR, G3n, G5n, G6, G11, B6, Boss Katana, GT-100, GT-1000, Valeton GP-200, NUX Mighty Lite, Line 6 HX Stomp. Editor, backup e assistente del suono AI.",
        list_h1="Pedali supportati", list_lead="Scegli il tuo pedale per vedere cosa fa PedalChat.",
        home_name="PedalChat", indep="PedalChat è un progetto indipendente, non collegato a ZOOM Corporation, Boss/Roland, Valeton, NUX o Line 6. I nomi di marchi e modelli appartengono ai rispettivi proprietari.",
    ),
}

BACKUP_SENTENCE = {
    "en": {"b3": "PedalChat reads all the patches and saves a backup at every connection", "g6": "PedalChat reads all the patches and saves a backup at the first connection", "g6s": "PedalChat reads all the patches and saves a backup at the first connection", "classic_t": "PedalChat reads all 50 patches and saves a backup at every connection", "classic": "PedalChat reads all the patches and saves a backup at every connection",
           "plus": "At the first connection PedalChat reads all the patches and saves a backup", "plus_t": "At the first connection PedalChat reads all the patches and saves a backup", "four": "At the first connection PedalChat reads all the patches and saves a backup",
           "fourc": "At the first connection PedalChat reads all the patches and saves a backup", "g": "At the first connection PedalChat reads all the patches and saves a backup",
           "brand": "PedalChat saves the patch in use before changing it", "brand_m": "PedalChat saves the patch in use before changing it", "midi": "This pedal only receives patch changes, so there is nothing to back up"},
    "it": {"b3": "PedalChat legge tutte le patch e salva il backup a ogni collegamento", "g6": "PedalChat legge tutte le patch e salva il backup al primo collegamento", "g6s": "PedalChat legge tutte le patch e salva il backup al primo collegamento", "classic_t": "PedalChat legge tutte le 50 patch e salva il backup a ogni collegamento", "classic": "PedalChat legge tutte le patch e salva il backup a ogni collegamento",
           "plus": "Al primo collegamento PedalChat legge tutte le patch e salva il backup", "plus_t": "Al primo collegamento PedalChat legge tutte le patch e salva il backup", "four": "Al primo collegamento PedalChat legge tutte le patch e salva il backup",
           "fourc": "Al primo collegamento PedalChat legge tutte le patch e salva il backup", "g": "Al primo collegamento PedalChat legge tutte le patch e salva il backup",
           "brand": "PedalChat salva la patch in uso prima di cambiarla", "brand_m": "PedalChat salva la patch in uso prima di cambiarla", "midi": "Questo pedale riceve solo i cambi patch, quindi non c'è niente da salvare"},
}

import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagine_seo_lingue as _L
CAP.update(_L.CAP)
BACKUP_SENTENCE.update(_L.BACKUP_SENTENCE)
T.update(_L.T(SITE))
PEDAL_LANGS = ["en", "it", "es", "fr", "de", "pt"]
NAMES = {"en": "English", "it": "Italiano", "es": "Español", "fr": "Français", "de": "Deutsch", "pt": "Português"}


def pdir(lang):
    return T[lang]["list_dir"]


E = html.escape


def head(lang, title, desc, url, alternates, ld):
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
{alt}
<link rel="icon" href="{SITE}img/icona.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}img/pedalchat-og-en.jpg">
<meta property="og:site_name" content="PedalChat">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{STYLE}
</head>
<body>
"""


def nav(t, other_url, other_label):
    return (f'<nav><div class="in"><img src="{SITE}img/icona.png" width="30" height="30" alt=""><b>PEDALCHAT</b>'
            f'<a href="{t["home"]}">{"Home"}</a><a href="{t["list_url"]}">{t["list_h1"]}</a>'
            f'<a href="{SUONI.get(t.get("lang"), SUONI["en"])[0]}">{SUONI.get(t.get("lang"), SUONI["en"])[1]}</a>'
            f'<a href="{t["home"]}#senza-ai">{"AI"}</a><span class="sp"></span><a href="{other_url}">{other_label}</a></div></nav>\n')


# (23/12/2026) Link alle pagine «Suona come…» nella barra in alto
SUONI = {"en": (SITE + "sounds/", "Play like…"), "it": (SITE + "it/suoni/", "Suona come…"), "es": (SITE + "es/sonidos/", "Suena como…"),
         "fr": (SITE + "fr/sons/", "Joue comme…"), "de": (SITE + "de/sounds/", "Spiel wie…"), "pt": (SITE + "pt/timbres/", "Toque como…")}


# Offri un caffè (24/11/2026)
CAFFE = {'it': '☕ Ti è utile? <a href="https://buy.stripe.com/cNi9ASciv0DqdFK2rL63K05">Offri un caffè allo sviluppatore</a> (importo libero).', 'en': '☕ Useful to you? <a href="https://buy.stripe.com/cNi9ASciv0DqdFK2rL63K05">Buy the developer a coffee</a> (any amount).'}


def foot(t):
    caffe = CAFFE["it" if t.get("lang") == "it" else "en"]
    return (f'<footer><p class="caffe">{caffe}</p><p><a href="https://github.com/francescorizzo-cyber/patchpilot">GitHub</a> · <a href="{SITE}privacy.html">Privacy</a> · '
            f'<a href="mailto:autofonic.mixer@gmail.com">autofonic.mixer@gmail.com</a> · '
            f'<a href="{SITE}">English</a> · <a href="{SITE}it/">Italiano</a> · <a href="{SITE}es/">Español</a> · <a href="{SITE}fr/">Français</a> · '
            f'<a href="{SITE}de/">Deutsch</a> · <a href="{SITE}pt/">Português</a> · <a href="{SITE}nl/">Nederlands</a> · <a href="{SITE}pl/">Polski</a> · '
            f'<a href="{SITE}sv/">Svenska</a> · <a href="{SITE}da/">Dansk</a> · <a href="{SITE}hr/">Hrvatski</a> · <a href="{SITE}sl/">Slovenščina</a> · <a href="{SITE}ja/">日本語</a></p>'
            f'<p>{t["indep"]}<br>Made by Francesco Rizzo.</p></footer>\n</main>\n</body>\n</html>\n')


def app_ld(t, url, name_extra):
    return {"@type": "SoftwareApplication", "name": "PedalChat", "url": url,
            "operatingSystem": "Android, Windows, macOS, Linux", "applicationCategory": "MultimediaApplication",
            "applicationSubCategory": f"{name_extra} editor and AI tone assistant",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "downloadUrl": RELEASES, "author": {"@type": "Person", "name": "Francesco Rizzo"},
            "inLanguage": ["en", "it", "es", "fr", "de", "pt", "nl", "pl", "sv", "da", "sl", "hr", "ja"]}


def write(rel, text):
    path = os.path.join(ROOT, rel, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)


def pedal_page(lang, name, kind, bass):
    t, cap = T[lang], CAP[lang][kind]
    m = short(name)
    s = slug(name)
    url = SITE + pdir(lang) + "/" + s + "/"
    other = SITE + ("it/pedali/" if lang == "en" else "pedals/") + s + "/"
    faqs = [(q.format(m=m), a.format(m=m, backup=BACKUP_SENTENCE[lang][kind])) for q, a in t["faq"]]
    ld = {"@context": "https://schema.org", "@graph": [
        app_ld(t, url, m),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "PedalChat", "item": t["home"]},
            {"@type": "ListItem", "position": 2, "name": t["list_h1"], "item": t["list_url"]},
            {"@type": "ListItem", "position": 3, "name": name, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
    ]}
    alts = [(l, SITE + pdir(l) + "/" + s + "/") for l in PEDAL_LANGS] + [("x-default", SITE + "pedals/" + s + "/")]
    out = [head(lang, t["title"].format(m=m), t["desc"].format(m=m), url, alts, ld),
           nav(t, other, "Italiano" if lang == "en" else "English"),
           '<div class="hero"><div class="in">',
           f'<p class="k"><a href="{t["list_url"]}">{t["list_h1"]}</a> › {E(name)}</p>',
           f'<h1>{E(t["h1"].format(m=name))}</h1>',
           f'<p class="lead">{(t["lead_midi"] if kind == "midi" else t["lead"]).format(m=E(m))}{t["bass"] if bass else ""}</p>',
           f'<div class="btns"><a class="btn" href="{RELEASES}">{t["dl"]}</a><a class="btn o" href="{PLAY}">{t["android"]}</a><a class="btn o" href="{t["home"]}">{t["more"]}</a></div>',
           '</div></div>\n<main>',
           f'<h2>{E(t["what"].format(m=m))}</h2>',
           '<div class="tw"><table>']
    for label, key in zip(t["rows"], ["rec", "read", "backup", "sets", "tuner", "status"]):
        out.append(f'<tr><td><strong>{label}</strong></td><td>{cap[key]}</td></tr>')
    out.append('</table></div>')
    if kind != "midi":
        out += [f'<h2>{t["talk"]}</h2>', f'<p>{t["talk_p"]}</p>', f'<p class="note">🛡️ {t["safe"]}</p>']
    out.append('<h2>FAQ</h2>')
    for q, a in faqs:
        out.append(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>')
    out.append(f'<h2>{t["others"]}</h2><p>' + " · ".join(
        f'<a href="{t["list_url"]}{slug(n)}/">{E(n)}</a>' for n, _, _ in PEDALS if n != name) + "</p>")
    out.append(foot(t))
    out.insert(-1, '<p class="note">🌍 ' + " · ".join(f'<a href="{u}" hreflang="{l}">{NAMES[l]}</a>' for l, u in alts if l in NAMES) + '</p>')
    write(pdir(lang) + "/" + s, "\n".join(out))
    return url


# (11/12/2026, Francesco: «questa tabella falla carina») Pagina dei pedali a schede per famiglia, come la home:
# per ogni famiglia cosa fa PedalChat e i pedali come pastiglie (💎 provato su un pedale vero, 🧪 in prova, 🎛 MIDI).
FAMILIES = [
    ("classic", ["classic_t", "classic", "b3"]), ("plus", ["plus_t", "plus"]), ("g", ["g6", "g6s", "g"]),
    ("fourc", ["fourc"]), ("four", ["four"]), ("boss", None), ("other", None), ("midi", ["midi"]),
]
FAM_NAME = {
    "en": dict(classic="Zoom MultiStomp · G1on · G3 · B3", plus="Zoom MultiStomp +", g="Zoom G6 · G11 · B6", fourc="Zoom G1 FOUR · G3n · G5n · B3n", four="Zoom G2 FOUR · B2 FOUR", boss="Boss", other="Valeton · NUX", midi="Any MIDI pedal",
               legend="<strong>💎</strong> tried by the developer on a real pedal · <strong>✅</strong> supported · <strong>🧪</strong> in test: it already connects and works · <strong>🎛</strong> patch change via MIDI", tried="tried", intest="in test", pick="Tap your pedal to see everything it does."),
    "it": dict(classic="Zoom MultiStomp · G1on · G3 · B3", plus="Zoom MultiStomp +", g="Zoom G6 · G11 · B6", fourc="Zoom G1 FOUR · G3n · G5n · B3n", four="Zoom G2 FOUR · B2 FOUR", boss="Boss", other="Valeton · NUX", midi="Qualsiasi pedale MIDI",
               legend="<strong>💎</strong> provato dallo sviluppatore su un pedale vero · <strong>✅</strong> supportato · <strong>🧪</strong> in prova: si collega già e funziona · <strong>🎛</strong> cambio patch via MIDI", tried="provati", intest="in prova", pick="Tocca il tuo pedale per vedere tutto quello che fa."),
    "es": dict(classic="Zoom MultiStomp · G1on · G3 · B3", plus="Zoom MultiStomp +", g="Zoom G6 · G11 · B6", fourc="Zoom G1 FOUR · G3n · G5n · B3n", four="Zoom G2 FOUR · B2 FOUR", boss="Boss", other="Valeton · NUX", midi="Cualquier pedal MIDI",
               legend="<strong>💎</strong> probado por el desarrollador en un pedal real · <strong>✅</strong> compatible · <strong>🧪</strong> en prueba: ya se conecta y funciona · <strong>🎛</strong> cambio de patch por MIDI", tried="probados", intest="en prueba", pick="Toca tu pedal para ver todo lo que hace."),
    "fr": dict(classic="Zoom MultiStomp · G1on · G3 · B3", plus="Zoom MultiStomp +", g="Zoom G6 · G11 · B6", fourc="Zoom G1 FOUR · G3n · G5n · B3n", four="Zoom G2 FOUR · B2 FOUR", boss="Boss", other="Valeton · NUX", midi="Toute pédale MIDI",
               legend="<strong>💎</strong> testé par le développeur sur une vraie pédale · <strong>✅</strong> compatible · <strong>🧪</strong> en test : se connecte déjà et fonctionne · <strong>🎛</strong> changement de patch en MIDI", tried="testées", intest="en test", pick="Touche ta pédale pour voir tout ce qu'il fait."),
    "de": dict(classic="Zoom MultiStomp · G1on · G3 · B3", plus="Zoom MultiStomp +", g="Zoom G6 · G11 · B6", fourc="Zoom G1 FOUR · G3n · G5n · B3n", four="Zoom G2 FOUR · B2 FOUR", boss="Boss", other="Valeton · NUX", midi="Jedes MIDI-Pedal",
               legend="<strong>💎</strong> vom Entwickler an einem echten Pedal getestet · <strong>✅</strong> unterstützt · <strong>🧪</strong> im Test: verbindet sich schon und funktioniert · <strong>🎛</strong> Patchwechsel per MIDI", tried="getestet", intest="im Test", pick="Tippe auf dein Pedal, um alles zu sehen, was es kann."),
    "pt": dict(classic="Zoom MultiStomp · G1on · G3 · B3", plus="Zoom MultiStomp +", g="Zoom G6 · G11 · B6", fourc="Zoom G1 FOUR · G3n · G5n · B3n", four="Zoom G2 FOUR · B2 FOUR", boss="Boss", other="Valeton · NUX", midi="Qualquer pedal MIDI",
               legend="<strong>💎</strong> testado pelo desenvolvedor num pedal real · <strong>✅</strong> compatível · <strong>🧪</strong> em teste: já liga e funciona · <strong>🎛</strong> troca de patch por MIDI", tried="testados", intest="em teste", pick="Toque no seu pedal para ver tudo o que ele faz."),
}
LIST_CSS = ("<style>.chips a{font-size:14px;padding:5px 12px;border-radius:99px;border:1px solid var(--line);color:var(--text);text-decoration:none;white-space:nowrap}"
            ".chips a.cD{border-color:#2fd3c0;background:#2fd3c024;font-weight:700}.chips a.cV{border-color:#45b86e88}.chips a.cU{border-color:#ffb54788}"
            ".chips a:hover{background:#ffffff14}.fcard .what{color:var(--muted);font-size:14px;margin:6px 0 10px}.fcard .cnt{font-size:13px;color:var(--muted);white-space:nowrap}"
            ".legend{background:linear-gradient(120deg,#2fd3c01f,#ffb5471a);border:1px solid #2fd3c055;border-radius:14px;padding:12px 16px}</style>")


def list_page(lang):
    t = T[lang]
    F = FAM_NAME.get(lang, FAM_NAME["en"])
    url = t["list_url"]
    other = SITE + ("it/pedali/" if lang == "en" else "pedals/")
    ld = {"@context": "https://schema.org", "@graph": [app_ld(t, url, "Zoom, Boss, Valeton, NUX"),
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": url + slug(n) + "/"} for i, (n, _, _) in enumerate(PEDALS)]}]}
    alts = [(l, SITE + pdir(l) + "/") for l in PEDAL_LANGS] + [("x-default", SITE + "pedals/")]
    out = [head(lang, t["list_title"], t["list_desc"], url, alts, ld).replace("</head>", LIST_CSS + "\n</head>"), nav(t, other, "Italiano" if lang == "en" else "English"),
           f'<div class="hero"><div class="in"><h1>{t["list_h1"]}</h1><p class="lead">{F["pick"]}</p></div></div>\n<main>',
           f'<p class="legend">{F["legend"]}</p>', '<div class="fam">']
    for key, kinds in FAMILIES:
        if kinds is None:
            boss = key == "boss"
            peds = [p for p in PEDALS if p[1] in ("brand", "brand_m") and p[0].startswith("Boss") == boss]
        else:
            peds = [p for p in PEDALS if p[1] in kinds]
        if not peds:
            continue
        chips, tried = [], 0
        for n, kind, _ in peds:
            st = CAP[lang][kind]["status"]
            if kind == "midi": cls, ic = "cU", "🎛"
            elif st.startswith("💎"): cls, ic = "cD", "💎"; tried += 1
            elif st.startswith("✅"): cls, ic = "cD", "✅"
            else: cls, ic = "cV", "🧪"
            chips.append(f'<a class="{cls}" href="{url}{slug(n)}/">{ic} {E(short(n).replace("Zoom ", "").replace("Boss ", "").replace("Valeton ", "").replace("NUX ", ""))}</a>')
        what = CAP[lang][peds[0][1]]["sets"]
        cnt = (f'{tried} 💎 · ' if tried else "") + (f'{len(peds) - tried} {F["intest"]}' if key != "midi" and len(peds) > tried else "")
        full = " full" if tried else ""
        out.append(f'<div class="fcard{full}"><div class="ft"><b>{F[key]}</b><span class="cnt">{cnt}</span></div>'
                   f'<p class="what">{what}</p><div class="chips">{"".join(chips)}</div></div>')
    out += ['</div>', foot(t)]
    write(t["list_dir"], "\n".join(out))
    return url


# ------------------------------------------------------------------ pagine per lingua (dalla scheda dello store)

LANG_PAGES = {
    "es": dict(name="Español", h="Editor para pedales multiefectos con IA", dl="Descargar para Windows · Mac · Linux", android="Android: muy pronto en Google Play", pedals="Pedales compatibles",
               title="PedalChat – editor de pedales Zoom, Boss, Valeton, NUX con IA: di el sonido y se ajusta en el pedal", sec="Español"),
    "fr": dict(name="Français", h="Éditeur de pédales multi-effets avec IA", dl="Télécharger pour Windows · Mac · Linux", android="Android : bientôt sur Google Play", pedals="Pédales compatibles",
               title="PedalChat – éditeur pour pédales Zoom, Boss, Valeton, NUX avec IA : décris le son, il se règle sur la pédale", sec="Français"),
    "de": dict(name="Deutsch", h="Editor für Multieffektpedale mit KI", dl="Download für Windows · Mac · Linux", android="Android: bald bei Google Play", pedals="Unterstützte Pedale",
               title="PedalChat – Editor für Zoom-, Boss-, Valeton- und NUX-Pedale mit KI: Sound beschreiben, das Pedal stellt sich ein", sec="Deutsch"),
    "pt": dict(name="Português", h="Editor de pedaleiras multiefeitos com IA", dl="Baixar para Windows · Mac · Linux", android="Android: em breve no Google Play", pedals="Pedaleiras compatíveis",
               title="PedalChat – editor de pedaleiras Zoom, Boss, Valeton, NUX com IA: diga o som e ele se ajusta na pedaleira", sec="Português"),
    # (27/11/2026) Nuove lingue, come l'app
    "nl": dict(name="Nederlands", h="Editor voor multi-effectpedalen met AI", dl="Download voor Windows · Linux", android="Android: binnenkort op Google Play", pedals="Ondersteunde pedalen",
               title="PedalChat – editor voor Zoom-, Boss-, Valeton- en NUX-pedalen met AI: beschrijf de sound, het pedaal stelt zich in", sec="Nederlands"),
    "pl": dict(name="Polski", h="Edytor multiefektów gitarowych z AI", dl="Pobierz dla Windows · Linux", android="Android: wkrótce w Google Play", pedals="Obsługiwane urządzenia",
               title="PedalChat – edytor efektów Zoom, Boss, Valeton, NUX z AI: opisz brzmienie, a efekt ustawi się sam", sec="Polski"),
    "sv": dict(name="Svenska", h="Redigerare för multieffektpedaler med AI", dl="Ladda ner för Windows · Linux", android="Android: snart på Google Play", pedals="Pedaler som stöds",
               title="PedalChat – redigerare för Zoom-, Boss-, Valeton- och NUX-pedaler med AI: beskriv ljudet, pedalen ställer in sig", sec="Svenska"),
    "da": dict(name="Dansk", h="Editor til multieffektpedaler med AI", dl="Download til Windows · Linux", android="Android: snart på Google Play", pedals="Understøttede pedaler",
               title="PedalChat – editor til Zoom-, Boss-, Valeton- og NUX-pedaler med AI: beskriv lyden, pedalen indstiller sig", sec="Dansk"),
    "hr": dict(name="Hrvatski", h="Uređivač multiefekt pedala s AI-jem", dl="Preuzmi za Windows · Linux", android="Android: uskoro na Google Playu", pedals="Podržani pedali",
               title="PedalChat – uređivač Zoom, Boss, Valeton i NUX pedala s AI-jem: opiši zvuk, pedal se sam podesi", sec="Hrvatski"),
    "sl": dict(name="Slovenščina", h="Urejevalnik multiefektnih pedalov z AI", dl="Prenos za Windows · Linux", android="Android: kmalu na Google Play", pedals="Podprti pedali",
               title="PedalChat – urejevalnik pedalov Zoom, Boss, Valeton in NUX z AI: opiši zvok, pedal se nastavi sam", sec="Slovenščina"),
    "ja": dict(name="日本語", h="AI搭載マルチエフェクター・エディター", dl="Windows · Linux 版をダウンロード", android="Android：まもなく Google Play で公開", pedals="対応ペダル",
               title="PedalChat – Zoom・Boss・Valeton・NUX ペダル用AIエディター：欲しい音を伝えるとペダルが自動設定", sec="日本語"),
}

# (27/11/2026) Video, screenshot Android e invito ai tester, in ogni lingua
EXTRA = {
    "es": ("Mira cómo funciona: igual con todos los pedales que se conectan", "🙋 ¿Tienes un pedal Zoom, Boss, Valeton o NUX? Hazte tester: 5 minutos y la versión completa gratis."),
    "fr": ("Regarde comment ça marche : pareil avec toutes les pédales qui se connectent", "🙋 Tu as une pédale Zoom, Boss, Valeton ou NUX ? Deviens testeur : 5 minutes et la version complète offerte."),
    "de": ("So funktioniert es: genauso mit allen Pedalen, die sich verbinden", "🙋 Du hast ein Zoom-, Boss-, Valeton- oder NUX-Pedal? Werde Tester: 5 Minuten und die Vollversion gratis."),
    "pt": ("Vê como funciona: igual com todos os pedais que se ligam", "🙋 Tens um pedal Zoom, Boss, Valeton ou NUX? Torna-te tester: 5 minutos e a versão completa de oferta."),
    "nl": ("Zo werkt het: hetzelfde met alle pedalen die verbinden", "🙋 Heb je een Zoom-, Boss-, Valeton- of NUX-pedaal? Word tester: 5 minuten en de volledige versie gratis."),
    "pl": ("Zobacz, jak to działa: tak samo z każdym podłączanym efektem", "🙋 Masz efekt Zoom, Boss, Valeton lub NUX? Zostań testerem: 5 minut i pełna wersja w prezencie."),
    "sv": ("Så fungerar det: likadant med alla pedaler som kan anslutas", "🙋 Har du en Zoom-, Boss-, Valeton- eller NUX-pedal? Bli testare: 5 minuter och fullversionen gratis."),
    "da": ("Sådan virker det: det samme med alle pedaler, der kan tilsluttes", "🙋 Har du en Zoom-, Boss-, Valeton- eller NUX-pedal? Bliv tester: 5 minutter og den fulde version gratis."),
    "hr": ("Pogledaj kako radi: jednako sa svim pedalima koji se spajaju", "🙋 Imaš Zoom, Boss, Valeton ili NUX pedal? Postani tester: 5 minuta i puna verzija na poklon."),
    "sl": ("Poglej, kako deluje: enako z vsemi pedali, ki se povežejo", "🙋 Imaš pedal Zoom, Boss, Valeton ali NUX? Postani preizkuševalec: 5 minut in polna različica v dar."),
    "ja": ("動作を見る：接続できるすべてのペダルで同じように使えます", "🙋 Zoom・Boss・Valeton・NUX のペダルをお持ちですか？テスターになると、5分でフルバージョンを無料でプレゼント。"),
}
VIDEO = "ArSkYng9zXE"
TESTS = "https://github.com/francescorizzo-cyber/patchpilot/blob/main/TEST.md#english"


def store_text(code):
    """(27/11/2026) Descrizione breve e completa della scheda Play 0.9.3 in quella lingua (tools/scheda_store_0.9.3.json)."""
    d = json.load(open(os.path.join(os.path.dirname(__file__), "scheda_store_0.9.3.json"), encoding="utf-8"))[code]
    return d["short"], d["full"]


def md_to_html(text):
    out, items = [], []
    def flush():
        if items:
            out.append("<ul>" + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>")
            items.clear()
    for line in text.split("\n"):
        l = line.strip()
        if not l:
            flush(); continue
        if l.startswith("•"):
            items.append(l[1:].strip()); continue
        flush()
        if re.match(r"^[^\w\s«»\"'(„“”「]{1,3}\s+\S", l) and l.upper() == l:
            out.append(f"<h2>{E(l)}</h2>")
        else:
            out.append(f"<p>{E(l)}</p>")
    flush()
    return "\n".join(out)


def lang_page(code):
    # (10/12/2026) La pagina di ogni lingua è la pagina inglese tradotta: tools/pagina_tradotta.py + tools/traduzioni/
    import pagina_tradotta
    return pagina_tradotta.build(code)[0]


def lang_page_vecchia(code):
    d = LANG_PAGES[code]
    short_d, full = store_text(code)
    url = SITE + code + "/"
    alts = [("en", SITE), ("it", SITE + "it/")] + [(c, SITE + c + "/") for c in LANG_PAGES] + [("x-default", SITE)]
    ld = {"@context": "https://schema.org", **app_ld(None, url, "Zoom, Boss, Valeton, NUX"), "description": short_d, "inLanguage": code}
    plist = SITE + pdir(code) + "/" if code in T else SITE + "pedals/"
    t = dict(home=url, list_url=plist, list_h1=d["pedals"], indep="Zoom, Boss, Valeton, NUX, Line 6: trademarks of their owners. PedalChat is an independent project.")
    out = [head(code, d["title"], short_d, url, alts, ld), nav(t, SITE, "English"),
           f'<div class="hero"><div class="in"><p class="k">{d["h"]}</p><h1>{E(short_d)}</h1>',
           f'<div class="btns"><a class="btn" href="{RELEASES}">{d["dl"]}</a><a class="btn o" href="{PLAY}">Android: Google Play</a><a class="btn o" href="{plist}">{d["pedals"]}</a></div>',
           f'<img class="shot" src="{SITE}img/patchpilot-zoom-pedal-editor-windows-mac-linux.jpg" width="1100" height="800" alt="PedalChat"></div></div>\n<main>',
           f'<h2>▶️ {E(EXTRA[code][0])}</h2><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{VIDEO}" title="PedalChat" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div>',
           f'<div class="gal"><figure><img src="{SITE}img/android-092-chat-en.jpg" width="540" height="960" loading="lazy" alt="PedalChat Android"></figure>'
           f'<figure><img src="{SITE}img/android-092-fx-en.jpg" width="540" height="960" loading="lazy" alt="PedalChat Android"></figure></div>',
           f'<p class="note"><a href="{TESTS}"><strong>{E(EXTRA[code][1])}</strong></a></p>',
           md_to_html(full), foot(t)]
    write(code, "\n".join(out))
    return url


def sitemap(urls):
    rows = "\n".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n')


if __name__ == "__main__":
    urls = [SITE, SITE + "it/"]
    urls += [lang_page(c) for c in LANG_PAGES]
    for lang in PEDAL_LANGS:
        urls.append(list_page(lang))
        urls += [pedal_page(lang, n, k, b) for n, k, b in PEDALS]
    urls += [SITE + "libreria/", SITE + "it/libreria/", SITE + "privacy.html"]
    import pagine_suoni                      # (23/12/2026) pagine «Suona come…»
    urls += pagine_suoni.all_pages()
    sitemap(urls)
    print(len(urls), "pagine nella sitemap")

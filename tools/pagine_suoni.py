"""Pagine «Suona come…» (23/12/2026, Francesco: «patch degli artisti pronte»): una per artista e per lingua.

I suoni vengono dalle regole dell'AI offline di PedalChat (LocalCoach.kt, gruppo «Chitarristi»): i dati sono in
tools/suoni_dati.json (nome, descrizione e comando di esempio in ogni lingua).  Le pagine si rifanno da qui:
le chiama tools/pagine_seo.py, che le mette anche nella sitemap.  Non modificarle a mano.
"""
import json, os, re

import pagine_seo as P

E = P.E
SITE = P.SITE
DATI = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "suoni_dati.json"), encoding="utf-8"))
LANGS = ["en", "it", "es", "fr", "de", "pt"]
DIRS = {"en": "sounds", "it": "it/suoni", "es": "es/sonidos", "fr": "fr/sons", "de": "de/sounds", "pt": "pt/timbres"}
PEDALS = "Zoom MultiStomp, MS+, G6, G11, B6, G1/G3/G5, Boss Katana, GT-1000, Valeton GP-5, GP-50, GP-200, Mooer GE200 Pro"

S = {
    "en": dict(title="{n} guitar tone on your multi-effects pedal (Zoom, Boss, Valeton) – set by AI | PedalChat",
               desc="Get a {n}-style guitar tone on your Zoom, Boss, Valeton or Mooer multi-effects: in PedalChat tap “{ex}” and the AI sets it on the pedal. Then refine it in your own words.",
               h1="{n}-style tone on your multi-effects pedal", how="How to get it with PedalChat",
               steps=["Connect your pedal to your phone or computer (USB cable or Bluetooth).", "Open the chat and tap <strong>⭐ Guitarists › {ex}</strong> — or just write <span class=say>{ex}</span>.", "PedalChat sets drive, EQ, delay and reverb on your pedal. Then refine: <span class=say>more delay</span> <span class=say>less gain</span> <span class=say>warmer</span>."],
               works="Works on " + PEDALS + " and more.", note="A starting point in the style of {n}, built with the effects your pedal has. PedalChat is not affiliated with the artist.",
               others="Other sounds", list_h1="Play like…: guitar tones of famous players", list_title="Guitar tones of famous players for multi-effects pedals (Zoom, Boss, Valeton) | PedalChat",
               list_desc="Gilmour, Hendrix, Slash, The Edge, Van Halen, Metallica and more: tap a name in PedalChat and the AI sets that guitar tone on your Zoom, Boss, Valeton or Mooer pedal.",
               list_lead="Tap a name in PedalChat and the AI sets that tone on your pedal. Here is what each one sounds like.", dl="Download PedalChat", android="Google Play", ios="App Store"),
    "it": dict(title="Suono di {n} sul tuo multieffetto (Zoom, Boss, Valeton) – impostato dall'AI | PedalChat",
               desc="Il suono di chitarra alla {n} sul tuo multieffetto Zoom, Boss, Valeton o Mooer: in PedalChat tocca «{ex}» e l'AI lo imposta sul pedale. Poi lo rifinisci a parole.",
               h1="Il suono alla {n} sul tuo multieffetto", how="Come ottenerlo con PedalChat",
               steps=["Collega il pedale al telefono o al computer (cavo USB o Bluetooth).", "Apri la chat e tocca <strong>⭐ Chitarristi › {ex}</strong> — oppure scrivi <span class=say>{ex}</span>.", "PedalChat imposta drive, EQ, delay e riverbero sul pedale. Poi rifinisci: <span class=say>più delay</span> <span class=say>meno gain</span> <span class=say>più caldo</span>."],
               works="Funziona su " + PEDALS + " e altri.", note="Un punto di partenza nello stile di {n}, costruito con gli effetti che ha il tuo pedale. PedalChat non è collegato all'artista.",
               others="Altri suoni", list_h1="Suona come…: i suoni dei chitarristi famosi", list_title="I suoni dei chitarristi famosi per il tuo multieffetto (Zoom, Boss, Valeton) | PedalChat",
               list_desc="Gilmour, Hendrix, Slash, The Edge, Ligabue, Pino Daniele, Måneskin e altri: tocca un nome in PedalChat e l'AI imposta quel suono sul tuo pedale Zoom, Boss, Valeton o Mooer.",
               list_lead="Tocca un nome in PedalChat e l'AI imposta quel suono sul tuo pedale. Ecco com'è ognuno.", dl="Scarica PedalChat", android="Google Play", ios="App Store"),
    "es": dict(title="Sonido de {n} en tu multiefectos (Zoom, Boss, Valeton) – ajustado por IA | PedalChat",
               desc="El sonido de guitarra estilo {n} en tu multiefectos Zoom, Boss, Valeton o Mooer: en PedalChat toca «{ex}» y la IA lo ajusta en el pedal. Luego lo afinas con tus palabras.",
               h1="Sonido estilo {n} en tu multiefectos", how="Cómo conseguirlo con PedalChat",
               steps=["Conecta el pedal al celular o a la computadora (cable USB o Bluetooth).", "Abre el chat y toca <strong>⭐ Guitarristas › {ex}</strong> — o escribe <span class=say>{ex}</span>.", "PedalChat ajusta drive, EQ, delay y reverb en el pedal. Luego afina: <span class=say>más delay</span> <span class=say>menos gain</span> <span class=say>más cálido</span>."],
               works="Funciona con " + PEDALS + " y más.", note="Un punto de partida al estilo de {n}, hecho con los efectos de tu pedal. PedalChat no está afiliado al artista.",
               others="Otros sonidos", list_h1="Suena como…: los sonidos de guitarristas famosos", list_title="Sonidos de guitarristas famosos para tu multiefectos (Zoom, Boss, Valeton) | PedalChat",
               list_desc="Gilmour, Hendrix, Slash, The Edge, Santana y más: toca un nombre en PedalChat y la IA ajusta ese sonido en tu pedal Zoom, Boss, Valeton o Mooer.",
               list_lead="Toca un nombre en PedalChat y la IA ajusta ese sonido en tu pedal. Así suena cada uno.", dl="Descarga PedalChat", android="Google Play", ios="App Store"),
    "fr": dict(title="Son de {n} sur ton multi-effets (Zoom, Boss, Valeton) – réglé par l'IA | PedalChat",
               desc="Le son de guitare façon {n} sur ton multi-effets Zoom, Boss, Valeton ou Mooer : dans PedalChat touche « {ex} » et l'IA le règle sur la pédale. Puis affine-le avec tes mots.",
               h1="Le son façon {n} sur ton multi-effets", how="Comment l'obtenir avec PedalChat",
               steps=["Branche la pédale au téléphone ou à l'ordinateur (câble USB ou Bluetooth).", "Ouvre le chat et touche <strong>⭐ Guitaristes › {ex}</strong> — ou écris <span class=say>{ex}</span>.", "PedalChat règle drive, EQ, delay et reverb sur la pédale. Puis affine : <span class=say>plus de delay</span> <span class=say>moins de gain</span> <span class=say>plus chaud</span>."],
               works="Fonctionne avec " + PEDALS + " et d'autres.", note="Un point de départ dans le style de {n}, construit avec les effets de ta pédale. PedalChat n'est pas lié à l'artiste.",
               others="Autres sons", list_h1="Joue comme… : les sons des guitaristes célèbres", list_title="Les sons des guitaristes célèbres pour ton multi-effets (Zoom, Boss, Valeton) | PedalChat",
               list_desc="Gilmour, Hendrix, Slash, The Edge, Van Halen et d'autres : touche un nom dans PedalChat et l'IA règle ce son sur ta pédale Zoom, Boss, Valeton ou Mooer.",
               list_lead="Touche un nom dans PedalChat et l'IA règle ce son sur ta pédale. Voici à quoi ressemble chacun.", dl="Télécharger PedalChat", android="Google Play", ios="App Store"),
    "de": dict(title="{n}-Gitarrensound auf deinem Multieffekt (Zoom, Boss, Valeton) – von der KI eingestellt | PedalChat",
               desc="Der Gitarrensound im Stil von {n} auf deinem Zoom-, Boss-, Valeton- oder Mooer-Multieffekt: in PedalChat „{ex}“ antippen und die KI stellt ihn am Pedal ein. Dann mit eigenen Worten verfeinern.",
               h1="Sound im Stil von {n} auf deinem Multieffekt", how="So geht's mit PedalChat",
               steps=["Verbinde das Pedal mit Handy oder Computer (USB-Kabel oder Bluetooth).", "Öffne den Chat und tippe <strong>⭐ Gitarristen › {ex}</strong> — oder schreib <span class=say>{ex}</span>.", "PedalChat stellt Drive, EQ, Delay und Hall am Pedal ein. Dann verfeinern: <span class=say>mehr Delay</span> <span class=say>weniger Gain</span> <span class=say>wärmer</span>."],
               works="Funktioniert mit " + PEDALS + " und mehr.", note="Ein Ausgangspunkt im Stil von {n}, gebaut mit den Effekten deines Pedals. PedalChat ist nicht mit dem Künstler verbunden.",
               others="Weitere Sounds", list_h1="Spiel wie…: die Sounds berühmter Gitarristen", list_title="Sounds berühmter Gitarristen für dein Multieffekt (Zoom, Boss, Valeton) | PedalChat",
               list_desc="Gilmour, Hendrix, Slash, The Edge, Van Halen und mehr: tippe in PedalChat auf einen Namen und die KI stellt diesen Sound an deinem Zoom-, Boss-, Valeton- oder Mooer-Pedal ein.",
               list_lead="Tippe in PedalChat auf einen Namen und die KI stellt den Sound am Pedal ein. So klingt jeder.", dl="PedalChat herunterladen", android="Google Play", ios="App Store"),
    "pt": dict(title="Timbre de {n} na sua pedaleira (Zoom, Boss, Valeton) – ajustado pela IA | PedalChat",
               desc="O timbre de guitarra estilo {n} na sua pedaleira Zoom, Boss, Valeton ou Mooer: no PedalChat toque em “{ex}” e a IA ajusta no pedal. Depois refine com suas palavras.",
               h1="Timbre estilo {n} na sua pedaleira", how="Como conseguir com o PedalChat",
               steps=["Conecte o pedal ao celular ou ao computador (cabo USB ou Bluetooth).", "Abra o chat e toque em <strong>⭐ Guitarristas › {ex}</strong> — ou escreva <span class=say>{ex}</span>.", "O PedalChat ajusta drive, EQ, delay e reverb no pedal. Depois refine: <span class=say>mais delay</span> <span class=say>menos gain</span> <span class=say>mais quente</span>."],
               works="Funciona com " + PEDALS + " e outros.", note="Um ponto de partida no estilo de {n}, montado com os efeitos do seu pedal. O PedalChat não tem ligação com o artista.",
               others="Outros timbres", list_h1="Toque como…: os timbres de guitarristas famosos", list_title="Timbres de guitarristas famosos para a sua pedaleira (Zoom, Boss, Valeton) | PedalChat",
               list_desc="Gilmour, Hendrix, Slash, The Edge, Santana e outros: toque num nome no PedalChat e a IA ajusta esse timbre no seu pedal Zoom, Boss, Valeton ou Mooer.",
               list_lead="Toque num nome no PedalChat e a IA ajusta esse timbre no seu pedal. Veja como é cada um.", dl="Baixar o PedalChat", android="Google Play", ios="App Store"),
}
APPSTORE = "https://apps.apple.com/app/id6842989316"


def slug(n):
    n = n.replace("å", "a").replace("Å", "A").replace("/", "")
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", n.lower())).strip("-")


def url(lang, n=None):
    return SITE + DIRS[lang] + "/" + (slug(n) + "/" if n else "")


def tdesc(d, lang):
    s = d[lang] or d["en"]
    return s.split(":", 1)[1].strip() if ":" in s else s


def page(lang, d):
    t, base = S[lang], P.T[lang if lang in P.T else "en"]
    n, ex = d["name"], d["ex"][lang] or d["ex"]["en"]
    u = url(lang, n)
    alts = [(l, url(l, n)) for l in LANGS] + [("x-default", url("en", n))]
    ld = {"@context": "https://schema.org", "@graph": [
        P.app_ld(base, u, n + " tone"),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "PedalChat", "item": base["home"]},
            {"@type": "ListItem", "position": 2, "name": t["list_h1"], "item": url(lang)},
            {"@type": "ListItem", "position": 3, "name": n, "item": u}]},
        {"@type": "HowTo", "name": t["h1"].format(n=n), "step": [{"@type": "HowToStep", "text": re.sub("<[^>]+>", "", s.format(ex=ex))} for s in t["steps"]]},
    ]}
    out = [P.head(lang, t["title"].format(n=n), t["desc"].format(n=n, ex=ex), u, alts, ld),
           P.nav(base, url("it" if lang != "it" else "en", n), "Italiano" if lang != "it" else "English"),
           '<div class="hero"><div class="in">',
           f'<p class="k"><a href="{url(lang)}">{E(t["list_h1"])}</a> › {E(n)}</p>',
           f'<h1>{E(t["h1"].format(n=n))}</h1>',
           f'<p class="lead"><strong>{E(n)}</strong>: {E(tdesc(d, lang))}</p>',
           f'<div class="btns"><a class="btn" href="{P.PLAY}">{t["android"]}</a><a class="btn o" href="{APPSTORE}">{t["ios"]}</a><a class="btn o" href="{P.RELEASES}">Windows · Mac · Linux</a></div>',
           '</div></div>\n<main>',
           f'<h2>{E(t["how"])}</h2><ol>' + "".join(f"<li>{s.format(ex=E(ex))}</li>" for s in t["steps"]) + "</ol>",
           f'<p>{E(t["works"])}</p>',
           f'<p class="note">🎸 {E(t["note"].format(n=n))}</p>',
           f'<h2>{E(t["others"])}</h2><p class="chips">' + " ".join(f'<a href="{url(lang, o["name"])}">{E(o["name"])}</a>' for o in DATI if o["name"] != n) + "</p>"]
    out.append('<p class="note">🌍 ' + " · ".join(f'<a href="{v}" hreflang="{l}">{P.NAMES[l]}</a>' for l, v in alts if l in P.NAMES) + "</p>")
    out.append(P.foot(base))
    P.write(DIRS[lang] + "/" + slug(n), "\n".join(out))
    return u


def index(lang):
    t, base = S[lang], P.T[lang if lang in P.T else "en"]
    u = url(lang)
    alts = [(l, url(l)) for l in LANGS] + [("x-default", url("en"))]
    ld = {"@context": "https://schema.org", "@graph": [P.app_ld(base, u, "guitar tones"),
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": url(lang, d["name"]), "name": d["name"]} for i, d in enumerate(DATI)]}]}
    out = [P.head(lang, t["list_title"], t["list_desc"], u, alts, ld),
           P.nav(base, url("it" if lang != "it" else "en"), "Italiano" if lang != "it" else "English"),
           '<div class="hero"><div class="in">', f'<h1>{E(t["list_h1"])}</h1>', f'<p class="lead">{E(t["list_lead"])}</p>',
           f'<div class="btns"><a class="btn" href="{P.PLAY}">{t["android"]}</a><a class="btn o" href="{APPSTORE}">{t["ios"]}</a><a class="btn o" href="{P.RELEASES}">Windows · Mac · Linux</a></div>',
           '</div></div>\n<main><div class="tw"><table>']
    for d in DATI:
        out.append(f'<tr><td><a href="{url(lang, d["name"])}"><strong>{E(d["name"])}</strong></a></td><td>{E(tdesc(d, lang))}</td></tr>')
    out.append("</table></div>")
    out.append('<p class="note">🌍 ' + " · ".join(f'<a href="{v}" hreflang="{l}">{P.NAMES[l]}</a>' for l, v in alts if l in P.NAMES) + "</p>")
    out.append(P.foot(base))
    P.write(DIRS[lang], "\n".join(out))
    return u


def all_pages():
    urls = []
    for lang in LANGS:
        urls.append(index(lang))
        urls += [page(lang, d) for d in DATI]
    return urls


if __name__ == "__main__":
    print(len(all_pages()), "pagine «Suona come…»")

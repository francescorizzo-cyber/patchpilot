"""(29/11/2026) Pagine dei pedali anche in spagnolo, francese, tedesco e portoghese. Usato da pagine_seo.py."""


def _cap(all50, allp, every, first, inuse, one, sets_classic, sets_change, sets_brand, choose, tested, intest_classic, intest, nottried, midi_sets, midi):
    c = dict(rec="✅", read=f"✅ {allp}", backup=f"✅ {allp}, {first}", sets=f"✅ {sets_change}", tuner="—", status=f"🧪 {intest}")
    return {
        "classic_t": dict(c, read=f"✅ {all50}", backup=f"✅ {allp}, {every}", sets=f"✅ {sets_classic}", status=f"✅ {tested}"),
        "classic": dict(c, backup=f"✅ {allp}, {every}", sets=f"✅ {sets_classic}", status=f"🧪 {intest_classic}"),
        "plus": dict(c, tuner="✅"), "four": dict(c, tuner="✅"), "fourc": dict(c),
        "g": dict(c, rec=choose, status=f"🧪 {nottried}"),
        "brand": dict(c, read=f"✅ {inuse}", backup=f"✅ {inuse}", sets=f"✅ {sets_brand}"),
        "brand_m": dict(c, rec=choose, read=f"✅ {inuse}", backup=f"✅ {inuse}", sets=f"✅ {sets_brand}"),
        "midi": dict(rec="—", read="—", backup="—", sets=midi_sets, tuner="—", status=midi),
    }


# (10/12/2026) diamanti (provati dallo sviluppatore), B3 e G6 provato da un tester
_EXTRA = {
    "es": dict(dia="probado por el desarrollador en un pedal real: funciona todo, guardado incluido", dia_b3="probado por el desarrollador en un pedal real",
               b3_read="todos los patches, con los 3 efectos y sus nombres", b3_sets="potenciómetros, interruptores y efectos en directo — también puede añadir o cambiar efectos",
               g6_sets="potenciómetros, interruptores y efectos; añade, cambia, mueve y quita efectos; renombra y guarda el patch en el pedal, mueve y vacía patches, nombres de bancos; EQ de salida, pantalla, afinador, looper y caja de ritmos desde el chat",
               g6s_status="mismos comandos que el G6: cable USB o Bluetooth (BTA-1), en Android, iPhone/iPad y ordenador", g6_status="probado por el desarrollador en un pedal real, con cable USB y Bluetooth (BTA-1) en Android e iPhone/iPad"),
    "fr": dict(dia="testé par le développeur sur une vraie pédale : tout fonctionne, sauvegarde comprise", dia_b3="testé par le développeur sur une vraie pédale",
               b3_read="tous les patchs, avec les 3 effets et leurs noms", b3_sets="potards, interrupteurs et effets en direct — il peut aussi ajouter ou remplacer des effets",
               g6_sets="potards, interrupteurs et effets ; ajoute, change, déplace et retire des effets ; renomme et enregistre le patch dans la pédale, déplace et vide des patchs, noms des banques ; EQ de sortie, écran, accordeur, looper et boîte à rythmes depuis le chat",
               g6s_status="mêmes commandes que le G6 : câble USB ou Bluetooth (BTA-1), sur Android, iPhone/iPad et ordinateur", g6_status="testé par le développeur sur une vraie pédale, en câble USB et en Bluetooth (BTA-1) sur Android et iPhone/iPad"),
    "de": dict(dia="vom Entwickler am echten Pedal getestet: alles funktioniert, Speichern inklusive", dia_b3="vom Entwickler am echten Pedal getestet",
               b3_read="alle Patches, mit den 3 Effekten und ihren Namen", b3_sets="Regler, Schalter und Effekte live — kann auch Effekte hinzufügen oder tauschen",
               g6_sets="Regler, Schalter und Effekte; fügt Effekte hinzu, tauscht, verschiebt und entfernt sie; benennt den Patch um und speichert ihn im Pedal, verschiebt und leert Patches, Banknamen; Ausgangs-EQ, Display, Stimmgerät, Looper und Drumcomputer aus dem Chat",
               g6s_status="dieselben Befehle wie beim G6: USB-Kabel oder Bluetooth (BTA-1), auf Android, iPhone/iPad und Computer", g6_status="vom Entwickler am echten Pedal getestet, per USB-Kabel und Bluetooth (BTA-1) auf Android und iPhone/iPad"),
    "pt": dict(dia="testado pelo desenvolvedor em uma pedaleira real: tudo funciona, salvamento incluído", dia_b3="testado pelo desenvolvedor em uma pedaleira real",
               b3_read="todos os patches, com os 3 efeitos e seus nomes", b3_sets="knobs, chaves e efeitos ao vivo — também pode adicionar ou trocar efeitos",
               g6_sets="knobs, chaves e efeitos; adiciona, troca, move e remove efeitos; renomeia e salva o patch na pedaleira, move e esvazia patches, nomes dos bancos; EQ de saída, visor, afinador, looper e bateria pelo chat",
               g6s_status="mesmos comandos do G6: cabo USB ou Bluetooth (BTA-1), no Android, iPhone/iPad e computador", g6_status="testado pelo desenvolvedor em uma pedaleira real, com cabo USB e Bluetooth (BTA-1) no Android e iPhone/iPad"),
}

CAP = {
    "es": _cap("los 50 patches", "todos los patches", "en cada conexión", "en la primera conexión", "el patch en uso", None,
               "efectos, interruptores y potenciómetros de una vez — también puede añadir o cambiar efectos",
               "potenciómetros, interruptores y efectos, un cambio cada vez", "potenciómetros e interruptores, un cambio cada vez",
               "se elige una vez", "probado en un pedal real (firmware 3.10)", "en prueba: funciona como el MS-50G, con el botón «enviar el registro»",
               "en prueba", "aún no probado en un pedal real", "cambio de patch para cada canción del setlist (MIDI estándar)", "MIDI estándar"),
    "fr": _cap("les 50 patchs", "tous les patchs", "à chaque connexion", "à la première connexion", "le patch en cours", None,
               "effets, interrupteurs et potards en une fois — il peut aussi ajouter ou remplacer des effets",
               "potards, interrupteurs et effets, un changement à la fois", "potards et interrupteurs, un changement à la fois",
               "à choisir une fois", "testé sur une vraie pédale (firmware 3.10)", "en test : fonctionne comme la MS-50G, avec le bouton « envoyer le journal »",
               "en test", "pas encore testé sur une vraie pédale", "changement de patch pour chaque morceau de la setlist (MIDI standard)", "MIDI standard"),
    "de": _cap("alle 50 Patches", "alle Patches", "bei jeder Verbindung", "bei der ersten Verbindung", "der aktive Patch", None,
               "Effekte, Schalter und Regler auf einmal — kann auch Effekte hinzufügen oder tauschen",
               "Regler, Schalter und Effekte, eine Änderung nach der anderen", "Regler und Schalter, eine Änderung nach der anderen",
               "einmal auswählen", "an einem echten Pedal getestet (Firmware 3.10)", "im Test: funktioniert wie das MS-50G, mit der Taste „Protokoll senden“",
               "im Test", "noch nicht an einem echten Pedal getestet", "Patch-Wechsel für jeden Song der Setlist (Standard-MIDI)", "Standard-MIDI"),
    "pt": _cap("os 50 patches", "todos os patches", "a cada conexão", "na primeira conexão", "o patch em uso", None,
               "efeitos, chaves e knobs de uma vez — também pode adicionar ou trocar efeitos",
               "knobs, chaves e efeitos, uma mudança por vez", "knobs e chaves, uma mudança por vez",
               "escolha uma vez", "testado em uma pedaleira real (firmware 3.10)", "em teste: funciona como a MS-50G, com o botão «enviar o registro»",
               "em teste", "ainda não testado em uma pedaleira real", "troca de patch para cada música do setlist (MIDI padrão)", "MIDI padrão"),
}


for _l, _x in _EXTRA.items():
    _c = CAP[_l]
    _c["classic_t"] = dict(_c["classic_t"], status=f"💎 {_x['dia']}")
    _c["b3"] = dict(_c["classic"], read=f"✅ {_x['b3_read']}", sets=f"✅ {_x['b3_sets']}", status=f"💎 {_x['dia']}")
    _c["g6"] = dict(_c["plus"], tuner="✅", sets=f"✅ {_x['g6_sets']}", status=f"💎 {_x['g6_status']}")
    _c["g6s"] = dict(_c["g6"], rec="✅", status=f"✅ {_x['g6s_status']}")      # (21/12/2026) G11 e B6 come il G6
    _c["plus_t"] = dict(_c["plus"], status=f"💎 {_x['dia_b3']}")      # (10/12/2026) MS-50G+ in mano a Francesco


def _bk(all50, allp_every, first, inuse, midi):
    return {"classic_t": all50, "classic": allp_every, "b3": allp_every, "g6": first, "g6s": first, "plus": first, "plus_t": first, "four": first, "fourc": first, "g": first,
            "brand": inuse, "brand_m": inuse, "midi": midi}


BACKUP_SENTENCE = {
    "es": _bk("PedalChat lee los 50 patches y guarda una copia de seguridad en cada conexión", "PedalChat lee todos los patches y guarda una copia de seguridad en cada conexión",
              "En la primera conexión PedalChat lee todos los patches y guarda una copia de seguridad", "PedalChat guarda el patch en uso antes de cambiarlo",
              "Este pedal solo recibe cambios de patch, así que no hay nada que guardar"),
    "fr": _bk("PedalChat lit les 50 patchs et enregistre une sauvegarde à chaque connexion", "PedalChat lit tous les patchs et enregistre une sauvegarde à chaque connexion",
              "À la première connexion PedalChat lit tous les patchs et enregistre une sauvegarde", "PedalChat enregistre le patch en cours avant de le modifier",
              "Cette pédale reçoit seulement les changements de patch, il n'y a donc rien à sauvegarder"),
    "de": _bk("PedalChat liest alle 50 Patches und speichert bei jeder Verbindung ein Backup", "PedalChat liest alle Patches und speichert bei jeder Verbindung ein Backup",
              "Bei der ersten Verbindung liest PedalChat alle Patches und speichert ein Backup", "PedalChat speichert den aktiven Patch, bevor er ihn ändert",
              "Dieses Pedal empfängt nur Patch-Wechsel, es gibt also nichts zu sichern"),
    "pt": _bk("O PedalChat lê os 50 patches e salva um backup a cada conexão", "O PedalChat lê todos os patches e salva um backup a cada conexão",
              "Na primeira conexão o PedalChat lê todos os patches e salva um backup", "O PedalChat salva o patch em uso antes de alterá-lo",
              "Esta pedaleira só recebe trocas de patch, então não há nada para salvar"),
}

SAY = lambda *w: " ".join(f"<span class=say>{x}</span>" for x in w)


def T(SITE):
    return {
        "es": dict(
            lang="es", home=SITE + "es/", list_url=SITE + "es/pedales/", list_dir="es/pedales",
            title="Editor {m} para Android, Windows, Mac y Linux – asistente de sonido con IA, copia de patches | PedalChat",
            desc="Editor gratuito para {m}: PedalChat reconoce tu {m}, guarda una copia de tus patches y ajusta el sonido que describes — «más cálido», «más reverb», «delay de los 80» — directamente en el pedal. IA offline para lo simple y online para lo complejo, en 13 idiomas, sonido de una canción. Android, Windows, macOS, Linux.",
            h1="Editor {m} con IA: describe el sonido",
            lead="Conecta tu <strong>{m}</strong> al móvil o al ordenador con el cable USB: PedalChat lo reconoce, <strong>guarda una copia</strong> y te deja <strong>describir el sonido</strong> — " + SAY("más cálido", "más reverb", "delay de los 80") + " — y lo ajusta en el pedal. Sin menús, sin manual.",
            lead_midi="PedalChat cambia el patch de tu <strong>{m}</strong> para cada canción del setlist, con mensajes MIDI estándar: en modo escenario ves la canción en letras grandes y el pedal la sigue.",
            bass=" Es un multiefectos para bajo: la IA habla de graves, medios y agudos igual.",
            what="Qué hace PedalChat con el {m}",
            rows=["Se reconoce solo", "Lee los patches", "Copia automática", "PedalChat ajusta el sonido", "Afinador", "Estado"],
            talk="Háblale",
            talk_p="Escribe a la IA como le hablarías a un amigo guitarrista: " + SAY("crunch de los 70", "limpio brillante para arpegios", "demasiado empastado", "como antes pero más limpio") + ". Lo simple lo hace la <strong>IA offline</strong> en el móvil, sin internet y gratis; lo complejo, la <strong>IA online</strong>. En 13 idiomas: " + SAY("más distorsión", "delay a 120 bpm con corcheas con puntillo", "apaga el chorus", "mezcla del delay al 30%") + ".",
            safe="Tus sonidos guardados nunca se sobrescriben: PedalChat cambia el patch en uso, como girar los potenciómetros del pedal. El reseteo de fábrica y el borrado de archivos están bloqueados para siempre.",
            dl="Descargar para Windows · Mac · Linux", android="Android: Google Play", more="Todo lo que hace PedalChat",
            others="🔜 En camino: ya se conectan y funcionan en prueba",
            faq=[("¿Hay una app Android para el {m}?", "Sí: PedalChat para Android reconoce el {m} en cuanto conectas el cable USB-C / OTG, con la IA que ajusta el sonido (offline para lo simple, online para lo complejo) y el sonido de una canción. Se descarga solo desde Google Play; PedalChat también funciona en Windows, macOS y Linux."),
                 ("¿Puedo hacer copia de los patches del {m}?", "Sí. {backup}. La copia es un archivo con fecha y hora que puedes exportar y compartir."),
                 ("¿PedalChat es del fabricante del pedal?", "No. PedalChat es un proyecto independiente, sin relación con Zoom, Boss/Roland, Valeton, NUX o Line 6.")],
            list_title="Pedales compatibles: Zoom, Boss, Valeton, NUX, Line 6 – editor y asistente de sonido con IA | PedalChat",
            list_desc="Los pedales de PedalChat — probados en Zoom MS-50G, MS-50G+, MS-70CDR, B3 y G6 reales, más en camino: Zoom MultiStomp, MultiStomp+, G1on, G3, G1/B1 FOUR, G2 FOUR, G3n, G5n, G6, G11, B6, Boss Katana, GT-100, GT-1000, Valeton GP-200, NUX Mighty Lite, Line 6 HX Stomp. Editor, copia de patches y asistente de sonido con IA.",
            list_h1="Pedales compatibles", list_lead="Elige tu pedal para ver qué hace PedalChat con él.",
            indep="PedalChat es un proyecto independiente, sin relación con ZOOM Corporation, Boss/Roland, Valeton, NUX o Line 6. Los nombres de marcas y modelos pertenecen a sus propietarios.",
        ),
        "fr": dict(
            lang="fr", home=SITE + "fr/", list_url=SITE + "fr/pedales/", list_dir="fr/pedales",
            title="Éditeur {m} pour Android, Windows, Mac et Linux – assistant de son IA, sauvegarde des patchs | PedalChat",
            desc="Éditeur gratuit pour {m} : PedalChat reconnaît ta {m}, sauvegarde tes patchs et règle le son que tu décris — « plus chaud », « plus de reverb », « delay années 80 » — directement sur la pédale. IA hors ligne pour le simple et en ligne pour le complexe, en 13 langues, son d'un morceau. Android, Windows, macOS, Linux.",
            h1="Éditeur {m} avec IA : décris le son",
            lead="Branche ta <strong>{m}</strong> au téléphone ou à l'ordinateur avec le câble USB : PedalChat la reconnaît, <strong>fait une sauvegarde</strong> et te laisse <strong>décrire le son</strong> — " + SAY("plus chaud", "plus de reverb", "delay années 80") + " — puis le règle sur la pédale. Pas de menus, pas de manuel.",
            lead_midi="PedalChat change le patch de ta <strong>{m}</strong> pour chaque morceau de la setlist, avec des messages MIDI standard : en mode scène tu vois le morceau en grand et la pédale suit.",
            bass=" C'est un multi-effets pour basse : l'IA parle de graves, médiums et aigus de la même façon.",
            what="Ce que fait PedalChat avec la {m}",
            rows=["Reconnue toute seule", "Lit les patchs", "Sauvegarde automatique", "PedalChat règle le son", "Accordeur", "État"],
            talk="Parle-lui",
            talk_p="Écris à l'IA comme tu parlerais à un ami guitariste : " + SAY("crunch années 70", "clean brillant pour arpèges", "trop brouillon", "comme avant mais plus clair") + ". Le simple, c'est l'<strong>IA hors ligne</strong> sur le téléphone, sans internet et gratuite ; le complexe, l'<strong>IA en ligne</strong>. En 13 langues : " + SAY("plus de distorsion", "delay à 120 bpm en croches pointées", "coupe le chorus", "mix du delay à 30 %") + ".",
            safe="Tes sons enregistrés ne sont jamais écrasés : PedalChat modifie le patch en cours, comme tourner les potards de la pédale. Réinitialisation d'usine et suppression de fichiers sont bloquées pour toujours.",
            dl="Télécharger pour Windows · Mac · Linux", android="Android : Google Play", more="Tout ce que fait PedalChat",
            others="🔜 À venir : elles se connectent déjà et fonctionnent en test",
            faq=[("Existe-t-il une app Android pour la {m} ?", "Oui : PedalChat pour Android reconnaît la {m} dès que tu branches le câble USB-C / OTG, avec l'IA qui règle le son (hors ligne pour le simple, en ligne pour le complexe) et le son d'un morceau. Elle se télécharge uniquement sur Google Play ; PedalChat fonctionne aussi sur Windows, macOS et Linux."),
                 ("Puis-je sauvegarder les patchs de la {m} ?", "Oui. {backup}. La sauvegarde est un fichier daté que tu peux exporter et partager."),
                 ("PedalChat est-il fait par le fabricant de la pédale ?", "Non. PedalChat est un projet indépendant, sans lien avec Zoom, Boss/Roland, Valeton, NUX ou Line 6.")],
            list_title="Pédales compatibles : Zoom, Boss, Valeton, NUX, Line 6 – éditeur et assistant de son IA | PedalChat",
            list_desc="Les pédales de PedalChat — testées sur de vraies Zoom MS-50G, MS-50G+, MS-70CDR, B3 et G6, d'autres à venir : Zoom MultiStomp, MultiStomp+, G1on, G3, G1/B1 FOUR, G2 FOUR, G3n, G5n, G6, G11, B6, Boss Katana, GT-100, GT-1000, Valeton GP-200, NUX Mighty Lite, Line 6 HX Stomp. Éditeur, sauvegarde et assistant de son IA.",
            list_h1="Pédales compatibles", list_lead="Choisis ta pédale pour voir ce que PedalChat fait avec elle.",
            indep="PedalChat est un projet indépendant, sans lien avec ZOOM Corporation, Boss/Roland, Valeton, NUX ou Line 6. Les noms de marques et de modèles appartiennent à leurs propriétaires.",
        ),
        "de": dict(
            lang="de", home=SITE + "de/", list_url=SITE + "de/pedale/", list_dir="de/pedale",
            title="{m} Editor für Android, Windows, Mac und Linux – KI-Sound-Assistent, Patch-Backup | PedalChat",
            desc="Kostenloser Editor für das {m}: PedalChat erkennt dein {m}, sichert deine Patches und stellt den Sound ein, den du beschreibst — „wärmer“, „mehr Hall“, „80er-Delay“ — direkt am Pedal. Offline-KI für Einfaches, Online-KI für Komplexes, in 13 Sprachen, Sound aus einem Song. Android, Windows, macOS, Linux.",
            h1="{m} Editor mit KI: beschreib den Sound",
            lead="Verbinde dein <strong>{m}</strong> per USB-Kabel mit Handy oder Computer: PedalChat erkennt es, <strong>speichert ein Backup</strong> und lässt dich <strong>den Sound beschreiben</strong> — " + SAY("wärmer", "mehr Hall", "80er-Delay") + " — und stellt ihn am Pedal ein. Keine Menüs, kein Handbuch.",
            lead_midi="PedalChat wechselt den Patch deines <strong>{m}</strong> für jeden Song der Setlist, mit Standard-MIDI-Befehlen: im Bühnenmodus siehst du den Song in großer Schrift und das Pedal folgt.",
            bass=" Ein Bass-Multieffekt: die KI spricht genauso über Tiefen, Mitten und Höhen.",
            what="Was PedalChat mit dem {m} macht",
            rows=["Wird selbst erkannt", "Liest die Patches", "Automatisches Backup", "PedalChat stellt den Sound ein", "Stimmgerät", "Status"],
            talk="Sprich mit ihm",
            talk_p="Schreib der KI so, wie du mit einem Gitarristen-Freund reden würdest: " + SAY("70er-Crunch", "brillanter Clean-Sound für Arpeggios", "zu matschig", "wie vorher, aber klarer") + ". Einfaches erledigt die <strong>Offline-KI</strong> auf dem Handy, ohne Internet und kostenlos; Komplexes die <strong>Online-KI</strong>. In 13 Sprachen: " + SAY("mehr Verzerrung", "Delay 120 bpm, punktierte Achtel", "Chorus aus", "Delay-Mix auf 30 %") + ".",
            safe="Deine gespeicherten Sounds werden nie überschrieben: PedalChat ändert den aktiven Patch, wie wenn du an den Reglern des Pedals drehst. Werksreset und Löschen von Dateien sind für immer gesperrt.",
            dl="Download für Windows · Mac · Linux", android="Android: Google Play", more="Alles, was PedalChat kann",
            others="🔜 In Arbeit: verbinden sich schon und laufen im Test",
            faq=[("Gibt es eine Android-App für das {m}?", "Ja: PedalChat für Android erkennt das {m}, sobald du das USB-C- / OTG-Kabel einsteckst, mit der KI, die den Sound einstellt (offline für Einfaches, online für Komplexes), und dem Sound aus einem Song. Es gibt die App nur bei Google Play; PedalChat läuft auch unter Windows, macOS und Linux."),
                 ("Kann ich die Patches des {m} sichern?", "Ja. {backup}. Das Backup ist eine Datei mit Datum und Uhrzeit, die du exportieren und teilen kannst."),
                 ("Ist PedalChat vom Hersteller des Pedals?", "Nein. PedalChat ist ein unabhängiges Projekt, ohne Verbindung zu Zoom, Boss/Roland, Valeton, NUX oder Line 6.")],
            list_title="Unterstützte Pedale: Zoom, Boss, Valeton, NUX, Line 6 – Editor und KI-Sound-Assistent | PedalChat",
            list_desc="Die Pedale von PedalChat — an echten Zoom MS-50G, MS-50G+, MS-70CDR, B3 und G6 getestet, weitere in Arbeit: Zoom MultiStomp, MultiStomp+, G1on, G3, G1/B1 FOUR, G2 FOUR, G3n, G5n, G6, G11, B6, Boss Katana, GT-100, GT-1000, Valeton GP-200, NUX Mighty Lite, Line 6 HX Stomp. Editor, Backup und KI-Sound-Assistent.",
            list_h1="Unterstützte Pedale", list_lead="Wähle dein Pedal und sieh, was PedalChat damit macht.",
            indep="PedalChat ist ein unabhängiges Projekt, ohne Verbindung zu ZOOM Corporation, Boss/Roland, Valeton, NUX oder Line 6. Marken- und Modellnamen gehören ihren Inhabern.",
        ),
        "pt": dict(
            lang="pt", home=SITE + "pt/", list_url=SITE + "pt/pedais/", list_dir="pt/pedais",
            title="Editor {m} para Android, Windows, Mac e Linux – assistente de timbre com IA, backup de patches | PedalChat",
            desc="Editor gratuito para {m}: o PedalChat reconhece sua {m}, faz backup dos seus patches e ajusta o timbre que você descreve — «mais quente», «mais reverb», «delay anos 80» — direto na pedaleira. IA offline para o simples e online para o complexo, em 13 idiomas, timbre de uma música. Android, Windows, macOS, Linux.",
            h1="Editor {m} com IA: descreva o timbre",
            lead="Conecte sua <strong>{m}</strong> ao celular ou ao computador com o cabo USB: o PedalChat a reconhece, <strong>faz um backup</strong> e deixa você <strong>descrever o timbre</strong> — " + SAY("mais quente", "mais reverb", "delay anos 80") + " — e ajusta na pedaleira. Sem menus, sem manual.",
            lead_midi="O PedalChat troca o patch da sua <strong>{m}</strong> para cada música do setlist, com mensagens MIDI padrão: no modo palco você vê a música em letras grandes e a pedaleira acompanha.",
            bass=" É uma pedaleira para baixo: a IA fala de graves, médios e agudos do mesmo jeito.",
            what="O que o PedalChat faz com a {m}",
            rows=["Reconhecida sozinha", "Lê os patches", "Backup automático", "O PedalChat ajusta o timbre", "Afinador", "Status"],
            talk="Converse com ela",
            talk_p="Escreva para a IA como você falaria com um amigo guitarrista: " + SAY("crunch anos 70", "limpo brilhante para arpejos", "embolado demais", "como antes, mas mais limpo") + ". O simples é feito pela <strong>IA offline</strong> no celular, sem internet e de graça; o complexo, pela <strong>IA online</strong>. Em 13 idiomas: " + SAY("mais distorção", "delay a 120 bpm em colcheias pontuadas", "desliga o chorus", "mix do delay em 30%") + ".",
            safe="Seus timbres salvos nunca são sobrescritos: o PedalChat altera o patch em uso, como girar os knobs da pedaleira. Reset de fábrica e exclusão de arquivos estão bloqueados para sempre.",
            dl="Baixar para Windows · Mac · Linux", android="Android: Google Play", more="Tudo o que o PedalChat faz",
            others="🔜 A caminho: já se conectam e funcionam em teste",
            faq=[("Existe um app Android para a {m}?", "Sim: o PedalChat para Android reconhece a {m} assim que você conecta o cabo USB-C / OTG, com a IA que ajusta o timbre (offline para o simples, online para o complexo) e o timbre de uma música. Ele está só no Google Play; o PedalChat também funciona no Windows, macOS e Linux."),
                 ("Posso fazer backup dos patches da {m}?", "Sim. {backup}. O backup é um arquivo com data e hora que você pode exportar e compartilhar."),
                 ("O PedalChat é do fabricante da pedaleira?", "Não. O PedalChat é um projeto independente, sem ligação com Zoom, Boss/Roland, Valeton, NUX ou Line 6.")],
            list_title="Pedaleiras compatíveis: Zoom, Boss, Valeton, NUX, Line 6 – editor e assistente de timbre com IA | PedalChat",
            list_desc="As pedaleiras do PedalChat — testadas em Zoom MS-50G, MS-50G+, MS-70CDR, B3 e G6 reais, mais a caminho: Zoom MultiStomp, MultiStomp+, G1on, G3, G1/B1 FOUR, G2 FOUR, G3n, G5n, G6, G11, B6, Boss Katana, GT-100, GT-1000, Valeton GP-200, NUX Mighty Lite, Line 6 HX Stomp. Editor, backup e assistente de timbre com IA.",
            list_h1="Pedaleiras compatíveis", list_lead="Escolha sua pedaleira para ver o que o PedalChat faz com ela.",
            indep="O PedalChat é um projeto independente, sem ligação com ZOOM Corporation, Boss/Roland, Valeton, NUX ou Line 6. Os nomes de marcas e modelos pertencem aos seus donos.",
        ),
    }

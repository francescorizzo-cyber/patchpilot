"""(10/12/2026, Francesco: «allinea i siti, tutto il sito») Pagina principale in ogni lingua = pagina inglese tradotta.

tools/traduzioni/en.json è l'elenco dei testi della pagina inglese (docs/index.html), nell'ordine in cui compaiono;
tools/traduzioni/<lingua>.json ha le traduzioni per indice ("12": "…") più "_title" e "_desc".  Un testo senza
traduzione resta in inglese.  Così quando cambia la pagina inglese basta tradurre i testi nuovi."""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "docs")
SITE = "https://francescorizzo-cyber.github.io/patchpilot/"


def segments(body):
    parts = re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', body, flags=re.S)
    return parts


def build(code):
    en = json.load(open(os.path.join(HERE, "traduzioni", "en.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(HERE, "traduzioni", code + ".json"), encoding="utf-8"))
    m = {s: tr[str(i)] for i, s in enumerate(en) if str(i) in tr and tr[str(i)] != "="}
    page = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    b0 = page.index("<body")
    head, body = page[:b0], page[b0:]
    parts = segments(body)
    for i, p in enumerate(parts):
        if not p or p.startswith("<"):
            # link relativi: la pagina sta una cartella più in basso
            if p.startswith("<a ") or p.startswith("<img ") or p.startswith("<iframe "):
                parts[i] = re.sub(r'\b(href|src)="(?!https?:|#|/|mailto:|\.\./|data:)([^"]*)"', r'\1="../\2"', p)
            continue
        s = p.strip()
        if s in m:
            parts[i] = p.replace(s, m[s], 1)
    body = "".join(parts)
    # elenco pedali nella lingua, dove esiste (stessi nomi delle pagine)
    loc = {"es": "es/pedales", "fr": "fr/pedales", "de": "de/pedale", "pt": "pt/pedais"}.get(code)
    if loc:
        body = body.replace(SITE + "pedals/", SITE + loc + "/").replace('href="../pedals/', f'href="../../{loc}/'.replace("../../" + code + "/", "../"))
    # «Italiano» nel menu: dalla pagina tradotta l'altra lingua è l'inglese
    body = body.replace('<a href="../it/">Italiano</a>', '<a href="../">English</a>', 1)
    head = head.replace('<html lang="en">', f'<html lang="{code}">')
    url = SITE + code + "/"
    head = head.replace(f'<link rel="canonical" href="{SITE}">', f'<link rel="canonical" href="{url}">')
    head = head.replace(f'<meta property="og:url" content="{SITE}">', f'<meta property="og:url" content="{url}">')
    head = re.sub(r'(<link rel="icon" href=")(?!https?:|\.\./)', r'\1../', head)
    if tr.get("_title"):
        t = html.escape(tr["_title"], quote=True)
        head = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", head, flags=re.S)
        head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + t.replace("\\", "\\\\"), head)
    if tr.get("_desc"):
        d = html.escape(tr["_desc"], quote=True)
        head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + d.replace("\\", "\\\\"), head)
        head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + d.replace("\\", "\\\\"), head)
    out = os.path.join(ROOT, code, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(head + body)
    missing = [i for i, s in enumerate(en) if str(i) not in tr]
    return url, missing


if __name__ == "__main__":
    import sys
    for c in sys.argv[1:]:
        u, miss = build(c)
        print(c, u, "testi lasciati in inglese:", len(miss))

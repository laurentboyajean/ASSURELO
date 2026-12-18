#!/usr/bin/env python3
"""Recopie les données de taux.json dans le HTML statique du site Assurelo.

Pourquoi : la page affiche les taux et les articles avec JavaScript. Les robots
qui ne lancent pas JavaScript (une partie des robots d'IA) ne verraient sinon
que des cases vides. Ce script écrit les mêmes contenus directement dans
index.html, met à jour la date de sitemap.xml, le JSON-LD et la partie
« taux » de llms.txt. Au chargement, le JavaScript de la page réécrit ces zones
à l'identique : rien ne change pour le visiteur.

Usage (après chaque mise à jour de taux.json) :  python3 maj_page.py
Le script ne touche qu'aux zones prévues ; en cas d'anomalie il s'arrête
sans rien écrire.
"""
import json, math, os, re, sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

ICI = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(ICI, f)
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
NNBSP, NBSP = "\u202f", "\u00a0"


def esc(s):
    s = "" if s is None else str(s)
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;").replace("'", "&#39;"))


def url(u):
    return esc(u) if re.match(r"^https://", str(u or "")) else "#"


def num(v, d=2):
    q = Decimal(float(v)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    neg = q < 0
    ent, _, dec = f"{abs(q):f}".partition(".")
    groupes = []
    while len(ent) > 3:
        groupes.insert(0, ent[-3:]); ent = ent[:-3]
    groupes.insert(0, ent)
    s = NNBSP.join(groupes) + ("," + dec if d else "")
    return ("-" if neg else "") + s


pc = lambda v: num(v) + NBSP + "%"
eur = lambda v: num(math.floor(v + 0.5), 0) + NBSP + "€"
signed = lambda v: ("+" if v >= 0 else "−") + num(abs(v)) + " pt"
ext = lambda h, t: f'<a href="{url(h)}" target="_blank" rel="noopener">{esc(t)}</a>'


def day(s):
    y, m, d = (int(x) for x in str(s).split("-"))
    return f"{d} {MOIS[m - 1]} {y}"


def kf(t, n):
    r = t / 100 / 12
    return r / (1 - (1 + r) ** -n) if r else 1 / n


def blocs(D):
    """Les mêmes contenus que la fonction render() de la page (sans les illustrations)."""
    m, mo, u, b = D["marche"], D["moyen"], D["usure"], D["bce"]
    rate = lambda d: next((l for l in m["lignes"] if l["d"] == d), m["lignes"][-1])["v"]
    M, n = 250000, 20 * 12
    t = rate(20); men = M * kf(t, n)
    oat = D.get("oat") or {}
    out = {
        "tx-h": f"Les taux de <em>{esc(m['mois'])}</em>",
        "h-chip": esc("Taux de " + m["mois"]),
        "tx-lib": esc(m["texte"]),
        "rate3": "".join(
            f'<div class="rc"><div class="d">Sur {esc(l["d"])} ans</div><div class="v">{pc(l["v"])}</div>'
            + (f'<span class="chip">Meilleurs dossiers&nbsp; {pc(l["best"])}</span>' if l.get("best") is not None else "")
            + "</div>" for l in m["lignes"]),
        "i-moy": pc(mo["valeur"]) + (f"<small>{signed(mo['valeur'] - mo['un_an'])} en un an</small>"
                                     if mo.get("un_an") is not None else ""),
        "i-moyl": esc(f"Prêts accordés en {mo['mois']}, toutes durées, hors assurance."),
        "i-moys": "Source : " + ext(mo["url"], mo["source"]),
        "i-us": pc(u["immo"][2]["v"]),
        "i-ust": "".join(f"<tr><td>{esc(r['l'])}</td><td>{pc(r['v'])}</td></tr>" for r in
                         u["immo"] + [{"l": "Crédit conso, " + c["l"].lower(), "v": c["v"]} for c in u["conso"]]),
        "i-uss": "Source : " + ext(u["url"], f"{u['source']}, {u['periode']}"),
        "i-bce": pc(b["depot"]),
        "i-bcel": esc(f"En vigueur depuis le {b['depuis']}. {b.get('note') or ''}"),
        "i-bces": "Source : " + ext(b["url"], "Banque centrale européenne")
                  + (f" · OAT 10 ans : {pc(oat['valeur'])} ({esc(oat.get('date') or '')})"
                     if oat.get("valeur") is not None else ""),
        "maj": f"<span>Mis à jour le {esc(day(D['maj']))}</span><span>Taux du mois : {ext(m['url'], m['source'])}</span>",
        "arts": "".join(
            f'<article class="ar"><div class="il"></div><div class="bd"><div class="meta"><span class="chip">{esc(a["cat"])}</span>'
            f'<span>{esc(day(a["date"]))}</span><span>{esc(a.get("lecture") or "3 min")} de lecture</span></div>'
            f'<h3>{esc(a["titre"])}</h3><p>{esc(a["chapo"])}</p>'
            f'<button type="button" class="go" data-a="{i}">Lire l\'article <i>→</i></button></div></article>'
            for i, a in enumerate((D.get("articles") or [])[:3])),
        "h-tx": esc(f"au taux nominal moyen de {pc(t)}, hors assurance"),
        "h-res": f"{eur(men)}<small>/mois</small>",
        "h-int": esc(eur(men * n - M)),
    }
    return out


def set_inner(html, ident, contenu):
    marque = f'id="{ident}"'
    if html.count(marque) != 1:
        raise ValueError(f"identifiant {ident} trouvé {html.count(marque)} fois")
    i = html.index(marque)
    debut = html.rindex("<", 0, i)
    tag = re.match(r"<([a-z0-9]+)", html[debut:]).group(1)
    fin_ouv = html.index(">", i) + 1
    prof, pos = 1, fin_ouv
    motif = re.compile(rf"<(/?){tag}\b[^>]*>")
    while prof:
        mt = motif.search(html, pos)
        if not mt:
            raise ValueError(f"balise fermante introuvable pour {ident}")
        prof += -1 if mt.group(1) else 1
        pos = mt.end()
    fermeture = mt.start()
    return html[:fin_ouv] + contenu + html[fermeture:]


def llms_taux(D):
    m, mo, u = D["marche"], D["moyen"], D["usure"]
    l = [f"## Taux du moment (mis à jour le {day(D['maj'])})", "",
         f"- Barèmes moyens du marché en {m['mois']}, hors assurance ({m['source']}) : "
         + ", ".join(f"{x['d']} ans {pc(x['v'])}" + (f" (meilleurs dossiers {pc(x['best'])})" if x.get('best') is not None else "")
                     for x in m["lignes"]) + ".",
         f"- Taux moyen des prêts accordés en {mo['mois']} : {pc(mo['valeur'])} ({mo['source']}).",
         f"- Taux d'usure, {u['periode']} (Banque de France) : " + " ; ".join(f"{r['l'].lower()} : {pc(r['v'])}" for r in u["immo"][:3]) + ".",
         "", "## Dernières actualités du crédit", ""]
    for a in (D.get("articles") or [])[:3]:
        l += [f"### {a['titre']}", "", a["chapo"], ""] + [p + "\n" for p in a.get("corps") or []]
    return "\n".join(l).replace(NNBSP, " ").replace(NBSP, " ").rstrip() + "\n"


def main():
    D = json.load(open(P("taux.json"), encoding="utf-8"))
    for k in ("maj", "marche", "moyen", "usure", "bce", "articles"):
        if not D.get(k):
            sys.exit(f"taux.json incomplet : clé « {k} » absente. Rien n'a été modifié.")
    date.fromisoformat(D["maj"])

    html = open(P("index.html"), encoding="utf-8").read()
    neuf = html
    for ident, contenu in blocs(D).items():
        neuf = set_inner(neuf, ident, contenu)
    secours = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    neuf, k = re.subn(r"const FALLBACK = /\*FALLBACK\*/.*?;\n", lambda _: f"const FALLBACK = /*FALLBACK*/{secours};\n", neuf, count=1)
    if k != 1:
        sys.exit("Repère FALLBACK introuvable. Rien n'a été modifié.")
    neuf, k = re.subn(r'"dateModified": "\d{4}-\d{2}-\d{2}"', f'"dateModified": "{D["maj"]}"', neuf, count=1)
    if k != 1 or "</html>" not in neuf or len(neuf) < 0.8 * len(html):
        sys.exit("Résultat inattendu. Rien n'a été modifié.")

    plan = open(P("sitemap.xml"), encoding="utf-8").read()
    plan = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{D['maj']}</lastmod>", plan)

    llms = open(P("llms.txt"), encoding="utf-8").read()
    a, b = "<!-- debut-taux -->", "<!-- fin-taux -->"
    if llms.count(a) != 1 or llms.count(b) != 1:
        sys.exit("Repères de llms.txt introuvables. Rien n'a été modifié.")
    llms = llms[:llms.index(a) + len(a)] + "\n" + llms_taux(D) + llms[llms.index(b):]

    for f, txt in (("index.html", neuf), ("sitemap.xml", plan), ("llms.txt", llms)):
        tmp = P(f + ".tmp")
        open(tmp, "w", encoding="utf-8").write(txt)
        os.replace(tmp, P(f))
    print(f"Page mise à jour avec les taux du {day(D['maj'])}.")


if __name__ == "__main__":
    main()

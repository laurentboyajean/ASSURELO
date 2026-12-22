#!/usr/bin/env python3
"""Met à jour les pages statiques du site Assurelo à partir de taux.json.

Pourquoi : la page d'accueil affiche les taux et les articles avec JavaScript.
Les robots qui ne lancent pas JavaScript (une partie des robots d'IA) ne verraient
sinon que des cases vides. Ce script :
  - recopie les taux et les articles dans index.html (le JavaScript de la page
    réécrit ces zones à l'identique au chargement : rien ne change pour le visiteur) ;
  - archive chaque article dans _outils/archive.json et lui crée sa propre page
    dans actualites/, ainsi que la liste actualites.html ;
  - régénère les pages services (contenu dans _outils/contenu.py), les
    simulateurs, les fiches conseils, conseils.html et qui-suis-je.html (contenu dans
    _outils/contenu_plus.py, qui contient aussi les réglages : formulaire,
    rendez-vous, WhatsApp, statistiques) : simulateurs et guide « 3 000 € »
    reprennent les taux de la semaine ;
  - régénère sitemap.xml et llms.txt.

Usage (après chaque mise à jour de taux.json) :  python3 -B maj_page.py
Le script ne touche qu'aux fichiers prévus ; en cas d'anomalie il s'arrête
sans rien écrire. Il affiche la liste des fichiers modifiés.
"""
import json, math, os, re, sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "_outils"))
import gabarits as G  # noqa: E402
import gabarits_plus as GP  # noqa: E402
from contenu import MAJ_PAGES, PAGES, GROUPES  # noqa: E402
from contenu_plus import APROPOS, COMMUNES, GUIDES, MAJ_PLUS, SIMULATEURS  # noqa: E402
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
            f'<h3><a href="actualites/{G.slug_article(a)}.html">{esc(a["titre"])}</a></h3><p>{esc(a["chapo"])}</p>'
            f'<a class="go" href="actualites/{G.slug_article(a)}.html">Lire l\'article <i>→</i></a></div></article>'
            for a in (D.get("articles") or [])[:3]),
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
         ]
    return "\n".join(l)


def llms(D, archive):
    B = G.BASE
    l = ["# Assurelo", "",
         "> Assurelo est le cabinet de Laurent Boyajean, courtier indépendant en crédit et en assurance depuis le 28 décembre 2016, après plus de treize ans à financer des entreprises et des particuliers (depuis octobre 2003), installé à Mauguio (Hérault), à côté de Montpellier. Il présente le dossier de l'emprunteur à plusieurs banques et négocie le taux, l'assurance emprunteur et les frais. Il propose aussi des assurances pour les professionnels (responsabilité civile professionnelle, décennale du bâtiment, flotte automobile) et pour les particuliers (habitation, auto, moto, bateau).",
         "", "## L'essentiel", "",
         "- Nom : ASSURELO (Assurelo assurances et crédits), entreprise individuelle de Laurent Boyajean",
         f"- Adresse : {G.SITE['adresse']}, France",
         "- Téléphone : 06 47 17 16 42 (+33 6 47 17 16 42)",
         "- E-mail : Laurent@assurelo.fr, contact@assurelo.fr",
         "- Horaires : du lundi au vendredi de 9 h à 19 h 30, le samedi de 9 h à 12 h 30",
         "- Secteur : Mauguio (dont Carnon), Montpellier, " + ", ".join(COMMUNES[1:]) + ", tout l'Hérault et au-delà (suivi possible par téléphone, e-mail ou visio)",
         "- Avis clients : 5,0 sur 5 sur Google (43 avis)",
         "- Statut : courtier en opérations de banque et en services de paiement (COBSP) et courtier en assurance (COA), immatriculé à l'ORIAS sous le n° 17 000 527 (vérifiable sur orias.fr) ; mandataire (MIOBSP) pour le regroupement de crédits ; adhérent de l'association professionnelle ENDYA",
         "- SIREN : 824 134 373 (RCS Montpellier)",
         f"- Site : {B}", ""]
    for g in ("credit", "pro", "part"):
        l += [f"## {GROUPES[g]}", ""]
        l += [f"- [{p['court']}]({B}{p['slug']}.html) : {p['carte']}" for p in PAGES if p["groupe"] == g]
        l.append("")
    l += ["## Comment ça se passe", "",
          "Un seul interlocuteur du premier échange à la signature : étude du besoin, recherche auprès des banques ou des assureurs avec lesquels le cabinet travaille, négociation, accompagnement jusqu'au contrat. Pour un crédit, les honoraires sont présentés par écrit dès le départ dans une convention, et aucune somme ne peut être demandée avant l'obtention du prêt (article L.519-6 du Code monétaire et financier).",
          "", "## Pages utiles", "",
          f"- [Qui suis-je ?]({B}qui-suis-je.html) : Laurent Boyajean, son métier, ses engagements et ses agréments.",
          f"- [Courtier à Mauguio]({B}courtier-mauguio.html) : le cabinet, ses services et les communes desservies (Mauguio, Carnon, Montpellier et alentours).",
          f"- [Fiches pratiques]({B}conseils.html)",
          f"- [Envoyer des documents]({B}?form=documents#contact) : formulaire de la page d'accueil, à côté de la demande de rappel, pour transmettre les pièces d'un dossier (10 Mo par envoi).",
          f"- [Questions fréquentes]({B}#faq)",
          f"- [Toutes les actualités]({B}actualites.html)",
          f"- [Demande de rappel]({B}#contact)",
          "- [Fiche Google et avis](https://g.page/r/CbnuwaUmYqc7EBM)",
          f"- [Mentions légales, réclamations et médiation]({B}#mentions)",
          "", "## Simulateurs (avec les taux du mois)", ""]
    l += [f"- [{s['court']}]({B}{s['slug']}.html) : {s['carte']}" for s in SIMULATEURS]
    l += ["", "## Fiches pratiques", ""]
    l += [f"- [{g['court']}]({B}{g['slug']}.html) : {g['carte']}" for g in GUIDES]
    l += ["", llms_taux(D), "", "## Dernières actualités", ""]
    l += [f"- [{a['titre']}]({B}actualites/{a['slug']}.html) ({day(a['date'])}) : {a['chapo']}" for a in archive[:6]]
    l += ["", G.MENTION_CREDIT + " Les taux indiqués sont des moyennes publiées par les sources citées et ne constituent pas une offre de prêt."]
    return "\n".join(l).replace(NNBSP, " ").replace(NBSP, " ").rstrip() + "\n"


def plan_du_site(D, archive):
    B = G.BASE
    urls = [(B, D["maj"])] + [(f"{B}{p['slug']}.html", MAJ_PAGES) for p in PAGES]
    urls += [(f"{B}{s['slug']}.html", D["maj"]) for s in SIMULATEURS]
    urls += [(f"{B}{g['slug']}.html", D["maj"] if g["dynamique"] else MAJ_PLUS) for g in GUIDES]
    urls += [(B + "conseils.html", MAJ_PLUS), (f"{B}{APROPOS['slug']}.html", MAJ_PLUS), (B + "courtier-mauguio.html", MAJ_PLUS)]
    urls.append((B + "actualites.html", archive[0]["date"] if archive else D["maj"]))
    urls += [(f"{B}actualites/{a['slug']}.html", a.get("modifie") or a["date"]) for a in archive]
    lignes = "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{lignes}</urlset>\n'


def maj_reglages(html):
    """Recopie dans index.html ce qui dépend des réglages (contenu_plus.REGLAGES)
    et les colonnes du pied de page communes à toutes les pages."""
    R = GP.reglages()
    html = set_inner(html, "cta-plus", GP.cartes_contact_plus())
    html = set_inner(html, "cf-tabs", GP.onglets_contact())
    html = set_inner(html, "docs-zone", GP.form_documents())
    html = set_inner(html, "cf-rgpd", GP.mention_formulaire())
    plus = GP.rgpd_plus()
    html = set_inner(html, "rgpd-plus", (" " + esc(plus)) if plus else "")
    cols = re.match(r'<div class="fg">(.*)</div>$', G.colonnes_pied("", ""), re.S).group(1)
    html = set_inner(html, "pied-cols", cols)
    html, k1 = re.subn(r"<!--STATS-->.*?<!--/STATS-->", lambda _: "<!--STATS-->" + GP.stats_html() + "<!--/STATS-->", html, count=1, flags=re.S)
    html, k2 = re.subn(r'/\*W3F\*/".*?"/\*FIN\*/', lambda _: '/*W3F*/' + json.dumps(R["web3forms"]) + '/*FIN*/', html, count=1)
    if k1 != 1 or k2 != 1:
        sys.exit("Repère STATS ou W3F introuvable dans index.html. Rien n'a été modifié.")
    return html


def archiver(D):
    """Ajoute les articles de taux.json à l'archive (sans jamais en retirer)."""
    chemin = P("_outils/archive.json")
    archive = json.load(open(chemin, encoding="utf-8")) if os.path.exists(chemin) else []
    par_slug = {a["slug"]: a for a in archive}
    for a in D.get("articles") or []:
        for k in ("cat", "date", "titre", "chapo", "corps"):
            if not a.get(k):
                sys.exit(f"Article incomplet (champ « {k} ») : rien n'a été modifié.")
        date.fromisoformat(a["date"])
        x = {k: a[k] for k in ("cat", "date", "lecture", "titre", "chapo", "corps", "sources", "service") if k in a}
        x["slug"] = G.slug_article(a)
        ancien = par_slug.get(x["slug"])
        if ancien and {k: v for k, v in ancien.items() if k != "modifie"} != x:
            x["modifie"] = D["maj"]
        elif ancien and ancien.get("modifie"):
            x["modifie"] = ancien["modifie"]
        par_slug[x["slug"]] = x
    return sorted(par_slug.values(), key=lambda a: (a["date"], a["slug"]), reverse=True)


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
    neuf = maj_reglages(neuf)
    neuf, k = re.subn(r'"dateModified": "\d{4}-\d{2}-\d{2}(T[0-9:+-]+)?"', f'"dateModified": "{G.date_heure(D["maj"])}"', neuf, count=1)
    if k != 1 or "</html>" not in neuf or len(neuf) < 0.8 * len(html):
        sys.exit("Résultat inattendu. Rien n'a été modifié.")

    archive = archiver(D)
    fichiers = {"index.html": neuf, "actualites.html": G.page_actualites(archive),
                "sitemap.xml": plan_du_site(D, archive), "llms.txt": llms(D, archive),
                "_outils/archive.json": json.dumps(archive, ensure_ascii=False, indent=1) + "\n"}
    for p in PAGES:
        fichiers[p["slug"] + ".html"] = G.page_service(p)
    for a in archive:
        fichiers[f"actualites/{a['slug']}.html"] = G.page_article(a)
    for x in SIMULATEURS:
        fichiers[x["slug"] + ".html"] = GP.page_simulateur(x, D)
    for x in GUIDES:
        fichiers[x["slug"] + ".html"] = GP.page_guide(x, D)
    fichiers["conseils.html"] = GP.page_sommaire(archive)
    fichiers["guides.html"] = GP.page_redirection("conseils.html", "Fiches pratiques")
    fichiers[APROPOS["slug"] + ".html"] = GP.page_apropos()
    fichiers["courtier-mauguio.html"] = GP.page_local()
    fichiers["envoyer-documents.html"] = GP.page_redirection("./?form=documents#contact", "Envoyer des documents")
    fichiers["documents-recus.html"] = GP.page_redirection("./?documents=ok#contact", "Documents envoyés")
    for f, txt in fichiers.items():
        if f.endswith(".html") and ("</html>" not in txt or (len(txt) < 2000 and f not in ("guides.html", "envoyer-documents.html", "documents-recus.html"))):
            sys.exit(f"Page {f} anormale. Rien n'a été modifié.")

    os.makedirs(P("actualites"), exist_ok=True)
    modifies = []
    for f, txt in fichiers.items():
        if os.path.exists(P(f)) and open(P(f), encoding="utf-8").read() == txt:
            continue
        tmp = P(f + ".tmp")
        open(tmp, "w", encoding="utf-8").write(txt)
        os.replace(tmp, P(f))
        modifies.append(f)
    print(f"Page mise à jour avec les taux du {day(D['maj'])}.")
    print("Fichiers modifiés : " + (", ".join(modifies) if modifies else "aucun"))


if __name__ == "__main__":
    main()

"""Gabarits HTML des pages secondaires du site Assurelo (pages services, actualités).

Les pages produites sont statiques : elles fonctionnent sans JavaScript et sont
servies telles quelles par GitHub Pages. Ce module ne fait qu'assembler du texte.
"""
import html
import json
import re
import unicodedata
from urllib.parse import quote as _quote

from contenu import GROUPES, MAJ_PAGES, PAGES

BASE = "https://assurelo.fr/"
ORG = BASE + "#entreprise"
SITE = dict(
    tel="06 47 17 16 42", tel_href="tel:0647171642",
    adresse="137 rue Madeleine Brès, 34130 Mauguio",
    horaires="Lundi au vendredi 9h–19h30, samedi 9h–12h30",
    email="Laurent@assurelo.fr", email2="contact@assurelo.fr",
    google="https://www.google.com/maps/search/?api=1&query=Assurelo+137+rue+Madeleine+Br%C3%A8s+34130+Mauguio",
    iti="https://www.google.com/maps/dir/?api=1&destination=137+rue+Madeleine+Br%C3%A8s+34130+Mauguio",
    note="5,0", nb=43,
)
MENTION_CREDIT = "Attention ! Un crédit coûte de l'argent et doit être remboursé. Vérifiez vos capacités de remboursement avant de vous engager."
PAR_SLUG = {p["slug"]: p for p in PAGES}
# Rubrique d'un article -> page service, si l'article n'en indique pas
SERVICE_PAR_RUBRIQUE = {
    "taux": "pret-immobilier", "banques": "pret-immobilier", "aides": "pret-immobilier",
    "bce": "pret-immobilier", "immobilier": "pret-immobilier", "assurance": "assurance-emprunteur",
    "pro": "assurance-rc-pro",
}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
NBSP = "\u00a0"


def _plus():
    """Module des réglages et pages complémentaires (import différé : il importe ce module)."""
    import gabarits_plus
    return gabarits_plus


def quote(s):
    return _quote(s, safe="")


def e(s):
    return html.escape("" if s is None else str(s), quote=True)


def typo(s):
    """Espaces insécables avant : ; ! ? % € (texte déjà échappé)."""
    s = re.sub(r"(\d) (?=\d)", "\\1\u202f", s)
    return re.sub(r" ([:;!?%€])", NBSP + r"\1", s)


def lien_ok(h):
    return bool(re.match(r"^(https://|mailto:|tel:|#|[a-z0-9-]+\.html(#[a-z0-9-]+)?$|\./)", h or ""))


def en_ligne(s, r=""):
    """Échappe un texte, puis convertit [texte](lien) et *mot*."""
    t = typo(e(s))

    def lien(m):
        txt, h = m.group(1), html.unescape(m.group(2))
        if not lien_ok(h):
            return txt
        if h.startswith("https://"):
            return f'<a href="{e(h)}" target="_blank" rel="noopener">{txt}</a>'
        if re.match(r"^[a-z0-9-]+\.html", h):
            h = r + h
        return f'<a href="{e(h)}">{txt}</a>'

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lien, t)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)


def sans_balises(s):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", str(s)).replace("*", "")


def jour(s):
    y, m, d = (int(x) for x in str(s).split("-"))
    return f"{d} {MOIS[m - 1]} {y}"


def slug_article(a):
    """Même calcul que la fonction slug() du JavaScript de la page d'accueil."""
    t = unicodedata.normalize("NFD", str(a.get("titre", "")))
    t = re.sub("[\u0300-\u036f]", "", t).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:70].rstrip("-")
    return f"{a['date']}-{t}"


def service_article(a):
    s = a.get("service")
    if s in PAR_SLUG:
        return s
    return SERVICE_PAR_RUBRIQUE.get(str(a.get("cat", "")).lower(), "pret-immobilier")


CLES_DATE = ("dateModified", "datePublished", "dateCreated")


def date_heure(d):
    """« 2026-12-21 » -> « 2026-12-21T09:00:00+01:00 » (heure de Paris) : Google veut une date ET une heure."""
    if not isinstance(d, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        return d
    try:
        from datetime import datetime
        from zoneinfo import ZoneInfo
        dec = datetime.fromisoformat(d + "T09:00:00").replace(tzinfo=ZoneInfo("Europe/Paris")).strftime("%z")
        dec = dec[:3] + ":" + dec[3:]
    except Exception:
        dec = "+01:00"
    return f"{d}T09:00:00{dec}"


def _dates(o):
    if isinstance(o, dict):
        return {k: (date_heure(v) if k in CLES_DATE else _dates(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [_dates(x) for x in o]
    return o


def ld(obj):
    return json.dumps(_dates(obj), ensure_ascii=False, indent=1).replace("</", "<\\/")


def icone(path, cls=""):
    return f'<span class="ico{cls}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{e(path)}"/></svg></span>'


TEL_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'


def accueil(r):
    return r if r else "./"


def tete(titre, desc, url, r, ld_obj, og_type="website"):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{e(url)}">
<meta name="theme-color" content="#090101">
<link rel="icon" href="{r}favicon.ico" sizes="48x48">
<link rel="icon" href="{r}icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Assurelo">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{BASE}og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">
<script type="application/ld+json">
{ld(ld_obj)}
</script>
{_plus().stats_html()}</head>
<body>
"""


def entete(r, actif=None):
    """Petit bandeau du haut des pages intérieures (même menu que le bandeau réduit de l'accueil)."""
    h = accueil(r)
    menu = [("Crédits", f"{h}#financements", "credit"), ("Assurances", f"{h}#assurances", "assurances"),
            ("Simulateurs", f"{h}#simulateurs", "simulateurs"), ("Fiches pratiques", f"{r}conseils.html", "conseils"),
            ("Actualités", f"{r}actualites.html", "actualites"), ("Qui suis-je ?", f"{r}qui-suis-je.html", "moi"),
            ("Contact", f"{h}#contact", None)]
    ON = ' class="on" aria-current="page"'
    liens = "".join(f'<a href="{href}"{ON if actif and cle == actif else ""}>{e(lib)}</a>' for lib, href, cle in menu)
    return f"""<header class="top">
  <div class="w hd">
    <a class="moi" href="{r}qui-suis-je.html"><img src="{r}photo.png" alt="Laurent Boyajean, votre courtier" width="246" height="318"></a>
    <a class="lg" href="{h}"><img src="{r}logo.png" alt="Assurelo, assurances et crédits" width="518" height="274"></a>
    <nav aria-label="Menu principal">{liens}</nav>
    <a class="btn g tel" href="{SITE['tel_href']}">{TEL_SVG}<span>{SITE['tel']}</span></a>
  </div>
</header>
"""


def colonnes_pied(r, ancre_accueil):
    """Les colonnes du pied de page, partagées avec la page d'accueil."""
    h = ancre_accueil
    credit = "".join(f'<a href="{r}{p["slug"]}.html">{e(p["court"])}</a>' for p in PAGES if p["groupe"] == "credit")
    assur = "".join(f'<a href="{r}{p["slug"]}.html">{e(p["court"])}</a>' for p in PAGES if p["groupe"] != "credit")
    return f"""<div class="fg">
      <div><img src="{r}logo.png" alt="Assurelo, assurances et crédits" width="518" height="274" loading="lazy"><p style="margin-top:20px">Courtier en crédit et en assurance à Mauguio, à côté de Montpellier.<br>Des projets accompagnés à Mauguio, à Montpellier et dans tout l'Hérault.</p>
        <a class="gbadge cfg-google" href="{e(SITE['google'])}" target="_blank" rel="noopener"><b class="cfg-note">{SITE['note']}</b><i class="stars" aria-hidden="true">★★★★★</i><span class="cfg-nb">{SITE['nb']} avis Google</span></a></div>
      <div><h4>Crédit</h4>{credit}<a href="{h}#simulateurs">Simulateurs de crédit</a></div>
      <div><h4>Assurances</h4>{assur}</div>
      <div><h4>Le cabinet</h4><a class="cfg-tel cfg-telt" href="{SITE['tel_href']}">{SITE['tel']}</a><span class="cfg-mails"><a href="mailto:{SITE['email']}" style="display:block;overflow-wrap:anywhere">{SITE['email']}</a><a href="mailto:{SITE['email2']}" style="display:block;overflow-wrap:anywhere">{SITE['email2']}</a></span><a class="cfg-iti cfg-adr" href="{e(SITE['iti'])}" target="_blank" rel="noopener">{e(SITE['adresse'])}</a><p class="cfg-hor" style="margin-bottom:10px">{e(SITE['horaires'])}</p><a href="{r}qui-suis-je.html">Qui suis-je ?</a><a href="{r}courtier-mauguio.html">Votre courtier à Mauguio</a>{_plus().lien_documents(r)}<a href="{r}conseils.html">Fiches pratiques</a><a href="{r}actualites.html">Actualités</a><a href="{h}#avis">Avis clients</a><a href="{h}#mentions">Mentions légales</a></div>
    </div>"""


def pied(r):
    h = accueil(r)
    return f"""<footer>
  <div class="w">
    {colonnes_pied(r, h)}
    <div class="legal">
      <p><strong>ASSURELO</strong> – Laurent BOYAJEAN, entrepreneur individuel – {e(SITE['adresse'])} – RCS Montpellier 824 134 373. Courtier en opérations de banque et en services de paiement (COBSP) et courtier en assurance (COA), immatriculé à l'ORIAS sous le n° 17 000 527 (vérifiable sur <a href="https://www.orias.fr" target="_blank" rel="noopener">orias.fr</a>), et mandataire (MIOBSP) de FBS CONSULTING (ORIAS n° 19 003 084) pour le regroupement de crédits. Activité exercée sous le contrôle de l'ACPR, 4 place de Budapest, CS 92459, 75436 Paris Cedex 09.</p>
      <p>Aucun versement, de quelque nature que ce soit, ne peut être exigé d'un particulier avant l'obtention d'un ou plusieurs prêts d'argent (article L.519-6 du Code monétaire et financier). {e(MENTION_CREDIT)}</p>
      <p><a href="{h}#mentions">Mentions légales, réclamations et médiation</a></p>
    </div>
  </div>
</footer>
</body>
</html>
"""


def bande_contact(r, proj):
    h = accueil(r)
    q = "?projet=" + quote(proj) if proj else ""
    return f"""<section class="band">
  <div class="w">
    <div><h2>Parlons de <em>votre projet</em></h2>
    <p>Un premier échange par téléphone suffit pour faire le point. Du lundi au vendredi de 9 h à 19 h 30, le samedi de 9 h à 12 h 30.</p></div>
    <div class="cta"><a class="btn g" href="{SITE['tel_href']}">{TEL_SVG}<span>{SITE['tel']}</span></a><a class="btn l" href="{h}{q}#contact">Demander à être rappelé</a>{_plus().boutons_plus()}</div>
  </div>
</section>
"""


def blocs_html(blocs, r):
    out = []
    for b in blocs:
        if b[0] == "p":
            out.append(f"<p>{en_ligne(b[1], r)}</p>")
        elif b[0] == "ul":
            out.append('<ul class="checks">' + "".join(f"<li>{en_ligne(x, r)}</li>" for x in b[1]) + "</ul>")
        elif b[0] == "tab":
            tete_ = "".join(f"<th>{typo(e(x))}</th>" for x in b[1])
            lignes = "".join("<tr>" + "".join(f"<td>{typo(e(x))}</td>" for x in l) + "</tr>" for l in b[2])
            out.append(f'<div class="tbw"><table class="tb"><thead><tr>{tete_}</tr></thead><tbody>{lignes}</tbody></table></div>')
        elif b[0] == "box":
            out.append(f'<aside class="box"><b>Bon à savoir</b><p>{en_ligne(b[1], r)}</p></aside>')
    return "\n".join(out)


def faq_html(faq, r):
    return '<div class="faq">' + "".join(
        f"<details{'' if i else ' open'}><summary>{typo(e(q))}</summary><p>{en_ligne(a, r)}</p></details>"
        for i, (q, a) in enumerate(faq)) + "</div>"


def carte_service(p, r, cls=""):
    return (f'<a class="sc{cls}" href="{r}{p["slug"]}.html">{icone(p["icone"], " g" if p["groupe"] == "pro" else "")}'
            f'<b>{e(p["court"])}</b><span>{typo(e(p["carte"]))}</span><i aria-hidden="true">→</i></a>')


def page_service(p):
    r = ""
    url = f"{BASE}{p['slug']}.html"
    groupe = GROUPES[p["groupe"]]
    ancre = "#financements" if p["groupe"] == "credit" else "#assurances"
    faq_ld = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": sans_balises(a)}} for q, a in p["faq"]]
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": p["court"], "serviceType": p["type"],
         "description": p["desc"], "url": url, "provider": {"@id": ORG},
         "areaServed": [{"@type": "City", "name": "Mauguio"}, {"@type": "City", "name": "Montpellier"},
                        {"@type": "AdministrativeArea", "name": "Hérault"}],
         "audience": {"@type": "BusinessAudience" if p["groupe"] == "pro" else "PeopleAudience"}},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": p["titre"], "description": p["desc"],
         "isPartOf": {"@id": BASE + "#site"}, "about": {"@id": url + "#service"}, "inLanguage": "fr-FR",
         "dateModified": MAJ_PAGES, "breadcrumb": {"@id": url + "#fil"}},
        {"@type": "BreadcrumbList", "@id": url + "#fil", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": groupe, "item": BASE + ancre},
            {"@type": "ListItem", "position": 3, "name": p["court"], "item": url}]},
        {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#page"}, "mainEntity": faq_ld},
    ]}
    def section(s):
        ident = ' id="%s"' % e(s["id"]) if s.get("id") else ""
        titre_s = "<h2>%s</h2>" % typo(e(s["h"])) if s.get("h") else ""
        return '<section class="bloc"%s>%s%s</section>' % (ident, titre_s, blocs_html(s["blocs"], r))
    sections = "\n".join(section(s) for s in p["sections"])
    liens = "".join(carte_service(PAR_SLUG[s], r) for s in p["liens"])
    return (tete(p["titre"], p["desc"], url, r, graph) + entete(r, "credit" if p["groupe"] == "credit" else "assurances") + f"""<main>
<section class="hero2">
  <div class="w">
    <nav class="fil" aria-label="Fil d'Ariane"><a href="./">Accueil</a><span aria-hidden="true">›</span><a href="./{ancre}">{e(groupe)}</a><span aria-hidden="true">›</span><span aria-current="page">{e(p['court'])}</span></nav>
    <h1>{en_ligne(p['h1'], r)}</h1>
    <p class="lead">{en_ligne(p['intro'], r)}</p>
    <div class="cta"><a class="btn g" href="{SITE['tel_href']}">{TEL_SVG}<span>{SITE['tel']}</span></a><a class="btn l" href="./?projet={e(quote(p['proj']))}#contact">Demander à être rappelé</a>{_plus().boutons_plus()}</div>
    <a class="gnote" href="{e(SITE['google'])}" target="_blank" rel="noopener"><i class="stars" aria-hidden="true">★★★★★</i> {SITE['note']} sur 5, {SITE['nb']} avis Google</a>
  </div>
</section>
<div class="w txt">
{sections}
<section class="bloc"><h2>Questions fréquentes</h2>{faq_html(p['faq'], r)}</section>
<section class="bloc"><h2>À voir aussi</h2><div class="rel">{liens}</div></section>
</div>
{bande_contact(r, p['proj'])}</main>
""" + pied(r))




def carte_article(a, r):
    return (f'<article class="ac"><div class="meta"><span class="chip">{e(a["cat"])}</span><span>{jour(a["date"])}</span></div>'
            f'<h3><a href="{r}actualites/{a["slug"]}.html">{typo(e(a["titre"]))}</a></h3><p>{typo(e(a["chapo"]))}</p>'
            f'<a class="go" href="{r}actualites/{a["slug"]}.html" aria-hidden="true" tabindex="-1">Lire l\'article <i>→</i></a></article>')


def page_actualites(archive):
    r = ""
    url = BASE + "actualites.html"
    titre = "Actualités du crédit et de l'assurance | Assurelo"
    desc = "Taux immobiliers, assurance emprunteur, assurances auto, habitation et professionnelles : l'actualité expliquée simplement chaque semaine par Assurelo, courtier à Mauguio."
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": titre, "description": desc,
         "isPartOf": {"@id": BASE + "#site"}, "inLanguage": "fr-FR",
         "dateModified": archive[0]["date"] if archive else MAJ_PAGES,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{BASE}actualites/{a['slug']}.html", "name": a["titre"]}
             for i, a in enumerate(archive)]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Actualités", "item": url}]},
    ]}
    cartes = "".join(carte_article(a, r) for a in archive) or "<p>Les premiers articles arrivent bientôt.</p>"
    return (tete(titre, desc, url, r, graph) + entete(r, "actualites") + f"""<main>
<section class="hero2">
  <div class="w">
    <nav class="fil" aria-label="Fil d'Ariane"><a href="./">Accueil</a><span aria-hidden="true">›</span><span aria-current="page">Actualités</span></nav>
    <h1>Les actualités <em>du crédit et de l'assurance</em></h1>
    <p class="lead">Taux, règles des banques, assurance de prêt, assurances auto, habitation et professionnelles : ce qui change pour vous, expliqué simplement. Nouveaux articles chaque semaine.</p>
  </div>
</section>
<div class="w">
<div class="acs">{cartes}</div>
</div>
{bande_contact(r, "")}</main>
""" + pied(r))


def page_article(a):
    r = "../"
    url = f"{BASE}actualites/{a['slug']}.html"
    serv = PAR_SLUG[service_article(a)]
    titre = f"{a['titre']} | Assurelo"
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "headline": a["titre"], "description": a["chapo"],
         "datePublished": a["date"], "dateModified": a.get("modifie") or a["date"], "inLanguage": "fr-FR",
         "articleSection": a["cat"], "image": BASE + "og-image.jpg", "mainEntityOfPage": url,
         "author": {"@type": "Organization", "name": "Assurelo", "url": BASE},
         "publisher": {"@id": ORG}, "about": {"@id": f"{BASE}{serv['slug']}.html#service"},
         "citation": [s.get("url") for s in a.get("sources") or [] if str(s.get("url", "")).startswith("https://")]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Actualités", "item": BASE + "actualites.html"},
            {"@type": "ListItem", "position": 3, "name": a["titre"], "item": url}]},
    ]}
    corps = "".join(f"<p>{typo(e(p))}</p>" for p in a.get("corps") or [])
    srcs = "".join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s.get("nom") or s["url"])}</a></li>'
                   for s in a.get("sources") or [] if str(s.get("url", "")).startswith("https://"))
    srcs = f'<aside class="srcs"><b>Sources</b><ul>{srcs}</ul></aside>' if srcs else ""
    return (tete(titre, a["chapo"], url, r, graph, "article") + entete(r, "actualites") + f"""<main>
<section class="hero2 art">
  <div class="w">
    <nav class="fil" aria-label="Fil d'Ariane"><a href="../">Accueil</a><span aria-hidden="true">›</span><a href="../actualites.html">Actualités</a></nav>
    <div class="meta"><span class="chip">{e(a['cat'])}</span><span>{jour(a['date'])}</span><span>{e(a.get('lecture') or '3 min')} de lecture</span></div>
    <h1>{typo(e(a['titre']))}</h1>
  </div>
</section>
<div class="w txt">
<article class="bloc corps">
<p class="chapo">{typo(e(a['chapo']))}</p>
{corps}
{srcs}
</article>
<section class="bloc"><h2>Notre accompagnement</h2><div class="rel">{carte_service(serv, r)}</div>
<p style="margin-top:22px"><a class="go" href="../actualites.html"><i>←</i> Toutes les actualités</a></p></section>
</div>
{bande_contact(r, serv['proj'])}</main>
""" + pied(r))

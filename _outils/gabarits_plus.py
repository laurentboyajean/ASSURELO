"""Gabarits des pages « Qui suis-je », simulateurs, guides et du sommaire
conseils.html, et petits blocs liés aux réglages (WhatsApp, statistiques,
formulaire). Les calculs reprennent exactement ceux du
JavaScript (sim.js et page d'accueil) pour que la page sans JavaScript affiche
les mêmes chiffres.
"""
import json
import math
import re
from decimal import Decimal, ROUND_HALF_UP

import gabarits as G
from contenu_plus import APROPOS, COMMUNES, DOCUMENTS, GUIDES, LOCAL, MAJ_PLUS, REGLAGES, SIMULATEURS
from gabarits import BASE, ORG, SITE, TEL_SVG, e, en_ligne, typo

NNBSP, NBSP = "\u202f", "\u00a0"
PAR_SLUG = {**G.PAR_SLUG, **{s["slug"]: s for s in SIMULATEURS}, **{g["slug"]: g for g in GUIDES}}
PERSONNE = BASE + "#laurent-boyajean"

DOC_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zm-1 7V3.5L18.5 9zM8 13h8v2H8zm0 4h8v2H8z"/></svg>'
BULLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 2H4a2 2 0 0 0-2 2v18l4-4h14a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2zM6 9h12v2H6zm8 5H6v-2h8zm4-6H6V6h12z"/></svg>'


# ------------------------------------------------------------------ réglages
def reglages():
    """Réglages vérifiés : une valeur au mauvais format est ignorée (et signalée)."""
    R, ok = dict(REGLAGES), {}
    regles = {
        "web3forms": r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
        "whatsapp": r"^[1-9][0-9]{7,14}$",
        "documents": r"^([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}|[0-9a-f]{32})$",
        "stats": r"^[a-z0-9][a-z0-9-]{1,48}$",
    }
    for k, motif in regles.items():
        v = str(R.get(k) or "").strip()
        if v and not re.match(motif, v):
            print(f"Réglage « {k} » ignoré : format inattendu ({v!r}).")
            v = ""
        ok[k] = v
    return ok


def stats_html():
    """Mesure d'audience GoatCounter : sans cookie, seulement sur assurelo.fr.
    Compte aussi les clics sur les boutons d'appel, d'e-mail et de WhatsApp."""
    code = reglages()["stats"]
    if not code:
        return ""
    ep = f"https://{code}.goatcounter.com/count"
    return ('<script>if(location.hostname==="assurelo.fr"){window.goatcounter={endpoint:"' + ep + '"};'
            'var gc=document.createElement("script");gc.async=true;gc.src="https://gc.zgo.at/count.js";gc.dataset.goatcounter="' + ep + '";'
            'document.head.appendChild(gc);document.addEventListener("click",function(ev){var a=ev.target.closest&&ev.target.closest("a[href]");'
            'if(!a||!window.goatcounter||!goatcounter.count)return;var h=a.getAttribute("href")||"",k=h.indexOf("tel:")===0?"appel":'
            'h.indexOf("mailto:")===0?"email":h.indexOf("https://wa.me/")===0?"whatsapp":"";'
            'if(k)goatcounter.count({path:"clic-"+k,title:"Clic "+k,event:true});});}</script>')


def boutons_plus(cls="btn l"):
    """Bouton WhatsApp, s'il est configuré."""
    R, out = reglages(), []
    if R["whatsapp"]:
        out.append(f'<a class="{cls}" href="https://wa.me/{R["whatsapp"]}" target="_blank" rel="noopener">{BULLE_SVG}<span>WhatsApp</span></a>')
    return "".join(out)


def cartes_contact_plus():
    """Cartes de la section Contact de l'accueil (même présentation que le téléphone)."""
    R, out = reglages(), []
    if R["whatsapp"]:
        out.append(f'<a class="cc" href="https://wa.me/{R["whatsapp"]}" target="_blank" rel="noopener"><span class="gi">{BULLE_SVG}</span>'
                   '<span><b>WhatsApp</b><span>Écrivez-moi directement sur WhatsApp</span></span></a>')
    return "".join(out)


def lien_documents(r=""):
    return f'<a href="{G.accueil(r)}?form=documents#contact">Envoyer des documents</a>' if reglages()["documents"] else ""


def mention_formulaire():
    base = "Vos coordonnées servent uniquement à vous recontacter au sujet de votre projet."
    if reglages()["web3forms"]:
        base += ' Votre demande nous est transmise par e-mail via le service Web3Forms (<a href="#mentions">en savoir plus</a>).'
    return base


def rgpd_plus():
    """Phrases ajoutées à la rubrique « Données personnelles » selon les services activés."""
    R, t = reglages(), []
    if R["web3forms"]:
        t.append("Formulaire de demande de rappel : les informations que vous saisissez servent uniquement à répondre à votre demande, à votre initiative. "
                 "Elles sont acheminées jusqu'à la boîte e-mail du cabinet par le prestataire Web3Forms (Web3Creative, Inde), qui en garde une copie 30 jours au plus. "
                 "Le cabinet les conserve au plus 3 ans après notre dernier échange si aucun contrat n'est conclu.")
    if R["documents"]:
        t.append("Envoi de documents : les fichiers et informations transmis par le formulaire « Envoyer des documents » servent uniquement à l'étude de votre dossier. "
                 "Ils sont acheminés jusqu'à la boîte e-mail du cabinet par le service FormSubmit, qui ne conserve pas les fichiers et garde les informations écrites 30 jours au plus. "
                 "Le cabinet les conserve le temps nécessaire à votre dossier et au respect de ses obligations légales.")
    if R["stats"]:
        t.append("Mesure d'audience : le site compte ses visites avec GoatCounter, sans cookie et sans enregistrer de donnée permettant de vous identifier. "
                 "Ces statistiques anonymes servent uniquement à améliorer le site.")
    return " ".join(t)


# ---------------------------------------------------------------- chiffres
def num(v, d=2):
    q = Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    neg = q < 0
    ent, _, dec = f"{abs(q):f}".partition(".")
    g = []
    while len(ent) > 3:
        g.insert(0, ent[-3:]); ent = ent[:-3]
    g.insert(0, ent)
    return ("-" if neg else "") + NNBSP.join(g) + ("," + dec if d else "")


def pc(v):
    return num(v) + NBSP + "%"


def eur(v):
    r = math.floor(v + 0.5)
    return ("-" if r < 0 else "") + num(abs(r), 0) + NBSP + "€"


def kf(t, n):
    r = t / 100 / 12
    return r / (1 - (1 + r) ** -n) if r else 1 / n


def rate_for(D, d):
    lignes = D["marche"]["lignes"]
    return next((l for l in lignes if l["d"] == d), lignes[-1])["v"]


AVERT = ("Simulation indicative, sans valeur d'offre de prêt : assurance calculée sur le capital initial, hors frais de garantie et de dossier. "
         + G.MENTION_CREDIT)
AVERT_ASS = ("Taux d'assurance d'exemple, à remplacer par ceux de vos devis. Calcul sur le capital initial ; un contrat calculé sur le capital "
             "restant dû coûte moins cher en fin de prêt. Le nouveau contrat doit offrir des garanties équivalentes à celles exigées par la banque.")
DEFAUTS = {"mnt": 250000, "rev": 3800, "chg": 0, "app": 20000, "dur": 20, "ass": 0.30, "ab": 0.34, "ad": 0.12}


def calcul(mode, D, x):
    """Résultat du simulateur. x : valeurs du formulaire (tx compris). Même calcul que sim.js."""
    yrs = x["dur"]; n = yrs * 12; k = kf(x["tx"], n); a = x["ass"] / 100 / 12
    immo = D["usure"]["immo"]
    usure = immo[2 if yrs >= 20 else 1 if yrs >= 10 else 0]
    warn, alert = AVERT, ""
    if mode == "men":
        C = x["mnt"]; Mc = C * k; Ma = C * a
        lib, main = "Votre mensualité, assurance comprise", eur(Mc + Ma)
        rows = [("Dont assurance", eur(Ma) + " /mois"), ("Revenus nets conseillés (35 %)", eur((Mc + Ma) / .35) + " /mois"),
                ("Coût des intérêts", eur(Mc * n - C)), ("Coût de l'assurance", eur(Ma * n)), ("Coût total du crédit", eur(Mc * n - C + Ma * n))]
    elif mode == "cap":
        M = x["rev"] * .35 - x["chg"]; C = M / (k + a) if M > 0 else 0; Mc = C * k; Ma = C * a
        lib, main = "Vous pouvez emprunter environ", eur(C)
        rows = [("Budget total avec votre apport", eur(C + x["app"])), ("Mensualité, assurance comprise", eur(Mc + Ma)),
                ("Coût des intérêts", eur(Mc * n - C)), ("Coût de l'assurance", eur(Ma * n))]
        warn = "Taux d'endettement maximal de 35 %, assurance comprise. " + warn
    else:
        C = x["mnt"]; b = C * x["ab"] / 100 * yrs; d = C * x["ad"] / 100 * yrs
        lib, main = "Votre économie estimée sur la durée du prêt", eur(max(0, b - d))
        rows = [("Coût avec l'assurance de la banque", eur(b)), ("Coût avec une assurance déléguée", eur(d)),
                ("Économie par mois", eur(max(0, b - d) / n))]
        warn = AVERT_ASS
    if mode != "ass" and x["tx"] + x["ass"] > usure["v"] - .3:
        alert = f"Attention : avec ces taux, le TAEG risque d'approcher le taux d'usure ({pc(usure['v'])}). Parlons-en."
    return lib, main, rows, alert, warn


def tableau_durees(D, mnt, ass):
    """Tableau « Comparer les durées » du simulateur de mensualité (même calcul que sim.js)."""
    a = ass / 100 / 12
    lignes = []
    for l in D["marche"]["lignes"]:
        n = l["d"] * 12; Mc = mnt * kf(l["v"], n); Ma = mnt * a
        lignes.append(f'<tr><td>{l["d"]} ans</td><td>{pc(l["v"])}</td><td>{eur(Mc + Ma)}</td><td>{eur(Mc * n - mnt + Ma * n)}</td></tr>')
    return "".join(lignes)


def legende_durees(D, mnt, ass):
    return f"Pour {eur(mnt)} empruntés, aux taux moyens de {D['marche']['mois']}, assurance de {pc(ass)} par an comprise."


def valeurs_guides(D):
    """Chiffres du guide « Combien emprunter avec 3 000 € » (balises {{…}})."""
    a = 0.30 / 100 / 12
    V = {"mois": D["marche"]["mois"], "source": D["marche"]["source"]}
    arr = lambda v: eur(round(v / 1000) * 1000)
    for l in D["marche"]["lignes"]:
        d = l["d"]; n = d * 12; k = kf(l["v"], n)
        C = 1050 / (k + a)
        V[f"tx{d}"] = pc(l["v"]); V[f"cap{d}"] = eur(C); V[f"cap{d}r"] = arr(C)
        V[f"cout{d}"] = eur(C * k * n - C + C * a * n)
        if d == 20:
            V["cap20br"] = arr(850 / (k + a))
            V["budget20r"] = arr(C + 20000)
            V["prix20r"] = arr((C + 20000) / 1.075)
    return V


def remplir(obj, V):
    if isinstance(obj, str):
        def rep(m):
            if m.group(1) not in V:
                raise KeyError(f"valeur {{{{{m.group(1)}}}}} inconnue")
            return V[m.group(1)]
        return re.sub(r"\{\{(\w+)\}\}", rep, obj)
    if isinstance(obj, (list, tuple)):
        return type(obj)(remplir(x, V) for x in obj)
    if isinstance(obj, dict):
        return {k: remplir(v, V) for k, v in obj.items()}
    return obj


# ----------------------------------------------------------------- pièces
def carte(slug, r=""):
    p = PAR_SLUG[slug]
    if slug in G.PAR_SLUG:
        return G.carte_service(p, r)
    return (f'<a class="sc" href="{r}{slug}.html">{G.icone(p["icone"], " g" if slug.startswith("guide") else "")}'
            f'<b>{e(p["court"])}</b><span>{typo(e(p["carte"]))}</span><i aria-hidden="true">→</i></a>')


def fil(*etapes):
    """Fil d'Ariane HTML : (libellé, lien) ; le dernier sans lien."""
    morceaux = []
    for i, (lib, h) in enumerate(etapes):
        if i == len(etapes) - 1:
            morceaux.append(f'<span aria-current="page">{e(lib)}</span>')
        else:
            morceaux.append(f'<a href="{h}">{e(lib)}</a>')
    return '<nav class="fil" aria-label="Fil d\'Ariane">' + '<span aria-hidden="true">›</span>'.join(morceaux) + "</nav>"


def fil_ld(url, *etapes):
    return {"@type": "BreadcrumbList", "@id": url + "#fil", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": lib, "item": h} for i, (lib, h) in enumerate(etapes)]}


def faq_ld(url, faq):
    return {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#page"}, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": G.sans_balises(a)}} for q, a in faq]}


def section(s, r=""):
    ident = ' id="%s"' % e(s["id"]) if s.get("id") else ""
    return '<section class="bloc"%s><h2>%s</h2>%s</section>' % (ident, typo(e(s["h"])), G.blocs_html(s["blocs"], r))


def cta_hero(proj):
    return (f'<div class="cta"><a class="btn g" href="{SITE["tel_href"]}">{TEL_SVG}<span>{SITE["tel"]}</span></a>'
            f'<a class="btn l" href="./?projet={e(G.quote(proj))}#contact">Demander à être rappelé</a>{boutons_plus()}</div>')


def page(titre, desc, url, graph, corps, og="website", actif=None):
    return G.tete(titre, desc, url, "", graph, og) + G.entete("", actif) + "<main>\n" + corps + "</main>\n" + G.pied("")


# ------------------------------------------------------------- simulateurs
def champ(ident, lib, val, step, mx=None, dec=False, cache=False):
    attrs = f'type="number" inputmode="{"decimal" if dec else "numeric"}" min="0"' + (f' max="{mx}"' if mx is not None else "") + f' step="{step}"'
    return f'<label class="i"{" hidden" if cache else ""}>{lib}<input id="{ident}" {attrs} value="{val}"></label>'


def page_simulateur(s, D):
    url = f"{BASE}{s['slug']}.html"
    mode = s["mode"]
    x = dict(DEFAUTS); x["tx"] = rate_for(D, x["dur"])
    lib, main, rows, alert, warn = calcul(mode, D, x)
    duree = ('<label class="i">Durée<select id="s-dur">'
             + "".join(f'<option value="{l["d"]}"{" selected" if l["d"] == 20 else ""}>{l["d"]} ans</option>' for l in D["marche"]["lignes"])
             + "</select></label>")
    taux = (champ("s-tx", "Taux du prêt (%)", f'{x["tx"]:.2f}', "0.01", 15, True)
            + champ("s-ass", "Assurance (% par an)", f'{x["ass"]:.2f}', "0.01", 2, True))
    note = f'<p class="small mute" style="grid-column:1/-1" id="s-note">{typo(e("Taux prérempli : taux moyen du marché sur 20 ans en " + D["marche"]["mois"] + ". Vous pouvez le modifier."))}</p>'
    if mode == "cap":
        champs = (champ("s-rev", "Revenus nets du foyer (€/mois)", x["rev"], "50") + champ("s-chg", "Crédits en cours (€/mois)", x["chg"], "10")
                  + champ("s-app", "Apport personnel (€)", x["app"], "1000") + duree + taux + note)
    elif mode == "men":
        champs = champ("s-mnt", "Montant emprunté (€)", x["mnt"], "1000") + duree + taux + note
    else:
        champs = (champ("s-mnt", "Montant emprunté (€)", x["mnt"], "1000") + duree
                  + champ("s-ab", "Assurance de la banque (% par an)", f'{x["ab"]:.2f}', "0.01", 2, True)
                  + champ("s-ad", "Assurance déléguée (% par an)", f'{x["ad"]:.2f}', "0.01", 2, True))
    donnees = {"mois": D["marche"]["mois"], "lignes": [{"d": l["d"], "v": l["v"]} for l in D["marche"]["lignes"]],
               "usure": [r["v"] for r in D["usure"]["immo"][:3]]}
    tab = ""
    if mode == "men":
        tab = (f'<div class="durees"><h2>Comparer les durées</h2><p class="mute" id="r-tabl">{typo(e(legende_durees(D, x["mnt"], x["ass"])))}</p>'
               '<div class="tbw"><table class="tb"><thead><tr><th>Durée</th><th>Taux moyen</th><th>Mensualité</th><th>Coût total du crédit</th></tr></thead>'
               f'<tbody id="r-tab">{tableau_durees(D, x["mnt"], x["ass"])}</tbody></table></div></div>')
    proj = "Assurance emprunteur" if mode == "ass" else "Achat de résidence principale"
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "@id": url + "#outil", "name": "Simulateur : " + s["court"], "url": url, "description": s["desc"],
         "applicationCategory": "FinanceApplication", "operatingSystem": "Tous (navigateur web)", "inLanguage": "fr-FR",
         "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "provider": {"@id": ORG}},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": s["titre"], "description": s["desc"], "inLanguage": "fr-FR",
         "isPartOf": {"@id": BASE + "#site"}, "mainEntity": {"@id": url + "#outil"}, "dateModified": D["maj"], "breadcrumb": {"@id": url + "#fil"}},
        fil_ld(url, ("Accueil", BASE), ("Simulateurs", BASE + "#simulateurs"), (s["court"], url)),
        faq_ld(url, s["faq"]),
    ]}
    rows_html = "".join(f"<dt>{typo(e(t))}</dt><dd>{v}</dd>" for t, v in rows)
    corps = f"""<section class="hero2">
  <div class="w">
    {fil(("Accueil", "./"), ("Simulateurs", "./#simulateurs"), (s["court"], ""))}
    <h1>{en_ligne(s["h1"])}</h1>
    <p class="lead">{en_ligne(s["intro"])}</p>
  </div>
</section>
<section class="simz">
  <div class="w">
    <div class="sim">
      <form class="f" id="simf" data-mode="{mode}" onsubmit="return false">{champs}</form>
      <div class="res2" aria-live="polite">
        <div id="r-lib">{e(lib)}</div>
        <div class="r" id="r-main">{main}</div>
        <dl id="r-dl">{rows_html}</dl>
        <p class="alert" id="r-alert">{typo(e(alert))}</p>
        <p class="warn" id="r-warn">{typo(e(warn))}</p>
        <a class="btn g" href="./?projet={e(G.quote(proj))}#contact">Faire étudier mon dossier</a>
      </div>
    </div>
    {tab}
  </div>
</section>
<script type="application/json" id="sim-data">{json.dumps(donnees, ensure_ascii=False)}</script>
<script src="sim.js" defer></script>
<div class="w txt">
{"".join(section(x_) for x_ in s["sections"])}
<section class="bloc"><h2>Questions fréquentes</h2>{G.faq_html(s["faq"], "")}</section>
<section class="bloc"><h2>À voir aussi</h2><div class="rel">{"".join(carte(l) for l in s["liens"])}</div></section>
</div>
{G.bande_contact("", proj)}"""
    return page(s["titre"], s["desc"], url, graph, corps, actif="simulateurs")


# ------------------------------------------------------------------ guides
def page_guide(g0, D):
    V = valeurs_guides(D)
    g = remplir(g0, V)
    url = f"{BASE}{g['slug']}.html"
    maj = D["maj"] if g["dynamique"] else MAJ_PLUS
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "headline": G.sans_balises(g["h1"]), "description": g["desc"],
         "datePublished": MAJ_PLUS, "dateModified": maj, "inLanguage": "fr-FR", "image": BASE + "og-image.jpg", "mainEntityOfPage": url,
         "author": {"@type": "Person", "@id": PERSONNE, "name": "Laurent Boyajean", "url": BASE + "qui-suis-je.html"},
         "publisher": {"@id": ORG}},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": g["titre"], "description": g["desc"], "inLanguage": "fr-FR",
         "isPartOf": {"@id": BASE + "#site"}, "dateModified": maj, "breadcrumb": {"@id": url + "#fil"}},
        fil_ld(url, ("Accueil", BASE), ("Fiches pratiques", BASE + "conseils.html"), (g["court"], url)),
        faq_ld(url, g["faq"]),
    ]}
    corps = f"""<section class="hero2">
  <div class="w">
    {fil(("Accueil", "./"), ("Fiches pratiques", "conseils.html"), (g["court"], ""))}
    <h1>{en_ligne(g["h1"])}</h1>
    <p class="lead">{en_ligne(g["intro"])}</p>
    <p class="auteur"><img src="photo.png" alt="" width="246" height="318"><span>Par <a href="qui-suis-je.html">Laurent Boyajean</a>, courtier à Mauguio · Mis à jour le {G.jour(maj)}</span></p>
  </div>
</section>
<div class="w txt">
{"".join(section(x_) for x_ in g["sections"])}
<section class="bloc"><h2>Questions fréquentes</h2>{G.faq_html(g["faq"], "")}</section>
<section class="bloc"><h2>À voir aussi</h2><div class="rel">{"".join(carte(l) for l in g["liens"])}</div></section>
</div>
{G.bande_contact("", "Achat de résidence principale" if "emprunt" in g["slug"] or "achat" in g["slug"] else "Assurance auto")}"""
    return page(g["titre"], g["desc"], url, graph, corps, "article", actif="conseils")


def page_sommaire(archive):
    url = BASE + "conseils.html"
    titre = "Fiches pratiques pour votre crédit et vos assurances | Assurelo"
    desc = "Les fiches pratiques d'Assurelo, courtier à Mauguio : premier achat immobilier, combien emprunter selon vos revenus, changer d'assurance auto. Pas à pas et à jour."
    items = [g["slug"] for g in GUIDES]
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": titre, "description": desc, "inLanguage": "fr-FR",
         "isPartOf": {"@id": BASE + "#site"}, "dateModified": MAJ_PLUS, "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{BASE}{sl}.html", "name": PAR_SLUG[sl]["court"]} for i, sl in enumerate(items)]}},
        fil_ld(url, ("Accueil", BASE), ("Fiches pratiques", url)),
    ]}
    corps = f"""<section class="hero2">
  <div class="w">
    {fil(("Accueil", "./"), ("Fiches pratiques", ""))}
    <h1>Fiches pratiques : <em>préparez votre projet</em></h1>
    <p class="lead">Des fiches pratiques pour avancer pas à pas : les étapes, les délais et les règles à connaître, expliqués simplement. Elles restent valables dans le temps et sont mises à jour quand les règles changent. Pour l'actualité de la semaine, voyez la page <a href="actualites.html" style="color:#fff;font-weight:700">Actualités</a>.</p>
  </div>
</section>
<div class="w">
<section class="bloc" id="conseils"><h2>Toutes les fiches</h2><div class="rel">{"".join(carte(g["slug"]) for g in GUIDES)}</div></section>
</div>
{G.bande_contact("", "")}"""
    return page(titre, desc, url, graph, corps, actif="conseils")


# ------------------------------------------------------------ qui suis-je
def page_apropos():
    A = APROPOS
    url = f"{BASE}{A['slug']}.html"
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfilePage", "@id": url + "#page", "url": url, "name": A["titre"], "description": A["desc"], "inLanguage": "fr-FR",
         "isPartOf": {"@id": BASE + "#site"}, "dateModified": MAJ_PLUS, "mainEntity": {"@id": PERSONNE}, "breadcrumb": {"@id": url + "#fil"}},
        {"@type": "Person", "@id": PERSONNE, "name": "Laurent Boyajean", "url": url, "image": BASE + "photo.png",
         "jobTitle": "Courtier en crédit immobilier et en assurance", "worksFor": {"@id": ORG},
         "description": "Finance des entreprises et des particuliers depuis octobre 2003 ; courtier indépendant en crédit et en assurance depuis décembre 2016.",
         "alumniOf": {"@type": "CollegeOrUniversity", "name": "Sup de Co Montpellier"},
         "workLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "streetAddress": "137 rue Madeleine Brès",
                                                         "postalCode": "34130", "addressLocality": "Mauguio", "addressCountry": "FR"}},
         "knowsAbout": ["crédit immobilier", "assurance emprunteur", "regroupement de crédits", "renégociation de prêt", "assurance professionnelle", "assurance des particuliers"],
         "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "Immatriculation ORIAS",
                            "name": "Courtier en opérations de banque et en services de paiement (COBSP) et courtier en assurance (COA), ORIAS n° 17 000 527",
                            "recognizedBy": {"@type": "Organization", "name": "ORIAS", "url": "https://www.orias.fr"}}]},
        fil_ld(url, ("Accueil", BASE), ("Qui suis-je ?", url)),
    ]}
    parcours = ""
    if A["parcours"]:
        parcours = section({"h": "Mon parcours", "blocs": [("p", t) for t in A["parcours"]]})
    avis = "".join(f'<figure class="avis"><i class="stars" aria-hidden="true">★★★★★</i><blockquote>{typo(e(t))}</blockquote><figcaption>{e(n)}, avis Google</figcaption></figure>'
                   for n, t in [("Virginie F.", "Son accompagnement a abouti à l'achat de notre nouvelle maison !"),
                                ("Salomé M.", "Les informations et les conseils sont toujours au plus justes."),
                                ("Laurence B.", "Très réactif, prix très intéressants et suivi assuré")])
    corps = f"""<section class="hero2 moi">
  <div class="w">
    {fil(("Accueil", "./"), ("Qui suis-je ?", ""))}
    <div class="moig">
      <div><h1>{en_ligne(A["h1"])}</h1>
      <p class="lead">{en_ligne(A["intro"])}</p>
      {cta_hero("Autre demande")}
      <a class="gnote" href="{e(SITE['google'])}" target="_blank" rel="noopener"><i class="stars" aria-hidden="true">★★★★★</i> {SITE['note']} sur 5, {SITE['nb']} avis Google</a></div>
      <figure class="portrait"><img src="photo.png" alt="Laurent Boyajean, courtier Assurelo à Mauguio" width="246" height="318"><figcaption>Laurent Boyajean</figcaption></figure>
    </div>
  </div>
</section>
<div class="w txt">
{parcours}{"".join(section(x_) for x_ in A["sections"])}
<section class="bloc"><h2>Ce qu'en disent mes clients</h2><div class="aviss">{avis}</div>
<p style="margin-top:20px"><a href="{e(SITE['google'])}" target="_blank" rel="noopener">Lire les {SITE['nb']} avis sur Google</a></p></section>
<section class="bloc"><h2>Me rencontrer</h2><p>Au cabinet, au {e(SITE['adresse'])}, du lundi au vendredi de 9 h à 19 h 30 et le samedi de 9 h à 12 h 30, sur rendez-vous. Je peux aussi suivre votre dossier par téléphone, par e-mail ou en visio, où que vous soyez.</p>
<p><a href="{e(SITE['iti'])}" target="_blank" rel="noopener">Itinéraire vers le cabinet</a></p></section>
</div>
{G.bande_contact("", "")}"""
    return page(A["titre"], A["desc"], url, graph, corps, "profile", actif="moi")


# ------------------------------------------------------ envoi de documents
PROJETS = [("Crédit", ["Achat de résidence principale", "Investissement locatif", "Renégociation ou rachat de prêt", "Regroupement de crédits", "Assurance emprunteur"]),
           ("Assurance des professionnels", ["RC professionnelle", "Assurance décennale", "Flotte automobile"]),
           ("Assurance des particuliers", ["Assurance habitation", "Assurance auto", "Assurance moto", "Assurance bateau"])]
ACCEPT = ".pdf,.jpg,.jpeg,.png,.heic,.heif,.doc,.docx,.xls,.xlsx,.odt"


def onglets_contact():
    """Onglets « Demander à être rappelé » / « Envoyer des documents » de la section Contact de l'accueil."""
    if not reglages()["documents"]:
        return ""
    return ('<button type="button" role="tab" id="t-cf" aria-controls="cf" aria-selected="true">Demander à être rappelé</button>'
            '<button type="button" role="tab" id="t-docf" aria-controls="docf" aria-selected="false">Envoyer des documents</button>')


def form_documents():
    """Formulaire d'envoi de documents (FormSubmit), à côté du formulaire de rappel sur l'accueil."""
    R = reglages()
    if not R["documents"]:
        return ""
    A = DOCUMENTS
    options = "".join(f'<optgroup label="{e(g)}">' + "".join(f"<option>{e(o)}</option>" for o in opts) + "</optgroup>" for g, opts in PROJETS)
    fichiers = "".join(f'<label class="i fich">Document {i}<input type="file" name="Document_{i}" accept="{ACCEPT}"{" required" if i == 1 else ""}></label>'
                       for i in range(1, 7))
    action = "https://formsubmit.co/" + e(R["documents"])
    wa = f' ou sur <a href="https://wa.me/{R["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a>' if R["whatsapp"] else ""
    credit, assur = A["sections"][0]["blocs"][1][1], A["sections"][0]["blocs"][2][1]
    pieces = ('<details class="pieces"><summary>Quelles pièces envoyer ?</summary><p><b>Crédit immobilier ou rachat de prêt :</b></p><ul>'
              + "".join(f"<li>{typo(e(x))}</li>" for x in credit) + f"</ul><p>{typo(e(assur))}</p></details>")
    return f"""<form class="cf" id="docf" action="{action}" method="POST" enctype="multipart/form-data">
      <h3>Envoyer des documents</h3>
      <p id="d-ok" hidden>Merci, vos documents sont bien envoyés. Ils arrivent directement dans ma boîte e-mail ; vous pouvez en ajouter d'autres ci-dessous.</p>
      <input type="hidden" name="_subject" value="Documents reçus depuis assurelo.fr">
      <input type="hidden" name="_next" value="{BASE}?documents=ok#contact">
      <input type="hidden" name="_template" value="table">
      <div class="two"><label class="i">Nom et prénom<input name="Nom" id="d-nom" required autocomplete="name"></label>
      <label class="i">Téléphone<input name="Telephone" type="tel" autocomplete="tel"></label></div>
      <div class="two"><label class="i">E-mail<input name="email" type="email" required autocomplete="email"></label>
      <label class="i">Votre projet<select name="Projet" id="d-proj">{options}<option>Autre demande</option></select></label></div>
      {pieces}
      <div class="fichs">{fichiers}</div>
      <button type="button" class="btn l2" id="d-plus" hidden>+ Ajouter un document</button>
      <p class="small" id="d-total" aria-live="polite"></p>
      <label class="i">Un mot pour accompagner l'envoi (facultatif)<textarea name="Message" rows="3"></textarea></label>
      <button class="btn" type="submit" id="d-btn">Envoyer mes documents</button>
      <p class="small mute">PDF, photos (JPG, PNG, HEIC) ou fichiers Office, 10 Mo au total par envoi : au-delà, faites plusieurs envois. Une vérification anti-robot peut vous être demandée. Vos documents servent uniquement à l'étude de votre dossier (<a href="#mentions">données personnelles</a>).</p>
      <p class="small mute">Un souci pendant l'envoi ? Envoyez-les par e-mail à <a href="mailto:{SITE['email']}">{SITE['email']}</a>{wa}.</p>
    </form>
    <script>
    (() => {{
      const z = document.getElementById("cfz"), f = document.getElementById("docf"), cf = document.getElementById("cf");
      const tabs = [document.getElementById("t-cf"), document.getElementById("t-docf")];
      const montre = docs => {{ cf.hidden = docs; f.hidden = !docs; tabs[0].setAttribute("aria-selected", !docs); tabs[1].setAttribute("aria-selected", docs); }};
      z.classList.add("onglets");
      tabs[0].addEventListener("click", () => montre(false)); tabs[1].addEventListener("click", () => montre(true));
      const q = new URLSearchParams(location.search);
      montre(q.has("documents") || q.get("form") === "documents" || location.hash === "#documents");
      if (q.get("documents") === "ok") document.getElementById("d-ok").hidden = false;
      document.addEventListener("click", ev => {{ const a = ev.target.closest && ev.target.closest('a[href$="form=documents#contact"]');
        if (a && (location.pathname.endsWith("/") || location.pathname.endsWith("index.html"))) {{ ev.preventDefault(); montre(true); document.getElementById("contact").scrollIntoView(); }} }});
      const MAX = 9.5 * 1048576, info = document.getElementById("d-total"), plus = document.getElementById("d-plus");
      const zones = [...f.querySelectorAll(".fich")];
      zones.slice(1).forEach(x => x.hidden = true); plus.hidden = false;
      plus.addEventListener("click", () => {{ const x = zones.find(y => y.hidden); if (x) {{ x.hidden = false; x.querySelector("input").focus(); }} plus.hidden = !zones.some(y => y.hidden); }});
      const total = () => [...f.querySelectorAll("input[type=file]")].reduce((s, i) => s + [...i.files].reduce((a, b) => a + b.size, 0), 0);
      const mo = v => v < 104858 ? "moins de 0,1\u00a0Mo" : (v / 1048576).toLocaleString("fr-FR", {{maximumFractionDigits: 1}}) + "\u00a0Mo";
      const maj = () => {{ const t = total(); info.classList.toggle("trop", t > MAX);
        info.textContent = !t ? "" : t > MAX ? `Total : ${{mo(t)}}, au-delà du maximum de 9,5\u00a0Mo. Retirez un fichier et envoyez-le dans un second envoi.` : `Total : ${{mo(t)}} sur 9,5\u00a0Mo maximum.`; }};
      f.addEventListener("change", maj);
      f.addEventListener("submit", ev => {{
        if (total() > MAX) {{ ev.preventDefault(); maj(); info.scrollIntoView({{block: "center"}}); return; }}
        f.querySelector("[name=_subject]").value = `Documents de ${{document.getElementById("d-nom").value}} – ${{document.getElementById("d-proj").value}}`;
        const b = document.getElementById("d-btn"); b.textContent = "Envoi en cours…"; setTimeout(() => b.disabled = true, 0);
      }});
    }})();
    </script>"""


def page_redirection(cible, titre):
    """Ancienne adresse : petite page qui renvoie vers la nouvelle."""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{e(titre)} | Assurelo</title>
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={e(cible)}">
</head>
<body>
<p><a href="{e(cible)}">{e(titre)}</a></p>
</body>
</html>
"""


# ------------------------------------------------ page « courtier à Mauguio »
def page_local():
    horaires = "du lundi au vendredi de 9 h à 19 h 30, le samedi de 9 h à 12 h 30"
    A = remplir(LOCAL, {"adresse": SITE["adresse"], "horaires": horaires, "communes": ", ".join(COMMUNES[:-1]) + " et " + COMMUNES[-1]})
    url = f"{BASE}{A['slug']}.html"
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": A["titre"], "description": A["desc"], "inLanguage": "fr-FR",
         "isPartOf": {"@id": BASE + "#site"}, "about": {"@id": ORG}, "dateModified": MAJ_PLUS, "breadcrumb": {"@id": url + "#fil"},
         "mentions": [{"@type": "City", "name": c} for c in ["Mauguio", "Carnon"] + COMMUNES]},
        fil_ld(url, ("Accueil", BASE), ("Courtier à Mauguio", url)),
        faq_ld(url, A["faq"]),
    ]}
    avis = "".join(f'<figure class="avis"><i class="stars" aria-hidden="true">★★★★★</i><blockquote>{typo(e(t))}</blockquote><figcaption>{e(n)}, avis Google</figcaption></figure>'
                   for n, t in [("Virginie F.", "Son accompagnement a abouti à l'achat de notre nouvelle maison !"),
                                ("Laurence B.", "Très réactif, prix très intéressants et suivi assuré"),
                                ("Salomé M.", "Les informations et les conseils sont toujours au plus justes.")])
    corps = f"""<section class="hero2">
  <div class="w">
    {fil(("Accueil", "./"), ("Courtier à Mauguio", ""))}
    <h1>{en_ligne(A["h1"])}</h1>
    <p class="lead">{en_ligne(A["intro"])}</p>
    {cta_hero("Autre demande")}
    <a class="gnote" href="{e(SITE['google'])}" target="_blank" rel="noopener"><i class="stars" aria-hidden="true">★★★★★</i> {SITE['note']} sur 5, {SITE['nb']} avis Google</a>
  </div>
</section>
<div class="w txt">
{"".join(section(x_) for x_ in A["sections"])}
<section class="bloc"><h2>Ce qu'en disent mes clients</h2><div class="aviss">{avis}</div>
<p style="margin-top:20px"><a href="{e(SITE['google'])}" target="_blank" rel="noopener">Lire les {SITE['nb']} avis sur Google</a> · <a href="{e(SITE['iti'])}" target="_blank" rel="noopener">Itinéraire vers le cabinet</a></p></section>
<section class="bloc"><h2>Questions fréquentes</h2>{G.faq_html(A["faq"], "")}</section>
</div>
{G.bande_contact("", "")}"""
    return page(A["titre"], A["desc"], url, graph, corps)

"""Contenu des pages services du site Assurelo.

Mise en forme minimale dans les textes :
  *mot*          -> mis en valeur (titres h1 uniquement)
  [texte](lien)  -> lien
Blocs : ("p", texte), ("ul", [éléments]), ("box", texte) pour un encadré « Bon à savoir ».
Après une modification, lancer « python3 -B maj_page.py » à la racine du dépôt.
"""

# Date de dernière révision du contenu des pages services (sitemap, JSON-LD)
MAJ_PAGES = "2026-12-19"

GROUPES = {
    "credit": "Crédit",
    "pro": "Assurances des professionnels",
    "part": "Assurances des particuliers",
}

# Icônes au trait (24 x 24), dans le style de la page d'accueil
I = {
    "maison": "M4 11 12 4l8 7M7 9.5V20h10V9.5M10 20v-5h4v5",
    "fleches": "M4 8h14l-3-3M20 16H6l3 3",
    "aimant": "M5 5v6a7 7 0 0 0 14 0V5M12 18v3M9 21h6",
    "bouclier": "M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6zM9 12l2 2 4-4",
    "mallette": "M4 8h16v11H4zM9 8V5h6v3M4 13h16",
    "chantier": "M3 20h18M5 20V11l7-5 7 5v9M9 20v-5h6v5M2 12l10-7 10 7",
    "flotte": "M3 16V9l2-4h9l2 4v7M3 16h13M6 16v2M13 16v2M16 11h3l2 3v2h-5M18 16v2",
    "habitation": "M3 11 12 4l9 7M6 9v11h12V9M10 20v-6h4v6",
    "auto": "M4 16v-4l2-5h12l2 5v4M4 16h16M7 16v2M17 16v2M6 12h12",
    "moto": "M5 17a3 3 0 1 0 0-.01M19 17a3 3 0 1 0 0-.01M5 17l4-6h5l3 6M14 11l2-4h3",
    "bateau": "M3 17h18l-2 4H5zM12 3v14M12 4l6 10H12M12 7 7 14h5",
}

PAGES = [
    # ------------------------------------------------------------------ CRÉDIT
    dict(
        slug="pret-immobilier", groupe="credit", court="Prêt immobilier", icone=I["maison"],
        proj="Achat de résidence principale", type="Courtage en crédit immobilier",
        titre="Prêt immobilier à Mauguio et Montpellier | Assurelo",
        desc="Courtier en prêt immobilier à Mauguio, près de Montpellier : achat de résidence principale, investissement locatif, prêts aidés. Votre dossier présenté aux banques.",
        h1="Votre prêt immobilier, *négocié pour vous*",
        intro="Premier achat, nouvelle résidence principale ou investissement locatif : nous préparons votre dossier, le présentons aux banques et négocions le taux, l'assurance et les frais, de la première simulation jusqu'à la signature chez le notaire.",
        carte="Premier achat ou nouveau projet : capacité d'emprunt, meilleur taux et prêts aidés quand vous y avez droit.",
        sections=[
            dict(h="Ce que nous faisons pour vous", blocs=[
                ("ul", [
                    "Calculer votre capacité d'emprunt réelle, assurance comprise, avant même vos premières visites.",
                    "Monter un dossier solide : revenus, apport, épargne, tenue des comptes.",
                    "Le présenter aux banques avec lesquelles nous travaillons et négocier le taux, l'assurance, la garantie et les frais de dossier.",
                    "Relire les offres avec vous et vous accompagner jusqu'à la signature.",
                ]),
            ]),
            dict(h="Les règles que les banques appliquent", blocs=[
                ("p", "Depuis 2022, les banques doivent respecter les normes du Haut Conseil de stabilité financière (HCSF) : un taux d'endettement de 35 % au plus, assurance comprise, et une durée de 25 ans au plus. La durée peut aller jusqu'à 27 ans quand l'entrée dans le logement est différée, par exemple pour un achat dans le neuf ou une construction."),
                ("p", "Les banques peuvent déroger à ces règles pour 20 % de leurs nouveaux crédits, une marge réservée en grande partie à l'achat de la résidence principale. Le reste à vivre, la stabilité des revenus et l'apport comptent aussi beaucoup."),
            ]),
            dict(h="Les prêts aidés", blocs=[
                ("p", "Selon votre situation, une partie du financement peut venir d'un prêt à taux zéro (PTZ), d'un prêt Action Logement ou d'autres prêts aidés. Leurs conditions (revenus, zone, type de logement) changent régulièrement : nous vérifions ce à quoi vous avez droit au moment de votre projet."),
            ]),
            dict(h="Investissement locatif", id="investissement-locatif", blocs=[
                ("p", "Pour un achat destiné à la location, le montage compte autant que le taux. Les banques retiennent en général une partie des loyers attendus, souvent autour de 70 %, dans le calcul de vos revenus."),
                ("p", "La durée, un éventuel différé, le choix de l'assurance et de la garantie changent la rentabilité de l'opération : nous les étudions avec vous avant de solliciter les banques."),
            ]),
            dict(blocs=[
                ("box", "Après réception de l'offre de prêt, vous disposez d'un délai de réflexion de 10 jours avant de pouvoir l'accepter. Si le prêt n'est pas obtenu, le vendeur doit vous rembourser les sommes versées."),
            ]),
        ],
        faq=[
            ("Combien coûte un courtier en crédit ?", "Nos honoraires vous sont présentés par écrit dès le départ, dans la convention que nous signons ensemble. Aucune somme ne peut vous être demandée avant l'obtention de votre prêt. Si le financement n'aboutit pas, vous ne nous devez rien."),
            ("Quel apport faut-il pour acheter ?", "Les banques demandent le plus souvent un apport couvrant au moins les frais de notaire et de garantie. Un financement avec peu d'apport reste possible pour certains profils, notamment les jeunes actifs aux revenus solides."),
            ("Ma banque a refusé mon dossier, est-ce terminé ?", "Non. Chaque banque a ses propres critères et ses priorités du moment. Un dossier refusé par l'une peut être accepté par une autre, parfois avec un montage différent : durée, apport, assurance ou garantie."),
        ],
        liens=["assurance-emprunteur", "renegociation-pret-immobilier", "assurance-habitation"],
    ),
    dict(
        slug="renegociation-pret-immobilier", groupe="credit", court="Renégociation et rachat de prêt", icone=I["fleches"],
        proj="Renégociation ou rachat de prêt", type="Renégociation et rachat de prêt immobilier",
        titre="Renégociation et rachat de prêt immobilier | Assurelo",
        desc="Faire baisser le coût de votre prêt immobilier : renégociation avec votre banque ou rachat par une autre. Gain réel calculé frais compris, par un courtier à Mauguio.",
        h1="Renégocier ou faire racheter *votre prêt immobilier*",
        intro="Votre prêt a été signé à un taux élevé ? Avant toute démarche, nous calculons le gain réel, une fois déduits les indemnités de remboursement anticipé, les frais de dossier et le coût d'une nouvelle garantie.",
        carte="Votre prêt a été signé à un taux élevé ? Nous chiffrons le gain réel, frais compris, avant toute démarche.",
        sections=[
            dict(h="Deux façons de faire baisser votre crédit", blocs=[
                ("ul", [
                    "La renégociation : votre banque accepte de baisser le taux de votre prêt, par un avenant au contrat.",
                    "Le rachat de prêt : une autre banque rembourse votre prêt et vous en accorde un nouveau, à de meilleures conditions.",
                ]),
                ("p", "Une proposition de rachat d'une banque concurrente est souvent le meilleur argument pour obtenir un geste de votre banque."),
            ]),
            dict(h="Ce que coûte l'opération", blocs=[
                ("p", "Un rachat entraîne souvent des indemnités de remboursement anticipé (IRA). La loi les plafonne au plus faible de deux montants : six mois d'intérêts sur le capital remboursé, au taux moyen du prêt, et 3 % du capital restant dû avant le remboursement. Certains contrats prévoient des indemnités réduites, voire nulles : nous lisons le vôtre."),
                ("p", "S'y ajoutent les frais de dossier de la nouvelle banque et le coût d'une nouvelle garantie (caution ou hypothèque)."),
            ]),
            dict(h="Quand est-ce intéressant ?", blocs=[
                ("p", "Le gain dépend de l'écart de taux, du capital restant dû et de la durée restante. Les intérêts se paient surtout en début de prêt : l'opération est en général plus avantageuse dans la première moitié du crédit."),
                ("p", "Nous vous présentons un comparatif chiffré, coût total avant et après, pour décider en connaissance de cause."),
            ]),
            dict(blocs=[
                ("box", "Pensez aussi à l'assurance : depuis la loi Lemoine, vous pouvez changer d'[assurance emprunteur](assurance-emprunteur.html) à tout moment, sans toucher à votre prêt. C'est parfois la façon la plus simple de réduire votre mensualité."),
            ]),
        ],
        faq=[
            ("Ma banque peut-elle refuser de renégocier ?", "Oui, rien ne l'y oblige. C'est pourquoi nous sollicitons aussi d'autres banques : une offre de rachat concurrente change souvent la discussion."),
            ("Puis-je inclure d'autres crédits dans l'opération ?", "Oui, c'est alors un [regroupement de crédits](regroupement-de-credits.html) : votre prêt immobilier et vos autres crédits sont réunis en un seul."),
            ("Le rachat change-t-il mon assurance de prêt ?", "Un nouveau prêt demande une assurance pour ce prêt. C'est l'occasion de choisir un contrat moins cher, aux garanties équivalentes à celles exigées par la nouvelle banque."),
        ],
        liens=["assurance-emprunteur", "regroupement-de-credits", "pret-immobilier"],
    ),
    dict(
        slug="regroupement-de-credits", groupe="credit", court="Regroupement de crédits", icone=I["aimant"],
        proj="Regroupement de crédits", type="Regroupement de crédits",
        titre="Regroupement de crédits à Mauguio | Assurelo",
        desc="Regroupement de crédits : réunir vos prêts en un seul, avec une mensualité adaptée à votre budget. Étude personnalisée par un courtier à Mauguio, près de Montpellier.",
        h1="Regroupement de crédits : *une seule mensualité*",
        intro="Crédit auto, crédits à la consommation, crédit renouvelable, prêt immobilier : le regroupement réunit plusieurs crédits en un seul, avec une seule mensualité, adaptée à votre budget.",
        carte="Plusieurs crédits réunis en un seul, avec une mensualité adaptée à votre budget. Allonger la durée augmente le coût total.",
        sections=[
            dict(h="Comment ça marche", blocs=[
                ("p", "Un établissement spécialisé rembourse vos crédits en cours et vous accorde un nouveau prêt unique. Vous n'avez plus qu'une échéance et un seul interlocuteur. L'opération peut aussi inclure une somme pour financer un projet."),
            ]),
            dict(h="Ce qu'il faut savoir avant de vous engager", blocs=[
                ("ul", [
                    "Réduire la mensualité passe le plus souvent par un allongement de la durée : le coût total du crédit augmente. Nous vous montrons les deux chiffres avant toute décision.",
                    "Si les crédits immobiliers représentent plus de 60 % de l'opération, ce sont les règles du crédit immobilier qui s'appliquent, avec un délai de réflexion de 10 jours. Sinon, ce sont celles du crédit à la consommation, avec un délai de rétractation de 14 jours.",
                    "Une garantie sur votre logement peut être demandée : en cas de défaut de remboursement, le bien peut alors être saisi.",
                ]),
            ]),
            dict(h="Notre rôle", blocs=[
                ("p", "Pour le regroupement de crédits, Laurent Boyajean intervient comme mandataire de FBS CONSULTING (ORIAS n° 19 003 084). Nous analysons vos crédits, votre budget et votre reste à vivre, puis vous présentons une solution chiffrée, coût total compris, avant toute demande."),
            ]),
            dict(blocs=[
                ("box", "Attention ! Un crédit coûte de l'argent et doit être remboursé. Vérifiez vos capacités de remboursement avant de vous engager."),
            ]),
        ],
        faq=[
            ("Quels crédits peut-on regrouper ?", "Les crédits à la consommation (prêt personnel, crédit auto, crédit renouvelable) et, le cas échéant, le prêt immobilier. Certaines dettes peuvent aussi être intégrées, selon les établissements."),
            ("Le regroupement fait-il baisser le coût de mes crédits ?", "Pas forcément : il baisse surtout la mensualité. Si la durée s'allonge, le coût total augmente. C'est pourquoi nous comparons toujours la situation avant et après."),
            ("Et si seul mon prêt immobilier est trop cher ?", "Dans ce cas, une [renégociation ou un rachat de prêt](renegociation-pret-immobilier.html) est souvent plus adapté qu'un regroupement."),
        ],
        liens=["renegociation-pret-immobilier", "assurance-emprunteur", "pret-immobilier"],
    ),
    dict(
        slug="assurance-emprunteur", groupe="credit", court="Assurance emprunteur", icone=I["bouclier"],
        proj="Assurance emprunteur", type="Assurance emprunteur",
        titre="Assurance emprunteur : changer et économiser | Assurelo",
        desc="Changez d'assurance de prêt immobilier à tout moment grâce à la loi Lemoine, avec des garanties équivalentes. Économie calculée sur la durée restante. Courtier à Mauguio.",
        h1="Assurance emprunteur : *payez le juste prix*",
        intro="L'assurance pèse lourd dans le coût d'un prêt immobilier, et elle n'a pas à être celle de votre banque. Depuis la loi Lemoine, vous pouvez en changer à tout moment, avec des garanties équivalentes.",
        carte="Vous pouvez changer d'assurance de prêt à tout moment. Sur la durée d'un crédit, l'économie se chiffre souvent en milliers d'euros.",
        sections=[
            dict(h="À la signature ou en cours de prêt", blocs=[
                ("p", "Vous n'êtes pas obligé de prendre l'assurance proposée par la banque : vous pouvez choisir un autre contrat, c'est la délégation d'assurance. Depuis la loi Lemoine, le changement est possible à tout moment et sans frais : depuis le 1er juin 2022 pour les nouveaux prêts, et depuis le 1er septembre 2022 pour les contrats en cours."),
            ]),
            dict(h="La règle : des garanties équivalentes", blocs=[
                ("p", "La banque ne peut refuser un nouveau contrat que s'il n'offre pas un niveau de garantie équivalent à celui qu'elle exige (décès, perte totale et irréversible d'autonomie, incapacité, invalidité). Elle doit motiver un refus et ne peut pas modifier le taux de votre prêt en contrepartie."),
            ]),
            dict(h="Moins de formalités médicales", blocs=[
                ("p", "Le questionnaire de santé est supprimé quand la part assurée ne dépasse pas 200 000 € par personne et que le prêt se termine avant vos 60 ans. Le droit à l'oubli permet aussi, cinq ans après la fin du traitement, de ne plus déclarer un ancien cancer ou une hépatite C."),
            ]),
            dict(h="Ce que nous faisons", blocs=[
                ("ul", [
                    "Lire les garanties exigées par votre banque, telles qu'elles figurent dans sa fiche standardisée d'information.",
                    "Rechercher un contrat aux garanties équivalentes et comparer le coût sur toute la durée restante.",
                    "Préparer la demande de substitution et suivre la réponse de la banque.",
                ]),
            ]),
        ],
        faq=[
            ("Quand l'économie est-elle la plus forte ?", "Le plus souvent dans les premières années du prêt, quand le capital restant dû est encore élevé. Nous calculons l'économie sur la durée restante de votre crédit."),
            ("Changer d'assurance peut-il m'aider à obtenir mon prêt ?", "Oui. L'assurance entre dans le TAEG, qui ne doit pas dépasser le taux d'usure. Un contrat moins cher peut faire repasser un dossier sous ce plafond."),
            ("Ma banque peut-elle refuser ?", "Seulement si les garanties du nouveau contrat ne sont pas équivalentes à celles qu'elle exige, et elle doit motiver son refus."),
        ],
        liens=["pret-immobilier", "renegociation-pret-immobilier", "assurance-habitation"],
    ),
    # ------------------------------------------------------ ASSURANCES PRO
    dict(
        slug="assurance-rc-pro", groupe="pro", court="Responsabilité civile professionnelle", icone=I["mallette"],
        proj="RC professionnelle", type="Courtage en assurance responsabilité civile professionnelle",
        titre="Assurance RC pro à Mauguio et Montpellier | Assurelo",
        desc="Responsabilité civile professionnelle : protégez votre activité contre les dommages causés à vos clients. Obligatoire pour de nombreux métiers. Courtier à Mauguio.",
        h1="Responsabilité civile professionnelle : *protégez votre activité*",
        intro="Une erreur, un oubli, un accident chez un client : la RC pro prend en charge les dommages que votre activité cause à d'autres. Nous recherchons un contrat adapté à votre métier.",
        carte="Les dommages que votre activité cause à vos clients ou à des tiers. Obligatoire pour de nombreux métiers.",
        sections=[
            dict(h="À quoi sert la RC pro ?", blocs=[
                ("p", "Elle couvre les conséquences financières des dommages corporels, matériels ou immatériels causés à des tiers (clients, fournisseurs, passants) dans le cadre de votre activité. Sans assurance, l'indemnisation est à votre charge et peut mettre l'entreprise en difficulté."),
            ]),
            dict(h="Est-elle obligatoire ?", blocs=[
                ("p", "Elle l'est pour de nombreuses professions réglementées : métiers de la santé, du droit, de l'immobilier, du bâtiment, intermédiaires en assurance ou en crédit… Pour les autres activités, la loi ne l'impose pas, mais elle reste vivement conseillée et souvent demandée par les clients ou les donneurs d'ordre."),
            ]),
            dict(h="Ce que nous regardons avec vous", blocs=[
                ("ul", [
                    "Les activités exactes déclarées au contrat : un dommage lié à une activité non déclarée peut ne pas être couvert.",
                    "Les plafonds de garantie et les franchises.",
                    "Les exclusions, et les garanties complémentaires utiles : protection juridique, assurance des locaux et du matériel.",
                ]),
            ]),
            dict(blocs=[
                ("box", "Artisan du bâtiment ? La RC pro ne remplace pas l'[assurance décennale](assurance-decennale.html), obligatoire pour les travaux de construction."),
            ]),
        ],
        faq=[
            ("Micro-entrepreneur, suis-je concerné ?", "Oui, les règles dépendent du métier, pas du statut : si votre activité impose une RC pro, vous devez la souscrire, même en micro-entreprise."),
            ("Quelle différence avec la RC exploitation ?", "La RC exploitation couvre les accidents survenus pendant votre activité, par exemple un client qui se blesse dans vos locaux. La RC pro couvre les dommages liés à la prestation elle-même, comme une erreur de conseil ou un défaut d'exécution. Beaucoup de contrats réunissent les deux."),
        ],
        liens=["assurance-decennale", "assurance-flotte-automobile", "assurance-habitation"],
    ),
    dict(
        slug="assurance-decennale", groupe="pro", court="Assurance décennale, bâtiment et piscine", icone=I["chantier"],
        proj="Assurance décennale", type="Courtage en assurance de responsabilité civile décennale",
        titre="Assurance décennale bâtiment et piscine | Assurelo",
        desc="Assurance décennale pour les artisans du bâtiment et les piscinistes : obligatoire avant l'ouverture du chantier. Étude de vos activités par un courtier à Mauguio.",
        h1="Assurance décennale : *bâtiment et piscine*",
        intro="Artisan, entreprise du bâtiment ou constructeur de piscines : la responsabilité décennale vous engage pendant dix ans après la réception des travaux. Nous recherchons l'assurance adaptée à vos activités.",
        carte="Obligatoire pour les artisans du bâtiment et les piscinistes, dès l'ouverture du chantier.",
        sections=[
            dict(h="Une assurance obligatoire", blocs=[
                ("p", "Tout constructeur d'un ouvrage doit être assuré en responsabilité civile décennale et pouvoir le justifier dès l'ouverture du chantier. Pendant dix ans après la réception, il répond des dommages qui compromettent la solidité de l'ouvrage ou le rendent impropre à sa destination (article 1792 du Code civil)."),
                ("p", "Travailler sans décennale expose à des sanctions pénales : jusqu'à six mois d'emprisonnement et 75 000 € d'amende."),
            ]),
            dict(h="Piscines : une activité à part entière", blocs=[
                ("p", "Une piscine enterrée ou semi-enterrée est un ouvrage : le pisciniste qui la construit ou la rénove est soumis à la garantie décennale. Une fissure de structure ou un défaut d'étanchéité qui rend le bassin inutilisable peut relever de cette garantie, avec des réparations coûteuses."),
                ("p", "D'où l'importance de déclarer précisément chacune de vos activités : terrassement, maçonnerie, étanchéité, local technique, plage et margelles."),
            ]),
            dict(h="Sur vos devis et factures", blocs=[
                ("p", "Depuis la loi Pinel de 2014, votre assurance décennale doit figurer sur vos devis et factures : nom et coordonnées de l'assureur, couverture géographique du contrat. Vos clients et les donneurs d'ordre vous demanderont aussi votre attestation."),
            ]),
            dict(h="Ce que nous faisons", blocs=[
                ("ul", [
                    "Lister avec vous vos activités réelles, pour que chacune soit bien couverte.",
                    "Présenter votre dossier aux assureurs avec lesquels nous travaillons, que votre entreprise soit nouvelle ou installée.",
                    "Vous accompagner pour les attestations, puis en cas de sinistre.",
                ]),
            ]),
        ],
        faq=[
            ("Quel contrat couvre un chantier ?", "C'est le contrat en vigueur à la date d'ouverture du chantier qui le couvre, pendant les dix ans de la garantie. Il faut donc être assuré avant de commencer les travaux."),
            ("La décennale suffit-elle ?", "Non. Elle ne joue qu'après la réception des travaux. La [responsabilité civile professionnelle](assurance-rc-pro.html) couvre les dommages causés pendant le chantier, à vos clients ou à des tiers."),
        ],
        liens=["assurance-rc-pro", "assurance-flotte-automobile", "pret-immobilier"],
    ),
    dict(
        slug="assurance-flotte-automobile", groupe="pro", court="Flotte automobile", icone=I["flotte"],
        proj="Flotte automobile", type="Courtage en assurance flotte automobile",
        titre="Assurance flotte automobile entreprise | Assurelo",
        desc="Assurance flotte automobile : un seul contrat pour les véhicules de votre entreprise, voitures et utilitaires. Étude de votre parc par un courtier à Mauguio.",
        h1="Flotte automobile : *un seul contrat* pour vos véhicules",
        intro="Voitures de service, utilitaires, véhicules de chantier : regroupez les véhicules de votre entreprise dans un contrat unique, plus simple à gérer.",
        carte="Un seul contrat pour les voitures et utilitaires de votre entreprise, plus simple à gérer.",
        sections=[
            dict(h="Le principe", blocs=[
                ("p", "Au lieu d'un contrat par véhicule, l'assurance flotte couvre l'ensemble du parc. Vous ajoutez ou retirez un véhicule sans signer un nouveau contrat, avec un seul interlocuteur et une seule échéance."),
                ("p", "Il n'y a pas de seuil légal : la plupart des assureurs proposent ce type de contrat à partir de 3 à 5 véhicules."),
            ]),
            dict(h="Comment la prime est-elle fixée ?", blocs=[
                ("p", "La tarification porte le plus souvent sur l'ensemble du parc : nombre et type de véhicules, usage, et surtout historique de sinistres de la flotte. Le bonus-malus individuel ne s'applique généralement pas. La prévention des accidents a donc un effet direct sur le prix."),
            ]),
            dict(h="Les garanties à choisir", blocs=[
                ("ul", [
                    "La responsabilité civile, obligatoire pour chaque véhicule.",
                    "Les dommages, le vol, l'incendie et le bris de glace, selon la valeur des véhicules.",
                    "La garantie du conducteur, l'assistance et le véhicule de remplacement.",
                    "Les marchandises et l'outillage transportés.",
                ]),
            ]),
        ],
        faq=[
            ("J'ai seulement deux véhicules : que faire ?", "En dessous du seuil des assureurs, nous comparons des contrats individuels, éventuellement regroupés chez le même assureur."),
            ("Peut-on y inclure des véhicules en location longue durée ?", "Oui, le contrat peut couvrir les véhicules que l'entreprise possède ou utilise, par exemple en location longue durée, en respectant les exigences du loueur."),
        ],
        liens=["assurance-rc-pro", "assurance-decennale", "assurance-auto"],
    ),
    # ------------------------------------------------ ASSURANCES PARTICULIERS
    dict(
        slug="assurance-habitation", groupe="part", court="Assurance habitation", icone=I["habitation"],
        proj="Assurance habitation", type="Courtage en assurance habitation",
        titre="Assurance habitation à Mauguio et Montpellier | Assurelo",
        desc="Assurance habitation pour locataires, propriétaires et copropriétaires : des garanties adaptées à votre logement. Courtier en assurance à Mauguio, près de Montpellier.",
        h1="Assurance habitation : *votre logement bien protégé*",
        intro="Dégât des eaux, incendie, vol, responsabilité civile : nous recherchons un contrat adapté à votre logement et à ce qu'il contient, que vous soyez locataire ou propriétaire.",
        carte="Locataire, propriétaire ou copropriétaire : des garanties adaptées à votre logement.",
        sections=[
            dict(h="Êtes-vous obligé de vous assurer ?", blocs=[
                ("ul", [
                    "Locataire : oui, au minimum pour les risques locatifs, et vous devez fournir l'attestation au propriétaire.",
                    "Copropriétaire, occupant ou bailleur : oui, au minimum en responsabilité civile.",
                    "Propriétaire d'une maison hors copropriété : ce n'est pas obligatoire, mais fortement conseillé.",
                    "Propriétaire bailleur : l'assurance propriétaire non occupant (PNO) protège votre bien entre deux locations et complète celle du locataire.",
                ]),
            ]),
            dict(h="Les garanties à regarder", blocs=[
                ("ul", [
                    "Les montants assurés pour vos biens et le mode d'indemnisation : valeur à neuf ou valeur d'usage.",
                    "Les franchises, notamment en cas de dégât des eaux ou de catastrophe naturelle.",
                    "Les dépendances, la piscine, les panneaux solaires, le garage.",
                    "Les options utiles : rééquipement à neuf, protection juridique, assistance.",
                ]),
            ]),
            dict(h="Changer d'assurance habitation", blocs=[
                ("p", "Après un an de contrat, vous pouvez résilier votre assurance habitation à tout moment, sans frais ni pénalités (loi Hamon). Nous comparons votre contrat actuel et, si vous changez, nous vous aidons dans les démarches."),
            ]),
        ],
        faq=[
            ("J'achète avec un prêt : faut-il une assurance habitation ?", "Pour un appartement en copropriété, au minimum la responsabilité civile est obligatoire. Pour une maison, ce n'est pas imposé par la loi, mais les banques la demandent souvent et elle protège votre bien dès la remise des clés."),
            ("Ma piscine est-elle couverte ?", "Déclarez-la à votre assureur : selon les contrats, elle est couverte d'office, avec une option, ou pas du tout. Nous vérifions ce point avec vous."),
        ],
        liens=["assurance-auto", "pret-immobilier", "assurance-emprunteur"],
    ),
    dict(
        slug="assurance-auto", groupe="part", court="Assurance auto", icone=I["auto"],
        proj="Assurance auto", type="Courtage en assurance automobile",
        titre="Assurance auto à Mauguio et Montpellier | Assurelo",
        desc="Assurance auto au tiers ou tous risques : nous comparons des contrats adaptés à votre véhicule et à votre profil, jeune conducteur compris. Courtier à Mauguio.",
        h1="Assurance auto : *la bonne formule* pour votre voiture",
        intro="Jeune conducteur, voiture neuve, deuxième véhicule ou malus : nous recherchons une assurance auto adaptée à votre situation et à votre budget.",
        carte="Au tiers ou tous risques, jeune conducteur ou malus : un contrat adapté à votre profil.",
        sections=[
            dict(h="Une assurance obligatoire", blocs=[
                ("p", "Tout véhicule terrestre à moteur doit être assuré au minimum en responsabilité civile, même s'il roule peu. Elle indemnise les dommages que vous causez aux autres. Vos propres dommages ne sont couverts que si vous choisissez des garanties en plus."),
            ]),
            dict(h="Trois grands niveaux de garanties", blocs=[
                ("ul", [
                    "Au tiers : la responsabilité civile, souvent avec la défense et le recours.",
                    "Intermédiaire : en plus, le vol, l'incendie, le bris de glace et les événements climatiques.",
                    "Tous risques : vos propres dommages, même si vous êtes responsable.",
                ]),
                ("p", "La garantie du conducteur, qui couvre vos blessures quand vous êtes responsable, est à regarder de près : elle n'est pas comprise dans la responsabilité civile."),
            ]),
            dict(h="Changer d'assurance auto", blocs=[
                ("p", "Après un an de contrat, vous pouvez changer d'assurance auto à tout moment, sans frais (loi Hamon) : c'est le nouvel assureur qui se charge de résilier l'ancien contrat. Pensez à demander votre relevé d'informations, qui retrace votre bonus-malus et vos sinistres."),
            ]),
        ],
        faq=[
            ("Jeune conducteur, comment payer moins cher ?", "La conduite accompagnée, un véhicule moins puissant et le choix des garanties comptent beaucoup. Nous comparons plusieurs offres pour votre profil."),
            ("Mon assureur a résilié mon contrat : que faire ?", "Nous recherchons un assureur qui accepte votre profil. En dernier recours, le Bureau central de tarification peut imposer à un assureur de vous couvrir en responsabilité civile."),
        ],
        liens=["assurance-moto", "assurance-habitation", "assurance-flotte-automobile"],
    ),
    dict(
        slug="assurance-moto", groupe="part", court="Assurance moto", icone=I["moto"],
        proj="Assurance moto", type="Courtage en assurance moto et scooter",
        titre="Assurance moto et scooter à Mauguio | Assurelo",
        desc="Assurance moto, scooter ou 125 : responsabilité civile, vol, équipement et garantie du pilote. Nous comparons des contrats adaptés à votre deux-roues. Courtier à Mauguio.",
        h1="Assurance moto : *roulez couvert*",
        intro="Moto, scooter ou 125 cm³, usage quotidien ou balades : nous recherchons une assurance adaptée à votre deux-roues, à votre expérience et à votre budget.",
        carte="Moto, scooter ou 125 : garantie du pilote, vol et équipement bien choisis.",
        sections=[
            dict(h="Ce qui est obligatoire", blocs=[
                ("p", "Comme une voiture, tout deux-roues à moteur doit être assuré au minimum en responsabilité civile. Elle couvre les dommages causés aux autres, pas vos propres blessures ni votre moto."),
            ]),
            dict(h="Les garanties qui comptent vraiment", blocs=[
                ("ul", [
                    "La garantie du pilote : en deux-roues, vos propres blessures sont le premier risque. Vérifiez le plafond d'indemnisation.",
                    "Le vol et l'incendie, souvent avec des conditions : antivol homologué, stationnement.",
                    "L'équipement du motard : casque, gants, blouson, airbag.",
                    "L'assistance, y compris en cas de panne près de chez vous.",
                ]),
            ]),
            dict(h="Changer d'assurance moto", blocs=[
                ("p", "Après un an de contrat, vous pouvez résilier à tout moment, sans frais (loi Hamon). Votre moto roule peu l'hiver ? Certains contrats proposent des formules adaptées : nous les comparons pour vous."),
            ]),
        ],
        faq=[
            ("Faut-il un antivol pour être couvert contre le vol ?", "Beaucoup de contrats l'exigent, avec un modèle homologué. Lisez bien les conditions : sans l'antivol prévu, le vol peut ne pas être indemnisé."),
            ("J'ai déjà une assurance auto : est-ce utile ?", "Certains assureurs tiennent compte de votre historique en voiture. Nous comparons les offres, chez votre assureur actuel comme ailleurs."),
        ],
        liens=["assurance-auto", "assurance-bateau", "assurance-habitation"],
    ),
    dict(
        slug="assurance-bateau", groupe="part", court="Assurance bateau", icone=I["bateau"],
        proj="Assurance bateau", type="Courtage en assurance bateau de plaisance",
        titre="Assurance bateau de plaisance à Mauguio | Assurelo",
        desc="Assurance bateau, voilier ou semi-rigide : responsabilité civile ou multirisque plaisance. Un courtier à Mauguio, près des ports de Carnon et de La Grande-Motte.",
        h1="Assurance bateau : *naviguez sereinement*",
        intro="Voilier, bateau à moteur ou semi-rigide, au port de Carnon, à La Grande-Motte ou ailleurs : nous recherchons une assurance plaisance adaptée à votre bateau et à votre navigation.",
        carte="Voilier, bateau à moteur ou semi-rigide : responsabilité civile ou multirisque plaisance.",
        sections=[
            dict(h="Est-ce obligatoire ?", blocs=[
                ("p", "En France, la loi n'impose pas d'assurer un bateau de plaisance, sauf pour les très grands navires (jauge brute de 300 ou plus). Mais les ports demandent le plus souvent une attestation de responsabilité civile pour attribuer une place, et un accident en mer peut coûter très cher."),
            ]),
            dict(h="Deux grandes formules", blocs=[
                ("ul", [
                    "Au tiers : la responsabilité civile, pour les dommages causés aux autres (bateaux, personnes, installations du port).",
                    "Multirisque : en plus, les dommages à votre bateau (avarie, échouement, incendie, vol), et souvent l'assistance.",
                ]),
                ("p", "Vérifiez aussi la zone de navigation couverte, la remorque si vous transportez le bateau par la route, et les frais de retirement de l'épave."),
            ]),
            dict(h="Ce que nous regardons avec vous", blocs=[
                ("ul", [
                    "La valeur à assurer et le mode d'indemnisation.",
                    "Votre programme de navigation : côtière, au large, à l'étranger.",
                    "Le matériel à bord et l'annexe.",
                ]),
            ]),
        ],
        faq=[
            ("Mon bateau reste à terre l'hiver : est-il couvert ?", "La plupart des contrats couvrent aussi le bateau à terre ou au port, mais vérifiez les conditions de stationnement et de gardiennage."),
            ("Quels documents l'assureur demande-t-il ?", "En général les papiers du bateau et votre permis plaisance, quand il est exigé pour ce bateau."),
        ],
        liens=["assurance-moto", "assurance-auto", "assurance-habitation"],
    ),
]

"""Contenu des pages « Qui suis-je », simulateurs et guides du site Assurelo,
et réglages des services extérieurs (formulaire, WhatsApp, statistiques).

Mêmes conventions que contenu.py. Dans les guides, {{nom}} est remplacé par un
chiffre calculé à partir de taux.json (voir valeurs_guides() dans gabarits_plus.py).
Après une modification, lancer « python3 -B maj_page.py » à la racine du dépôt.
"""
from contenu import I

# ---------------------------------------------------------------- RÉGLAGES
# Laisser vide ("") tant que le service n'est pas créé : rien ne s'affiche.
REGLAGES = dict(
    # Clé d'accès Web3Forms (reçue par e-mail sur web3forms.com) : le formulaire
    # de rappel arrive alors directement dans la boîte mail. Sans clé, le
    # formulaire prépare un e-mail dans la messagerie du visiteur.
    web3forms="941c625a-d592-4ca0-bb63-cbc542d03e5c",
    # Page « Envoyer vos documents » (service FormSubmit) : adresse qui reçoit les
    # fichiers, ou le code aléatoire que FormSubmit fournit après activation.
    documents="Laurent@assurelo.fr",
    # Numéro WhatsApp au format international, sans + ni espaces (ex. 33647171642)
    whatsapp="33647171642",
    # Code GoatCounter (ex. « assurelo » pour https://assurelo.goatcounter.com)
    stats="",
)

# Révision du contenu de ces pages (sitemap, JSON-LD)
MAJ_PLUS = "2026-12-21"

I2 = {
    "calc": "M6 3h12v18H6zM9 7h6M9 11h0M12 11h0M15 11h0M9 14.5h0M12 14.5h0M15 14.5h0M9 18h0M12 18h0M15 18h0",
    "courbe": "M4 4v16h16M8 15l3-4 3 2 5-6",
    "livre": "M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11M9 8h6",
    "euro": "M17 6.5a7 7 0 1 0 0 11M4 10h9M4 14h9",
    "cle": "M14.5 9.5a4 4 0 1 0-.01 0M11.7 12.3 4 20M7 17l2 2M5 19l2 2",
    "personne": "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-4 3.6-7 8-7s8 3 8 7",
}

# ------------------------------------------------------------- SIMULATEURS
SIMULATEURS = [
    dict(
        slug="simulateur-capacite-emprunt", mode="cap", court="Capacité d'emprunt", icone=I2["calc"],
        carte="Combien pouvez-vous emprunter avec vos revenus, assurance comprise ?",
        titre="Simulateur de capacité d'emprunt immobilier | Assurelo",
        desc="Combien pouvez-vous emprunter ? Calculez votre capacité d'emprunt avec les taux immobiliers du mois, assurance comprise, selon la règle des 35 % d'endettement.",
        h1="Simulateur de capacité d'emprunt : *combien pouvez-vous emprunter ?*",
        intro="Indiquez vos revenus et vos crédits en cours : le simulateur calcule le montant que vous pouvez emprunter avec les taux moyens du mois, assurance comprise, dans la limite de 35 % d'endettement.",
        sections=[
            dict(h="Comment le calcul est fait", blocs=[
                ("p", "Une règle du Haut Conseil de stabilité financière (HCSF) s'impose aux banques : vos remboursements de crédits, assurance emprunteur comprise, ne doivent pas dépasser 35 % de vos revenus nets avant impôt, et la durée du prêt est en principe limitée à 25 ans."),
                ("p", "Le simulateur part de ce plafond, retire vos crédits en cours, puis calcule le capital que la mensualité restante permet de rembourser, au taux et sur la durée choisis."),
                ("box", "Les banques peuvent déroger à ces règles pour une petite partie de leurs dossiers, en priorité pour l'achat de la résidence principale. Un dossier bien présenté fait la différence."),
            ]),
            dict(h="Ce que la banque regarde aussi", blocs=[
                ("ul", ["Le reste à vivre : ce qui vous reste chaque mois une fois le crédit payé, selon la taille du foyer.",
                        "La stabilité des revenus : CDI hors période d'essai, fonctionnaire, ou bilans pour les indépendants.",
                        "La tenue des comptes : pas de découvert répété dans les mois qui précèdent la demande.",
                        "L'apport personnel : il couvre en général au moins les frais de notaire et de garantie."]),
            ]),
            dict(h="Du montant empruntable au prix du bien", blocs=[
                ("p", "Votre budget d'achat additionne le montant emprunté et votre apport. Retirez-en ensuite les frais de notaire (environ 7 à 8 % du prix dans l'ancien, 2 à 3 % dans le neuf) et les frais de garantie du prêt. Le guide [Combien emprunter avec 3 000 € de revenus](guide-combien-emprunter-3000-euros.html) détaille un exemple complet."),
            ]),
        ],
        faq=[
            ("Quels revenus sont pris en compte ?", "Les revenus nets avant impôt du foyer : salaires, primes régulières, revenus d'indépendant (moyenne des dernières années), pensions. Les revenus locatifs sont en général retenus à hauteur de 70 %."),
            ("Le résultat est-il garanti ?", "Non. C'est une estimation à partir des taux moyens du marché. Votre capacité réelle dépend du taux négocié, de l'assurance, de votre profil et de la politique de chaque banque. Nous la calculons précisément lors de l'étude de votre dossier."),
            ("Comment augmenter sa capacité d'emprunt ?", "En allongeant la durée (dans la limite de 25 ans), en soldant un petit crédit en cours avant la demande, en choisissant une assurance emprunteur moins chère ou en obtenant un meilleur taux. Chaque piste a un coût : nous les chiffrons avec vous."),
        ],
        liens=["guide-combien-emprunter-3000-euros", "simulateur-mensualite-credit-immobilier", "pret-immobilier"],
    ),
    dict(
        slug="simulateur-mensualite-credit-immobilier", mode="men", court="Mensualité et coût du crédit", icone=I2["courbe"],
        carte="Votre mensualité, assurance comprise, et le coût total selon la durée.",
        titre="Simulateur de mensualité et de coût d'un crédit immobilier | Assurelo",
        desc="Calculez la mensualité de votre prêt immobilier, assurance comprise, et le coût total du crédit (intérêts et assurance) avec les taux moyens du mois, sur 15, 20 ou 25 ans.",
        h1="Simulateur de mensualité : *le vrai coût de votre crédit*",
        intro="Indiquez le montant à emprunter : le simulateur donne votre mensualité, assurance comprise, et ce que le crédit vous coûte au total. Le tableau compare les durées.",
        sections=[
            dict(h="Mensualité et coût total", blocs=[
                ("p", "La mensualité dépend du montant emprunté, de la durée et du taux. L'assurance emprunteur s'y ajoute chaque mois. Le coût du crédit additionne tous les intérêts payés sur la durée du prêt et le coût de l'assurance."),
                ("p", "Une durée plus longue réduit la mensualité mais augmente nettement le coût total : le tableau du simulateur le montre pour votre montant."),
            ]),
            dict(h="Le TAEG et le taux d'usure", blocs=[
                ("p", "Le taux annuel effectif global (TAEG) ajoute au taux du prêt l'assurance exigée, les frais de dossier et les frais de garantie. Il ne peut pas dépasser le taux d'usure, fixé chaque trimestre par la Banque de France. Le simulateur vous alerte si vos taux s'en approchent."),
                ("box", "Le taux prérempli est un taux moyen du marché. Avec un bon dossier, les banques accordent souvent mieux : c'est tout l'objet de la négociation."),
            ]),
        ],
        faq=[
            ("Le simulateur tient-il compte des frais ?", "Il compte les intérêts et l'assurance, calculée sur le capital emprunté. Les frais de dossier, de garantie (caution ou hypothèque) et de notaire ne sont pas inclus."),
            ("Quelle durée choisir ?", "La plus courte compatible avec votre budget : elle coûte moins cher. Une durée plus longue peut servir à garder une mensualité confortable ou à respecter la règle des 35 % d'endettement."),
            ("Assurance sur le capital initial ou sur le capital restant dû ?", "Le simulateur calcule l'assurance sur le capital initial, la formule la plus courante dans les contrats des banques. Un contrat calculé sur le capital restant dû coûte moins cher au fil du prêt."),
        ],
        liens=["simulateur-capacite-emprunt", "simulateur-assurance-emprunteur", "renegociation-pret-immobilier"],
    ),
    dict(
        slug="simulateur-assurance-emprunteur", mode="ass", court="Économie sur l'assurance de prêt", icone=I["bouclier"],
        carte="Comparez l'assurance de la banque et une assurance déléguée.",
        titre="Simulateur d'économie sur l'assurance emprunteur | Assurelo",
        desc="Comparez le coût de l'assurance de votre banque et celui d'une assurance déléguée : estimez l'économie sur la durée de votre prêt immobilier. Changement possible à tout moment.",
        h1="Assurance emprunteur : *calculez votre économie*",
        intro="Comparez le taux de l'assurance de votre banque avec celui d'une assurance déléguée et voyez ce que vous pouvez économiser sur la durée du prêt. Depuis la loi Lemoine, vous pouvez changer d'assurance à tout moment.",
        sections=[
            dict(h="Où trouver vos taux", blocs=[
                ("p", "Le taux de l'assurance de la banque figure dans votre offre de prêt ou dans la fiche standardisée d'information (FSI). S'il n'y apparaît pas, divisez la cotisation annuelle par le capital emprunté. Les taux préremplis sont des exemples à remplacer par les vôtres."),
            ]),
            dict(h="Changer d'assurance de prêt", blocs=[
                ("ul", ["Vous pouvez changer à tout moment, sans frais, depuis la loi Lemoine de 2022.",
                        "Le nouveau contrat doit offrir des garanties au moins équivalentes à celles exigées par la banque.",
                        "La banque a 10 jours ouvrés pour répondre et ne peut pas modifier le taux de votre prêt.",
                        "Pour un prêt de moins de 200 000 € par personne, remboursé avant vos 60 ans, il n'y a plus de questionnaire de santé."]),
                ("p", "Nous comparons les contrats et nous nous chargeons des démarches : voir la page [Assurance emprunteur](assurance-emprunteur.html)."),
            ]),
        ],
        faq=[
            ("Combien peut-on économiser ?", "Cela dépend de votre âge, de votre santé, de votre profession et du capital. Pour un emprunteur jeune et non fumeur, l'écart avec le contrat de la banque se chiffre souvent en milliers d'euros sur la durée du prêt."),
            ("Faut-il prévenir la banque ?", "Oui : la demande de changement lui est envoyée avec le nouveau contrat. Si les garanties sont équivalentes, elle doit l'accepter et vous adresse un avenant à l'offre de prêt, sans frais."),
            ("Le simulateur est-il précis ?", "Il donne un ordre de grandeur : calcul sur le capital initial, à taux constant. Un devis personnalisé tient compte de votre profil et du mode de calcul de chaque contrat."),
        ],
        liens=["assurance-emprunteur", "simulateur-mensualite-credit-immobilier", "simulateur-capacite-emprunt"],
    ),
]

# ------------------------------------------------------------------ GUIDES
GUIDES = [
    dict(
        slug="guide-premier-achat-immobilier", court="Premier achat immobilier : les étapes", icone=I2["cle"],
        carte="Du budget à la remise des clés, les sept étapes d'un premier achat.",
        titre="Premier achat immobilier : les 7 étapes, du budget aux clés | Assurelo",
        desc="Premier achat immobilier : budget, aides comme le PTZ, dossier de prêt, compromis, offre de prêt, assurance emprunteur et signature chez le notaire. Les étapes et les délais.",
        h1="Premier achat immobilier : *les étapes, du budget aux clés*",
        intro="Un premier achat se prépare en sept étapes. Voici l'ordre, les délais légaux et les pièges à éviter, de la première simulation à la signature chez le notaire.",
        dynamique=False,
        sections=[
            dict(h="1. Fixer votre budget", blocs=[
                ("p", "Tout part de votre capacité d'emprunt : vos remboursements, assurance comprise, ne doivent pas dépasser 35 % de vos revenus nets avant impôt. Ajoutez votre apport, puis retirez les frais de notaire (environ 7 à 8 % du prix dans l'ancien, 2 à 3 % dans le neuf) et les frais de garantie."),
                ("p", "Faites le calcul avec notre [simulateur de capacité d'emprunt](simulateur-capacite-emprunt.html) avant de visiter : vous saurez quels biens regarder."),
            ]),
            dict(h="2. Vérifier les aides", blocs=[
                ("ul", ["Le prêt à taux zéro (PTZ) finance une partie de l'achat d'une première résidence principale, sous conditions de ressources : logement neuf, ou ancien avec travaux dans certaines communes.",
                        "Le prêt Action Logement peut compléter le financement si votre employeur y cotise.",
                        "Certaines collectivités proposent aussi leurs propres aides à l'accession."]),
                ("box", "Les règles du PTZ évoluent avec les lois de finances. Nous vérifions votre éligibilité au moment du projet."),
            ]),
            dict(h="3. Préparer votre dossier de prêt", blocs=[
                ("p", "Les banques demandent en général : pièce d'identité, trois derniers bulletins de salaire, deux derniers avis d'imposition, trois derniers relevés de compte et justificatif d'apport. Pour un indépendant, ajoutez les deux ou trois derniers bilans."),
                ("p", "Des comptes bien tenus pendant les mois qui précèdent la demande, sans découvert, rassurent la banque. Vous pouvez me transmettre vos pièces depuis le formulaire [Envoyer des documents](./?form=documents#contact) de la page d'accueil."),
            ]),
            dict(h="4. Signer le compromis de vente", blocs=[
                ("ul", ["Faites inscrire une condition suspensive d'obtention de prêt, avec le montant, la durée et le taux maximal. Sa durée est d'au moins un mois.",
                        "Vous disposez ensuite de 10 jours pour vous rétracter, sans motif ni frais.",
                        "Un dépôt de garantie est souvent demandé, jusqu'à 10 % du prix. Il vous est rendu si le prêt est refusé."]),
            ]),
            dict(h="5. Comparer les offres et l'assurance", blocs=[
                ("p", "Le dossier est présenté à plusieurs banques. On compare le taux, mais aussi l'assurance emprunteur, les frais de dossier, la garantie et les conditions de remboursement anticipé. Vous pouvez choisir une assurance emprunteur autre que celle de la banque, à garanties équivalentes : voir notre [simulateur d'assurance emprunteur](simulateur-assurance-emprunteur.html)."),
            ]),
            dict(h="6. Recevoir et accepter l'offre de prêt", blocs=[
                ("p", "La banque doit maintenir son offre au moins 30 jours. Vous ne pouvez l'accepter qu'après un délai de réflexion de 10 jours : on renvoie l'offre signée au plus tôt le 11e jour."),
            ]),
            dict(h="7. Signer chez le notaire", blocs=[
                ("p", "Le notaire reçoit les fonds de la banque et votre apport, puis vous signez l'acte de vente et récupérez les clés. Entre le compromis et l'acte, comptez en général environ trois mois."),
            ]),
        ],
        faq=[
            ("Faut-il un apport pour un premier achat ?", "Ce n'est pas obligatoire, mais les banques demandent le plus souvent que l'apport couvre au moins les frais de notaire et de garantie, soit environ 10 % du prix. Sans apport, le dossier doit être solide par ailleurs."),
            ("Combien de temps dure un achat ?", "Comptez en général environ trois mois entre la signature du compromis et celle de l'acte de vente, le temps d'obtenir le prêt et de respecter les délais légaux."),
            ("Combien coûte un courtier ?", "Nos honoraires vous sont présentés par écrit dès le départ, dans une convention. Aucune somme ne peut vous être demandée avant l'obtention du prêt."),
        ],
        liens=["simulateur-capacite-emprunt", "guide-combien-emprunter-3000-euros", "pret-immobilier"],
    ),
    dict(
        slug="guide-combien-emprunter-3000-euros", court="Combien emprunter avec 3 000 € de revenus ?", icone=I2["euro"],
        carte="Le calcul pas à pas, avec les taux du mois mis à jour chaque semaine.",
        titre="Combien emprunter avec 3 000 € de revenus par mois ? | Assurelo",
        desc="Avec 3 000 € de revenus nets par mois, combien pouvez-vous emprunter pour un achat immobilier ? Le calcul pas à pas sur 15, 20 et 25 ans, avec les taux du mois.",
        h1="Combien emprunter avec *3 000 € de revenus* ?",
        intro="Avec 3 000 € de revenus nets par mois, vous pouvez rembourser jusqu'à 1 050 € par mois, assurance comprise. Avec les taux moyens de {{mois}}, cela représente environ {{cap20r}} sur 20 ans et {{cap25r}} sur 25 ans.",
        dynamique=True,
        sections=[
            dict(h="Le calcul en deux étapes", blocs=[
                ("p", "Première étape, la règle des 35 % : les banques limitent vos remboursements de crédits, assurance comprise, à 35 % de vos revenus nets avant impôt. 3 000 € × 35 % = 1 050 € par mois."),
                ("p", "Deuxième étape, le capital correspondant : au taux moyen du marché et avec une assurance de 0,30 % par an, cette mensualité permet d'emprunter :"),
                ("tab", ["Durée", "Taux moyen", "Montant empruntable", "Coût du crédit"], [
                    ["15 ans", "{{tx15}}", "{{cap15}}", "{{cout15}}"],
                    ["20 ans", "{{tx20}}", "{{cap20}}", "{{cout20}}"],
                    ["25 ans", "{{tx25}}", "{{cap25}}", "{{cout25}}"]]),
                ("p", "Taux moyens du marché en {{mois}}, hors assurance ({{source}}), mis à jour chaque semaine. Coût du crédit : intérêts et assurance. Simulation indicative, sans valeur d'offre de prêt."),
            ]),
            dict(h="Si vous remboursez déjà un crédit", blocs=[
                ("p", "Les crédits en cours comptent dans les 35 %. Avec un crédit auto de 200 € par mois, il ne reste que 850 € pour le prêt immobilier : environ {{cap20br}} sur 20 ans au lieu de {{cap20r}}."),
            ]),
            dict(h="De la somme empruntée au prix du bien", blocs=[
                ("p", "Ajoutez votre apport au montant emprunté, puis retirez les frais de notaire. Exemple sur 20 ans avec 20 000 € d'apport : budget total d'environ {{budget20r}}, soit un bien ancien d'environ {{prix20r}} une fois payés les frais de notaire (environ 7,5 %), hors frais de garantie."),
            ]),
            dict(h="Ce qui peut faire varier ce montant", blocs=[
                ("ul", ["Votre taux réel : avec un bon dossier, il peut être plus bas que la moyenne.",
                        "La durée : 25 ans au plus en principe, jusqu'à 27 ans pour un achat dans le neuf ou avec de gros travaux.",
                        "Le reste à vivre : avec 3 000 € par mois, une famille nombreuse peut se voir proposer moins.",
                        "Votre assurance emprunteur : un contrat moins cher libère de la capacité d'emprunt."]),
                ("p", "Refaites le calcul avec vos chiffres dans le [simulateur de capacité d'emprunt](simulateur-capacite-emprunt.html)."),
            ]),
        ],
        faq=[
            ("3 000 € de revenus à deux, est-ce pareil ?", "Oui pour la règle des 35 % : ce sont les revenus du foyer qui comptent. La banque regarde ensuite le reste à vivre, qui dépend du nombre de personnes."),
            ("Peut-on dépasser 35 % d'endettement ?", "Les banques peuvent déroger pour une petite part de leurs dossiers, 20 % au plus, en priorité pour la résidence principale et les primo-accédants. Ce n'est jamais un droit."),
            ("Faut-il un apport ?", "Ce n'est pas obligatoire, mais les banques demandent le plus souvent que l'apport couvre au moins les frais de notaire et de garantie, soit environ 10 % du prix."),
        ],
        liens=["simulateur-capacite-emprunt", "guide-premier-achat-immobilier", "pret-immobilier"],
    ),
    dict(
        slug="guide-changer-assurance-auto", court="Changer d'assurance auto : mode d'emploi", icone=I["auto"],
        carte="Quand et comment changer d'assureur, sans rester un jour sans assurance.",
        titre="Changer d'assurance auto : quand et comment faire | Assurelo",
        desc="Changer d'assurance auto : après un an de contrat (loi Hamon), à l'échéance ou lors d'un changement de situation. Les étapes, le bonus-malus et les points à vérifier.",
        h1="Changer d'assurance auto : *mode d'emploi*",
        intro="Votre assurance auto est trop chère ou mal adaptée ? Après un an de contrat, vous pouvez en changer quand vous voulez, sans frais, et c'est le nouvel assureur qui résilie l'ancien contrat pour vous.",
        dynamique=False,
        sections=[
            dict(h="Quand pouvez-vous changer ?", blocs=[
                ("ul", ["Après un an de contrat, à tout moment, sans frais ni justificatif (loi Hamon) : la résiliation prend effet un mois après réception par l'ancien assureur.",
                        "À l'échéance annuelle, en respectant le préavis prévu au contrat, en général deux mois. L'avis d'échéance doit vous rappeler cette date (loi Chatel).",
                        "Lors d'un changement de situation qui modifie le risque assuré : déménagement, changement de profession, mariage ou divorce.",
                        "Quand vous vendez ou donnez votre véhicule : le contrat est suspendu dès le lendemain et peut être résilié."]),
            ]),
            dict(h="Les étapes après un an de contrat", blocs=[
                ("ul", ["Demandez votre relevé d'information à votre assureur actuel. Il indique votre bonus-malus et vos sinistres, et doit vous être remis sous 15 jours.",
                        "Comparez à garanties égales : formule (tiers, tiers étendu, tous risques), franchises, assistance, bris de glace, garantie du conducteur, valeur à neuf.",
                        "Souscrivez le nouveau contrat et donnez au nouvel assureur les références de l'ancien.",
                        "Le nouvel assureur envoie la résiliation : vous restez assuré sans interruption, l'ancien contrat s'arrête un mois après réception.",
                        "L'ancien assureur vous rembourse sous 30 jours la part de cotisation correspondant à la période non couverte."]),
                ("box", "Depuis le 1er juin 2023, un assureur qui permet de souscrire par Internet doit aussi permettre de résilier en ligne, en quelques clics."),
            ]),
            dict(h="Les points à vérifier", blocs=[
                ("ul", ["Votre bonus-malus vous suit : le nouvel assureur le reprend grâce au relevé d'information.",
                        "Si la voiture est en location (LOA ou LLD) ou financée à crédit, vérifiez les garanties exigées par le contrat de financement.",
                        "Pour une voiture électrique, regardez la couverture de la batterie et du câble de recharge, et l'assistance en cas de panne de batterie.",
                        "Déclarez exactement le conducteur principal, l'usage du véhicule et son lieu de stationnement : une fausse déclaration peut réduire l'indemnisation."]),
            ]),
            dict(h="Ce que nous faisons pour vous", blocs=[
                ("p", "En tant que courtier, nous comparons plusieurs assureurs à garanties équivalentes, nous vous expliquons les différences et nous nous occupons du changement. Voir nos pages [assurance auto](assurance-auto.html) et [assurance moto](assurance-moto.html)."),
            ]),
        ],
        faq=[
            ("Puis-je changer d'assurance avant un an de contrat ?", "Seulement à l'échéance, lors d'un changement de situation qui modifie le risque, ou si vous vendez le véhicule. Sinon, il faut attendre la première date anniversaire."),
            ("Vais-je rester assuré pendant le changement ?", "Oui : c'est le nouvel assureur qui résilie l'ancien contrat, et le nouveau démarre quand l'ancien s'arrête. Ne résiliez pas vous-même avant d'avoir signé le nouveau contrat."),
            ("Les règles sont-elles les mêmes pour l'assurance habitation ?", "Oui : après un an, vous pouvez changer à tout moment. Pour un logement loué, c'est aussi le nouvel assureur qui résilie l'ancien contrat."),
        ],
        liens=["assurance-auto", "assurance-moto", "assurance-habitation"],
    ),
]

# ----------------------------------------------------------- QUI SUIS-JE
APROPOS = dict(
    slug="qui-suis-je",
    titre="Laurent Boyajean, courtier en crédit et en assurance à Mauguio | Assurelo",
    desc="Laurent Boyajean finance entreprises et particuliers depuis 2003 et est courtier indépendant en crédit et en assurance depuis 2016 à Mauguio, près de Montpellier.",
    h1="Laurent Boyajean, *votre courtier à Mauguio*",
    intro="Plus de 20 ans de financement, un seul objectif : que votre projet aboutisse dans les meilleures conditions. Depuis mon diplôme de Sup de Co Montpellier en 2003, je finance les projets des particuliers et des entreprises. En décembre 2016, je suis devenu courtier indépendant : je ne dépends d'aucune banque, je travaille pour vous. Du premier échange à la signature, vous avez un seul interlocuteur, au cabinet de Mauguio, par téléphone ou en visio.",
    # Paragraphes facultatifs d'une section « Mon parcours » (vide : la section n'apparaît pas).
    parcours=[],
    sections=[
        dict(h="Mon métier", blocs=[
            ("p", "Concrètement, je présente votre dossier à plusieurs établissements, je négocie le taux, l'assurance et les frais, puis je vous explique chaque proposition. C'est vous qui décidez."),
            ("p", "Pour les assurances, je compare les contrats de plusieurs assureurs à garanties équivalentes, pour les particuliers comme pour les professionnels."),
        ]),
        dict(h="Mes engagements", blocs=[
            ("ul", ["Un seul interlocuteur, du premier appel à la signature chez le notaire ou à la mise en place du contrat.",
                    "Des honoraires présentés par écrit dès le départ, dans une convention. Aucune somme n'est demandée avant l'obtention du prêt.",
                    "Des propositions adaptées à votre situation, expliquées simplement, avec leurs avantages et leurs limites.",
                    "La confidentialité de vos documents et de vos informations."]),
        ]),
        dict(h="Mes agréments", blocs=[
            ("ul", ["Courtier en opérations de banque et en services de paiement (COBSP) et courtier en assurance (COA), immatriculé à l'ORIAS sous le n° 17 000 527, vérifiable sur [orias.fr](https://www.orias.fr).",
                    "Mandataire (MIOBSP) pour le regroupement de crédits.",
                    "Adhérent d'ENDYA, association professionnelle agréée par l'ACPR, qui désigne les médiateurs en cas de litige.",
                    "Responsabilité civile professionnelle et garantie financière conformes au Code des assurances.",
                    "Diplômé de l'École supérieure de commerce Sup de Co Montpellier.",
                    "Formation continue chaque année en crédit immobilier et en distribution d'assurance, comme la loi l'impose."]),
        ]),
    ],
)

# ------------------------------------------------------ ENVOI DE DOCUMENTS
DOCUMENTS = dict(
    slug="envoyer-documents",
    titre="Envoyer vos documents à votre courtier | Assurelo",
    desc="Transmettez les pièces de votre dossier de crédit ou d'assurance à Assurelo, courtier à Mauguio : elles arrivent directement au cabinet. Liste des documents utiles.",
    h1="Envoyez vos documents *en quelques clics*",
    intro="Déposez ici les pièces de votre dossier : elles arrivent directement dans ma boîte e-mail. Jusqu'à 10 Mo au total par envoi ; si vos fichiers sont plus lourds, faites plusieurs envois.",
    sections=[
        dict(h="Les pièces les plus demandées", blocs=[
            ("p", "Pour un crédit immobilier ou un rachat de prêt :"),
            ("ul", ["Pièce d'identité en cours de validité et justificatif de domicile.",
                    "Trois derniers bulletins de salaire et deux derniers avis d'imposition.",
                    "Trois derniers relevés de tous vos comptes bancaires.",
                    "Justificatif de l'apport (relevé d'épargne) et, s'il est signé, le compromis de vente.",
                    "Pour un indépendant : les deux ou trois derniers bilans."]),
            ("p", "Pour une assurance : votre contrat actuel ou ses conditions particulières, et selon le cas la carte grise et le relevé d'information (auto, moto), ou l'extrait Kbis et le relevé de sinistres (professionnels)."),
        ]),
        dict(h="Quelques conseils", blocs=[
            ("ul", ["Préférez le PDF ; à défaut, photographiez chaque page à plat, en pleine lumière, sans couper les bords.",
                    "Un fichier par document, nommé simplement (par exemple « bulletin-octobre.pdf »).",
                    "Au-delà de 10 Mo, faites plusieurs envois : chacun arrive séparément."]),
            ("box", "Vos documents servent uniquement à l'étude de votre dossier. Je ne vous demanderai jamais vos codes d'accès bancaires ni vos mots de passe."),
        ]),
    ],
)

# ------------------------------------------------- PAGE « COURTIER À MAUGUIO »
COMMUNES = ["Montpellier", "Lattes", "Pérols", "Palavas-les-Flots", "La Grande-Motte", "Saint-Aunès", "Baillargues",
            "Vendargues", "Le Crès", "Castelnau-le-Lez", "Jacou", "Teyran", "Mudaison", "Candillargues", "Lansargues",
            "Valergues", "Saint-Brès", "Lunel", "Lunel-Viel", "Saint-Jean-de-Védas"]
LOCAL = dict(
    slug="courtier-mauguio",
    titre="Courtier à Mauguio : crédit immobilier et assurances | Assurelo",
    desc="Assurelo, courtier indépendant à Mauguio depuis 2016 : prêt immobilier, rachat et regroupement de crédits, assurance emprunteur, assurances pros et particuliers. Mauguio, Carnon, Montpellier.",
    h1="Votre courtier à Mauguio, *en crédit et en assurance*",
    intro="Courtier indépendant installé à Mauguio depuis décembre 2016, je défends vos projets auprès des banques et des assureurs : crédit immobilier, rachat de prêt, regroupement de crédits, assurance emprunteur et assurances du quotidien.",
    sections=[
        dict(h="Un courtier indépendant, près de chez vous", blocs=[
            ("p", "Assurelo est le cabinet de Laurent Boyajean, au {{adresse}}. Je finance des particuliers et des entreprises depuis 2003, et je suis courtier indépendant depuis décembre 2016 : je ne dépends d'aucune banque ni d'aucun assureur."),
            ("p", "Un courtier à côté de chez vous, c'est un seul interlocuteur du premier échange à la signature, que vous pouvez rencontrer au cabinet pour poser vos questions de vive voix. Je peux aussi suivre votre dossier par téléphone, par e-mail ou en visio."),
        ]),
        dict(h="Ce que je fais pour vous", blocs=[
            ("ul", ["[Prêt immobilier](pret-immobilier.html) : résidence principale, investissement locatif, prêts aidés.",
                    "[Renégociation et rachat de prêt](renegociation-pret-immobilier.html) : le gain réel chiffré, frais compris.",
                    "[Regroupement de crédits](regroupement-de-credits.html) : plusieurs crédits réunis en un seul.",
                    "[Assurance emprunteur](assurance-emprunteur.html) : changer de contrat pour payer moins cher.",
                    "Assurances des professionnels : [responsabilité civile professionnelle](assurance-rc-pro.html), [décennale du bâtiment](assurance-decennale.html), [flotte automobile](assurance-flotte-automobile.html).",
                    "Assurances des particuliers : [habitation](assurance-habitation.html), [auto](assurance-auto.html), [moto](assurance-moto.html), [bateau](assurance-bateau.html)."]),
        ]),
        dict(h="Mauguio, Carnon et les communes voisines", blocs=[
            ("p", "J'accompagne les habitants et les entreprises de Mauguio et de Carnon, et j'interviens aussi dans les communes voisines : {{communes}}."),
            ("p", "Au-delà, dans tout l'Hérault et partout en France, la plupart des démarches se font à distance, de la simulation à l'offre de prêt."),
        ]),
        dict(h="Pourquoi passer par un courtier ?", blocs=[
            ("ul", ["Votre dossier est présenté à plusieurs banques ou assureurs : vous comparez de vraies offres.",
                    "Le taux, l'assurance et les frais sont négociés pour vous.",
                    "Vous gagnez du temps : un seul rendez-vous au lieu d'un par banque.",
                    "Chaque proposition vous est expliquée simplement, et c'est vous qui décidez."]),
        ]),
    ],
    faq=[
        ("Combien coûte un courtier en crédit à Mauguio ?", "Mes honoraires vous sont présentés par écrit dès le départ, dans une convention. Aucune somme ne peut vous être demandée avant l'obtention de votre prêt."),
        ("Faut-il habiter Mauguio pour faire appel à vous ?", "Non. Le cabinet est à Mauguio, mais je suis des dossiers à Montpellier, dans tout l'Hérault et au-delà, par téléphone, par e-mail ou en visio."),
        ("Où se trouve le cabinet ?", "Au {{adresse}}. Je vous reçois sur rendez-vous : {{horaires}}."),
        ("Êtes-vous un courtier agréé ?", "Oui. Assurelo est immatriculé à l'ORIAS sous le n° 17 000 527 comme courtier en opérations de banque et en services de paiement (COBSP) et courtier en assurance (COA), vérifiable sur orias.fr."),
    ],
)

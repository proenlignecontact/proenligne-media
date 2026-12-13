# Générateur du plan de la semaine du 2026-12-14 (écrit par la tâche hebdomadaire ; source des textes)
import json, subprocess, os
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
LUNDI = '2026-12-14'
p_grille = os.path.join(ICI, f'_grille_{LUNDI}.json')
if os.path.exists(p_grille):          # heures réelles tirées une seule fois (reprise sans nouveau tirage)
    grille = json.load(open(p_grille, encoding='utf-8'))
else:
    grille = json.loads(subprocess.check_output(['python3', os.path.join(RACINE, 'outils/heure_utc.py'), LUNDI, '--varier']))
    json.dump(grille, open(p_grille, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
H = {(g['date'], g['creneau_nominal']): g for g in grille}
TYPE = {'13:00': 'visuel', '19:00': 'video'}
C = []


def add(date, nominal, **kw):
    if nominal == '12:30':
        g = {'heure': '12:30', 'utc': subprocess.check_output(['python3', os.path.join(RACINE, 'outils/heure_utc.py'), date, '12:30']).decode().strip()}
        typ = 'video'
    else:
        g = H[(date, nominal)]; typ = TYPE[nominal]
    c = {'date': date, 'creneau_nominal': nominal, 'heure': g['heure'], 'utc': g['utc'], 'creneau': typ, 'offre': 'essai'}
    c.update(kw)
    c.setdefault('media', {})
    C.append(c)


L, M, ME, J, V, S, D = '2026-12-14', '2026-12-15', '2026-12-16', '2026-12-17', '2026-12-18', '2026-12-19', '2026-12-20'
ABO = "Abonnez-vous pour d'autres astuces sur votre fiche Google. 30 jours offerts, lien en bio."
ABO2 = "Abonnez-vous pour voir les autres métiers et leur fiche Google. 30 jours offerts, lien en bio."

# ───────────────────────── LUNDI 14 ─────────────────────────
add(L, '13:00', intention='utile', metier='macon', angle='peur-de-perdre', format='conseil', ton='constat', symptome='photos-anciennes',
    slug='macon-photos-chantier-hiver',
    accroche="En hiver, les chantiers de maçonnerie ralentissent. C'est le bon moment pour remettre des photos récentes sur votre fiche Google.",
    premier_commentaire="Une astuce simple. Prenez la même photo avant et après le chantier, du même endroit, et publiez les deux ensemble sur votre fiche Google.",
    visuel={'gabarit': 'conseil', 'surtitre': "Maçons, un conseil d'hiver pour votre fiche Google", 'titre': "Trois photos à ajouter sur votre fiche Google cet hiver",
            'mot': 'cet hiver',
            'points': ["Photographiez un mur terminé, en pleine lumière",
                       "Montrez un chantier en cours, bâché et rangé",
                       "Ajoutez une photo de vous sur le chantier"],
            'cta': 'question', 'question': 'Quelle photo manque sur votre fiche Google ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Un mur terminé', 'texte': "Un mur fini, pris de face en milieu de journée, montre la qualité de votre travail."},
                {'type': 'point', 'numero': '2', 'titre': 'Un chantier bien tenu', 'texte': "Un chantier bâché et rangé rassure le client qui va vous confier sa maison."},
                {'type': 'point', 'numero': '3', 'titre': 'Vous, au travail', 'texte': "Une photo de vous sur le chantier met un visage sur le nom de l'entreprise."},
                {'type': 'fin', 'titre': 'Et vous ?', 'texte': "Laquelle de ces trois photos manque sur votre fiche Google ?"}]},
    textes={
        'instagram': "En hiver, les chantiers de maçonnerie ralentissent. C'est le bon moment pour remettre des photos récentes sur votre fiche Google.\n\nVotre fiche Google, c'est ce que voit un particulier quand il tape « maçon » sur Google Maps, avec vos photos, vos avis et votre numéro. Avant de demander un devis, il regarde surtout les photos.\n\nTrois photos à ajouter cet hiver.\n1. Un mur terminé, pris de face, en pleine lumière.\n2. Un chantier en cours, bâché et rangé.\n3. Vous, sur le chantier, pour mettre un visage sur le nom.\n\nLaquelle de ces trois photos manque aujourd'hui sur votre fiche Google ?\n\n#FicheGoogle #Macon #Maconnerie #ReferencementLocal #GoogleBusinessProfile",
    })

add(L, '19:00', intention='utile', metier='electricien', angle='peur-de-perdre', format='fiche', ton='scene', symptome='concurrent-plus-riche',
    slug='electricien-concurrent-brest',
    accroche="Ce matin à Brest, un client hésite entre deux électriciens sur Google Maps. Il appelle celui dont la fiche Google vit encore.",
    premier_commentaire="Une idée de photo qui parle aux clients. Un tableau électrique neuf, porte ouverte, étiquettes lisibles, avec une phrase sur ce qui a été remplacé.",
    tiktok_title="Électricien à Brest, le client compare deux fiches Google. Il appelle laquelle ?",
    youtube_title="Électricien à Brest, deux fiches Google, et le client n'en appelle qu'une",
    textes={
        'tiktok': "Ce matin à Brest, un client hésite entre deux électriciens sur Google Maps. Il appelle celui dont la fiche Google vit encore.\nMême note, même quartier. La différence se voit sur les photos et les réponses aux avis.\n\n#FicheGoogle #Electricien #Brest\n\n" + ABO,
        'instagram': "Ce matin à Brest, un client hésite entre deux électriciens sur Google Maps. Il appelle celui dont la fiche Google vit encore.\n\nSur Google Maps, chaque électricien a sa fiche Google, avec la note, les photos et le bouton Appeler. Le client ne vous connaît pas. Il juge sur ce qu'il voit.\n\nD'un côté, un tableau électrique refait la semaine dernière et une réponse sous chaque avis. De l'autre, une photo de camionnette qui date de 2021.\n\nVotre fiche Google ressemble plutôt à la première ou à la seconde ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Electricien #Electricite #Brest #ReferencementLocal",
        'youtube': "Électricien à Brest, deux fiches Google, et le client n'en appelle qu'une.\n\nLa fiche Google, c'est la carte de visite que Google montre à votre place, avec vos photos, vos avis, vos horaires et votre téléphone. Le client la compare à celle de vos voisins avant d'appeler.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis.\n\nQu'est-ce qui vous fait appeler un électricien plutôt qu'un autre ?\n\n#FicheGoogle #Electricien #Brest",
        'facebook': "Ce matin à Brest, un client hésite entre deux électriciens sur Google Maps. Il appelle celui dont la fiche Google vit encore.\n\nQuand on cherche « électricien » près de chez soi, Google affiche des fiches Google avec photos, avis et horaires. La vôtre en fait partie, à côté de celles de vos concurrents.\n\nÀ note égale, le client regarde le reste. Des chantiers récents, des avis qui ont une réponse. C'est souvent là que tout se joue.\n\nQuand avez-vous ajouté un chantier sur votre fiche Google pour la dernière fois ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Electricien #Electricite #Brest #ReferencementLocal",
    })

# ───────────────────────── MARDI 15 ─────────────────────────
add(M, '13:00', intention='preuve', metier='coiffeur', angle='preuve', format='avant-apres', ton='avant-apres', symptome='photos-anciennes',
    slug='coiffeuse-avant-apres-photos',
    accroche="Avant, la fiche Google du salon Durand montrait la devanture et rien d'autre. Après, elle montre une coupe de la semaine, chaque lundi.",
    premier_commentaire="Une précision importante. Demandez toujours l'accord de la cliente avant de publier une photo de sa coupe, et cadrez sur les cheveux plutôt que sur le visage.",
    visuel={'gabarit': 'avant-apres', 'surtitre': "Démonstration sur la fiche Google d'un salon de coiffure", 'titre': 'La même fiche Google, avec une coupe chaque lundi',
            'mot': 'chaque lundi',
            'carte': {'enseigne': 'Salon Durand', 'metier': 'Coiffeuse', 'avant': 'Une seule photo, la devanture', 'apres': 'Une coupe récente chaque lundi'},
            'cta': 'question', 'question': 'Votre fiche Google montre-t-elle vos coupes récentes ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Avant, une devanture', 'texte': "La fiche Google montrait la façade du salon. Rien sur les coupes, les couleurs ou l'ambiance."},
                {'type': 'point', 'numero': '2', 'titre': 'Après, une coupe chaque lundi', 'texte': "Un balayage, une coupe courte, un chignon de mariée. Une photo par semaine, avec l'accord de la cliente."},
                {'type': 'point', 'numero': '3', 'titre': 'Ce que voit la cliente', 'texte': "Avant de réserver, elle voit le travail du salon cette semaine, pas celui d'il y a longtemps."},
                {'type': 'fin', 'titre': 'Et votre salon ?', 'texte': "Quelle coupe de cette semaine aimeriez-vous montrer sur votre fiche Google ?"}]},
    textes={
        'instagram': "Avant, la fiche Google du salon Durand montrait la devanture et rien d'autre. Après, elle montre une coupe de la semaine, chaque lundi.\n\nUn exemple inventé, mais très courant. Quand on tape « coiffeur près de moi », Google affiche des fiches Google avec photos, avis et horaires. Les clientes regardent d'abord les photos.\n\nAvant, il y avait la devanture, et c'est tout. Après, chaque lundi, une coupe de la semaine, prise avec l'accord de la cliente. Un balayage, une coupe courte, un chignon.\n\nLa cliente qui hésite entre deux salons voit tout de suite le travail de celui-ci.\n\nQuelle coupe de cette semaine montreriez-vous en premier sur votre fiche Google ?\n\n#FicheGoogle #Coiffeuse #Coiffure #ReferencementLocal #GoogleBusinessProfile",
        'linkedin': "Dans un salon de coiffure, la fiche Google fait souvent le premier rendez-vous à votre place.\nEncore faut-il qu'elle montre le travail du salon.\n\nLa fiche Google, c'est ce que Google affiche quand une cliente cherche « coiffeur » dans sa ville, avec la note, les avis, les horaires et les photos. Avant de réserver, beaucoup de clientes regardent d'abord les photos.\n\nUn exemple fictif. Avant, la fiche Google du salon Durand montrait la devanture, et rien d'autre.\n\nAprès, chaque lundi, une photo d'une coupe de la semaine, prise avec l'accord de la cliente. Un balayage, une coupe courte, un chignon de mariée.\n\nUne cliente qui compare deux salons voit tout de suite lequel montre son savoir-faire aujourd'hui.\n\nC'est ce que fait Proenligne chaque semaine, avec une photo le lundi, une publication le jeudi et une réponse à chaque avis.\n\nEssayez Proenligne gratuitement, 30 jours offerts, sans engagement. Rendez-vous sur la page Proenligne.\n\n#FicheGoogle #GoogleBusinessProfile #ReferencementLocal #Coiffure #TPE",
    })

add(M, '19:00', intention='utile', metier='estheticienne', angle='gain-de-temps', format='libre', ton='question', symptome='aucune-publication', ab='A',
    slug='estheticienne-swipe-soirees-bordeaux',
    accroche="Esthéticienne à Bordeaux, les fêtes approchent. Combien de soirées passez-vous sur votre fiche Google ?",
    premier_commentaire="Une astuce pour décembre. Une publication sur les bons cadeaux, avec une photo de l'emballage et la date limite pour les commander, sert jusqu'à Noël.",
    tiktok_title="Esthéticienne à Bordeaux, combien de soirées sur votre fiche Google ?",
    youtube_title="Esthéticienne, combien de soirées passez-vous sur votre fiche Google avant les fêtes ?",
    textes={
        'tiktok': "Esthéticienne à Bordeaux, les fêtes approchent. Combien de soirées passez-vous sur votre fiche Google ?\nLes bons cadeaux à annoncer, les avis à remercier, les photos à choisir. Tout se fait après le dernier soin.\n\n#FicheGoogle #Estheticienne #Bordeaux\n\n" + ABO,
        'instagram': "Esthéticienne à Bordeaux, les fêtes approchent. Combien de soirées passez-vous sur votre fiche Google ?\n\nVotre fiche Google, c'est ce qu'une cliente voit quand elle cherche « institut de beauté » sur Google Maps, avec vos photos, vos avis et vos horaires. En décembre, elle y cherche aussi une idée de cadeau.\n\nAlors le soir, après le dernier soin, vous annoncez les bons cadeaux, vous remerciez les avis, vous choisissez une photo. Une à une, ces tâches sont courtes. Ensemble, elles occupent la soirée.\n\nEt vous, combien de soirées par semaine passez-vous sur votre fiche Google en ce moment ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Estheticienne #InstitutDeBeaute #Bordeaux #ReferencementLocal",
        'youtube': "Esthéticienne à Bordeaux, combien de soirées passez-vous sur votre fiche Google avant les fêtes ?\n\nLa fiche Google présente votre institut sur Google et Google Maps, avec vos photos, vos avis et vos horaires. En décembre, les clientes y cherchent aussi des idées de cadeaux.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis, à votre place.\n\nÀ quelle heure terminez-vous vraiment votre journée en décembre ?\n\n#FicheGoogle #Estheticienne #Bordeaux",
        'facebook': "Esthéticienne à Bordeaux, les fêtes approchent. Combien de soirées passez-vous sur votre fiche Google ?\n\nSur Google Maps, chaque institut a sa fiche Google, avec la note, les photos et les avis. Avant les fêtes, les clientes la regardent pour réserver un soin ou offrir un bon cadeau.\n\nPour qu'elle soit à jour, vous vous y mettez le soir. Une publication pour les fêtes, trois avis à remercier, une photo de la cabine décorée.\n\nVous gardez un soir fixe pour votre fiche Google, ou vous la mettez à jour un peu chaque jour ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Estheticienne #InstitutDeBeaute #Bordeaux #ReferencementLocal",
    })

# ───────────────────────── MERCREDI 16 ─────────────────────────
# Signal sous le seuil exploré une fois (avis-negatif-seul, indice vues 1,56 sur 3 posts).
add(ME, '13:00', intention='utile', metier='chauffagiste', angle='peur-de-perdre', format='conseil', ton='contre-intuitif', symptome='avis-negatif-seul',
    slug='chauffagiste-avis-negatif-hiver',
    accroche="Chauffagiste, une mauvaise note sur votre fiche Google n'est pas grave en soi. La laisser sans réponse, c'est autre chose.",
    premier_commentaire="Une précision utile. Répondez sans donner de détails sur le logement ni sur le client, et proposez d'en parler par téléphone pour régler la situation.",
    visuel={'gabarit': 'conseil', 'surtitre': 'Chauffagistes, un avis déçu sur votre fiche Google', 'titre': 'Comment répondre à un client resté sans chauffage',
            'mot': 'sans chauffage',
            'points': ["Remerciez le client et reconnaissez le froid qu'il a subi",
                       "Expliquez le délai en une phrase, sans vous justifier",
                       "Proposez un appel pour trouver une solution ensemble"],
            'cta': 'question', 'question': 'Avez-vous déjà répondu à un avis déçu ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Reconnaître le froid', 'texte': "Un client sans chauffage a passé une mauvaise soirée. Le dire en une phrase calme souvent le ton."},
                {'type': 'point', 'numero': '2', 'titre': 'Expliquer en une phrase', 'texte': "Une pièce en rupture, un pic d'appels. Une explication courte suffit, sans accuser personne."},
                {'type': 'point', 'numero': '3', 'titre': 'Proposer un appel', 'texte': "Le futur client qui lit la réponse voit un chauffagiste qui ne laisse personne dans le froid."},
                {'type': 'fin', 'titre': 'Et vous ?', 'texte': "Comment répondez-vous aujourd'hui à un avis déçu sur votre fiche Google ?"}]},
    textes={
        'instagram': "Chauffagiste, une mauvaise note sur votre fiche Google n'est pas grave en soi. La laisser sans réponse, c'est autre chose.\n\nAvant d'appeler un chauffagiste, le client ouvre sa fiche Google sur Google Maps et lit les avis, les horaires et vos réponses. En hiver, il lit aussi les avis mécontents, pour voir comment vous réagissez.\n\nTrois règles pour répondre.\n1. Remerciez le client et reconnaissez le froid qu'il a subi.\n2. Expliquez le délai en une phrase, sans vous justifier.\n3. Proposez un appel pour trouver une solution ensemble.\n\nUne réponse calme montre au futur client que vous ne laissez personne dans le froid.\n\nAvez-vous déjà répondu à un avis déçu sur votre fiche Google ?\n\n#FicheGoogle #Chauffagiste #Chauffage #ReferencementLocal #GoogleBusinessProfile",
    })

add(ME, '19:00', intention='utile', metier='autoecole', angle='peur-de-perdre', format='recherche', ton='replique', symptome='fiche-oubliee',
    slug='autoecole-classement-tours',
    accroche="« Maman, celle-là n'a même pas de photos. » Auto-école à Tours, que voit un futur élève sur votre fiche Google ?",
    premier_commentaire="Une idée de photo pour une auto-école. La voiture d'école propre, garée devant l'agence, avec un élève qui vient d'avoir son permis, s'il est d'accord.",
    tiktok_title="Auto-école à Tours, que voit un futur élève sur votre fiche Google ?",
    youtube_title="Auto-école à Tours, un futur élève tape votre ville sur Google. Il trouve votre fiche Google ?",
    textes={
        'tiktok': "« Maman, celle-là n'a même pas de photos. » Auto-école à Tours, que voit un futur élève sur votre fiche Google ?\nIl tape « auto-école Tours » et regarde les premières fiches Google. Rarement plus loin.\n\n#FicheGoogle #AutoEcole #Tours\n\n" + ABO2,
        'instagram': "« Maman, celle-là n'a même pas de photos. » Auto-école à Tours, que voit un futur élève sur votre fiche Google ?\n\nUn futur élève, souvent avec ses parents, tape « auto-école Tours » sur son téléphone. Google lui montre des fiches Google, avec la note, les photos, les avis et l'itinéraire.\n\nIl regarde les premières, lit deux avis, et regarde les photos. Une voiture d'école, une salle de code, un moniteur souriant. S'il ne voit rien de tout ça, il passe à la suivante.\n\nAvez-vous déjà cherché « auto-école » et votre ville sur Google, comme le ferait un futur élève ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #AutoEcole #Permis #Tours #ReferencementLocal",
        'youtube': "Auto-école à Tours, un futur élève tape votre ville sur Google. Il trouve votre fiche Google ?\n\nVotre fiche Google, c'est ce qui s'affiche quand on cherche « auto-école » sur Google ou Google Maps, avec vos photos, vos avis et vos horaires. Les familles la regardent avant de pousser la porte.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis.\n\nQue regardez-vous en premier sur la fiche Google d'une auto-école ?\n\n#FicheGoogle #AutoEcole #Tours",
        'facebook': "« Maman, celle-là n'a même pas de photos. » Auto-école à Tours, que voit un futur élève sur votre fiche Google ?\n\nCherchez « auto-école » dans votre ville. Les encadrés avec une note, des photos et un itinéraire sont des fiches Google. Les parents les comparent avant d'inscrire leur enfant.\n\nUne fiche Google avec des photos récentes et des avis qui ont une réponse donne envie de passer. Une fiche Google sans photo fait hésiter.\n\nQuelle photo de votre auto-école aimeriez-vous qu'un parent voie en premier ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #AutoEcole #Permis #Tours #ReferencementLocal",
    })

# ───────────────────────── JEUDI 17 ─────────────────────────
add(J, '12:30', intention='utile', metier='estheticienne', angle='gain-de-temps', format='libre', ton='question', symptome='aucune-publication', ab='B',
    slug='estheticienne-swipe-soirees-bordeaux',
    accroche="Esthéticienne à Bordeaux, votre fiche Google vous attend après le dernier soin ?",
    premier_commentaire="Regrouper les réponses aux avis sur un seul moment de la journée, par exemple à la pause de midi, libère souvent la soirée.",
    tiktok_title="Esthéticienne à Bordeaux, votre fiche Google vous attend après le dernier soin ?",
    textes={
        'tiktok': "Esthéticienne à Bordeaux, votre fiche Google vous attend après le dernier soin ?\nLes avis, les bons cadeaux, les photos des fêtes. Tout attend la fin de la journée.\n\n#FicheGoogle #Estheticienne #Bordeaux\n\n" + ABO,
    })

add(J, '13:00', intention='utile', metier='plombier', angle='gain-de-temps', format='question', ton='scene', symptome='horaires-faux',
    slug='plombier-sondage-horaires-fetes',
    accroche="La veille de Noël, une fuite sous l'évier. Le client ouvre Google Maps et regarde d'abord les horaires sur votre fiche Google.",
    premier_commentaire="Une précision pratique. Les horaires spéciaux se règlent jour par jour. Pensez aussi à la Saint-Sylvestre et au jour de l'An, souvent oubliés.",
    visuel={'gabarit': 'question', 'surtitre': 'Plombiers, le petit sondage des fêtes', 'titre': 'Vos horaires des fêtes sont-ils sur votre fiche Google ?',
            'mot': 'horaires des fêtes',
            'reponses': ['Oui, ils sont déjà à jour', 'Pas encore, je le fais cette semaine', "Je ne savais pas que c'était possible"],
            'cta': 'question', 'question': 'Et vous, quelle réponse choisissez-vous ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Des horaires spéciaux existent', 'texte': "Sur votre fiche Google, vous pouvez indiquer des horaires différents pour un jour férié précis."},
                {'type': 'point', 'numero': '2', 'titre': 'Le client les voit tout de suite', 'texte': "Il sait avant d'appeler si vous intervenez à Noël ou s'il doit chercher ailleurs."},
                {'type': 'point', 'numero': '3', 'titre': 'Moins d\'appels pour rien', 'texte': "Les jours de fermeture, vous n'êtes plus dérangé en plein repas de famille."},
                {'type': 'fin', 'titre': 'À vous de répondre', 'texte': "Oui, pas encore, ou vous ne saviez pas ? Dites-le en commentaire."}]},
    textes={
        'instagram': "La veille de Noël, une fuite sous l'évier. Le client ouvre Google Maps et regarde d'abord les horaires sur votre fiche Google.\n\nVotre fiche Google, c'est ce qui s'affiche quand un client cherche « plombier » sur Google ou Google Maps, avec vos photos, vos avis et vos horaires. Pendant les fêtes, ce sont les horaires qu'il regarde en premier.\n\nVotre fiche Google permet d'indiquer des horaires spéciaux pour un jour férié. Le client voit tout de suite si vous intervenez. Et les jours où vous êtes fermé, vous n'êtes plus dérangé en plein repas de famille.\n\nVos horaires des fêtes sont-ils déjà sur votre fiche Google ? Oui, pas encore, ou vous ne saviez pas que c'était possible ?\n\n#FicheGoogle #Plombier #Plomberie #ReferencementLocal #GoogleBusinessProfile",
        'linkedin': "Pendant les fêtes, la fiche Google d'un plombier est souvent consultée pour une seule information, ses horaires.\nOr beaucoup d'entreprises affichent encore leurs horaires habituels.\n\nLa fiche Google, c'est l'encadré que Google affiche quand un particulier cherche « plombier » près de chez lui, avec la note, les avis, les horaires et le téléphone.\n\nGoogle permet d'y indiquer des horaires spéciaux pour un jour férié. C'est rapide, et cela change deux choses.\n\nLe client en urgence sait tout de suite si vous intervenez, et il appelle sans hésiter.\n\nVotre équipe ne reçoit plus d'appels les jours de fermeture, en plein repas de famille.\n\nC'est le genre de détail qu'une fiche Google suivie chaque semaine ne laisse pas passer. Proenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis.\n\nEssayez Proenligne gratuitement, 30 jours offerts, sans engagement. Rendez-vous sur la page Proenligne.\n\nVos horaires des fêtes sont-ils déjà indiqués sur votre fiche Google ?\n\n#FicheGoogle #GoogleBusinessProfile #ReferencementLocal #Plombier #Artisanat",
    })

add(J, '19:00', intention='utile', metier='boulangerie', angle='peur-de-perdre', format='fiche', ton='pendant-que', symptome='pas-de-nouveaute', ab='A',
    slug='boulangerie-concurrent-quimper',
    accroche="Boulangerie à Quimper, pendant que vous êtes au fournil, celle d'en face montre sa vitrine de Noël sur sa fiche Google.",
    premier_commentaire="Une photo qui marche bien en décembre. La vitrine décorée prise de l'extérieur à la tombée de la nuit, lumières allumées, sans reflet sur la vitre.",
    tiktok_title="Boulangerie à Quimper, celle d'en face montre sa vitrine sur sa fiche Google",
    youtube_title="Boulangerie à Quimper, celle d'en face montre sa vitrine de Noël sur sa fiche Google",
    textes={
        'tiktok': "Boulangerie à Quimper, pendant que vous êtes au fournil, celle d'en face montre sa vitrine de Noël sur sa fiche Google.\nLe client qui cherche une boulangerie sur Google Maps passe la porte de celle qui donne envie.\n\n#FicheGoogle #Boulangerie #Quimper\n\n" + ABO2,
        'instagram': "Boulangerie à Quimper, pendant que vous êtes au fournil, celle d'en face montre sa vitrine de Noël sur sa fiche Google.\n\nSur Google Maps, chaque boulangerie a sa fiche Google, avec la note, les horaires, les photos et l'itinéraire. Avant Noël, on la regarde pour savoir où trouver une belle bûche ou un pain spécial.\n\nVous êtes au fournil dès l'aube, sans une minute pour les photos. En face, la vitrine décorée est déjà sur Google, avec les horaires des fêtes.\n\nLe client ne goûte pas avant de choisir. Il regarde, puis il prend l'itinéraire.\n\nQuelle photo de votre boutique montreriez-vous cette semaine sur votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Boulangerie #Boulanger #Quimper #ReferencementLocal",
        'youtube': "Boulangerie à Quimper, celle d'en face montre sa vitrine de Noël sur sa fiche Google.\n\nQuand on tape « boulangerie près de moi », Google affiche des fiches Google avec photos, avis et horaires. La vôtre en fait partie, juste à côté de celles de vos concurrents.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis, pendant que vous êtes au fournil.\n\nQu'est-ce qui vous donne envie d'entrer dans une boulangerie que vous ne connaissez pas ?\n\n#FicheGoogle #Boulangerie #Quimper",
        'facebook': "Boulangerie à Quimper, pendant que vous êtes au fournil, celle d'en face montre sa vitrine de Noël sur sa fiche Google.\n\nLa fiche Google, c'est la vitrine que Google montre à votre place, avec vos photos, vos avis, vos horaires et l'itinéraire jusqu'à la boutique. Avant les fêtes, elle compte autant que la vraie.\n\nUne photo de la vitrine décorée, les horaires des fêtes, une réponse aux derniers avis. Le client sait où aller avant même de sortir.\n\nVotre vitrine de Noël est-elle déjà visible sur votre fiche Google ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Boulangerie #Boulanger #Quimper #ReferencementLocal",
    })

# ───────────────────────── VENDREDI 18 ─────────────────────────
add(V, '13:00', intention='utile', metier='paysagiste', angle='peur-de-perdre', format='conseil', ton='question', symptome='photos-anciennes',
    slug='paysagiste-jardins-annee',
    accroche="Paysagiste, quels jardins de cette année voit-on sur votre fiche Google ? Les projets du printemps se préparent souvent dès l'hiver.",
    premier_commentaire="Une astuce de cadrage. Photographiez les jardins le matin ou en fin d'après-midi, quand la lumière est douce, et gardez un peu de ciel en haut de l'image.",
    visuel={'gabarit': 'conseil', 'surtitre': "Paysagistes, un bilan de l'année sur votre fiche Google", 'titre': "Trois conseils pour montrer vos jardins de l'année",
            'mot': "jardins de l'année",
            'points': ["Choisissez le jardin dont vous êtes le plus fier",
                       "Montrez un avant et un après pris du même endroit",
                       "Ajoutez une phrase sur ce que voulait le client"],
            'cta': 'question', 'question': 'Quel jardin de cette année montreriez-vous ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Le jardin dont vous êtes fier', 'texte': "Une seule belle réalisation, bien cadrée, parle plus qu'une dizaine de photos floues."},
                {'type': 'point', 'numero': '2', 'titre': 'Un avant et un après', 'texte': "Pris du même endroit, ils montrent tout le travail en un coup d'œil."},
                {'type': 'point', 'numero': '3', 'titre': 'Le souhait du client', 'texte': "« Un coin ombragé pour lire. » Une phrase suffit pour qu'un futur client se projette."},
                {'type': 'fin', 'titre': 'Et vous ?', 'texte': "Quel jardin de cette année aimeriez-vous montrer sur votre fiche Google ?"}]},
    textes={
        'instagram': "Paysagiste, quels jardins de cette année voit-on sur votre fiche Google ? Les projets du printemps se préparent souvent dès l'hiver.\n\nLa fiche Google, c'est ce que voit un particulier quand il tape « paysagiste » sur Google Maps, avec vos photos, vos avis et votre numéro. Celui qui rêve d'une terrasse pour le printemps commence souvent à regarder en hiver.\n\nTrois conseils pour montrer vos jardins de l'année.\n1. Choisissez le jardin dont vous êtes le plus fier.\n2. Montrez un avant et un après pris du même endroit.\n3. Ajoutez une phrase sur ce que voulait le client.\n\nQuel jardin de cette année aimeriez-vous montrer en premier sur votre fiche Google ?\n\n#FicheGoogle #Paysagiste #Jardin #ReferencementLocal #GoogleBusinessProfile",
    })

add(V, '19:00', intention='preuve', metier='garage', angle='preuve', format='recherche', ton='scene', symptome='fiche-oubliee',
    slug='garagiste-swipe-appels-nantes',
    accroche="Garagiste à Nantes, une voiture refuse de démarrer. Le conducteur fait défiler les fiches Google et appelle celle qui a l'air active.",
    premier_commentaire="Une précision pour les fêtes. Si l'atelier ferme quelques jours, indiquez-le dans les horaires spéciaux de votre fiche Google pour éviter les déplacements pour rien.",
    tiktok_title="Garagiste à Nantes, le conducteur en panne appelle quelle fiche Google ?",
    youtube_title="Garagiste à Nantes, en panne, le conducteur fait défiler les fiches Google. Il appelle qui ?",
    textes={
        'tiktok': "Garagiste à Nantes, une voiture refuse de démarrer. Le conducteur fait défiler les fiches Google et appelle celle qui a l'air active.\nMême note, mais une seule fiche Google montre l'atelier cette semaine.\n\n#FicheGoogle #Garagiste #Nantes\n\n" + ABO,
        'instagram': "Garagiste à Nantes, une voiture refuse de démarrer. Le conducteur fait défiler les fiches Google et appelle celle qui a l'air active.\n\nUne démonstration. Le conducteur tape « garage » sur Google Maps. Il voit des fiches Google avec la note, les photos, les horaires et le bouton Appeler. Il les fait défiler du pouce.\n\nLa première montre une façade d'il y a longtemps et aucun avis récent. Il passe. La fiche Google suivante montre une voiture sur le pont cette semaine et une réponse sous chaque avis. Il appuie sur Appeler.\n\nQue regardez-vous en premier quand vous cherchez un garage que vous ne connaissez pas ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Garagiste #Garage #Nantes #ReferencementLocal",
        'youtube': "Garagiste à Nantes, en panne, le conducteur fait défiler les fiches Google. Il appelle qui ?\n\nSur Google Maps, chaque garage a sa fiche Google, avec la note, les photos, les horaires et le bouton Appeler. En panne, on ne lit pas tout. On fait défiler, et on appelle celle qui rassure.\n\nProenligne montre votre atelier le lundi, publie une actualité le jeudi, et répond à chaque avis.\n\nVotre fiche Google donne-t-elle envie d'appuyer sur Appeler ?\n\n#FicheGoogle #Garagiste #Nantes",
        'facebook': "Garagiste à Nantes, une voiture refuse de démarrer. Le conducteur fait défiler les fiches Google et appelle celle qui a l'air active.\n\nVotre fiche Google, c'est l'encadré qui présente votre garage sur Google Maps, avec vos photos, vos avis, vos horaires et votre numéro. Un conducteur en panne la regarde quelques secondes avant de décider.\n\nDes horaires justes, une photo de l'atelier cette semaine, des avis qui ont une réponse. C'est ce qui fait qu'il s'arrête sur la vôtre plutôt que sur la suivante.\n\nVos horaires sur votre fiche Google sont-ils justes pour la semaine de Noël ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Garagiste #Garage #Nantes #ReferencementLocal",
    })

# ───────────────────────── SAMEDI 19 ─────────────────────────
add(S, '12:30', intention='utile', metier='boulangerie', angle='peur-de-perdre', format='fiche', ton='pendant-que', symptome='pas-de-nouveaute', ab='B',
    slug='boulangerie-concurrent-quimper',
    accroche="Boulangerie à Quimper, la vitrine d'en face est sur sa fiche Google. Et la vôtre ?",
    premier_commentaire="Une publication qui sert tout décembre. Les horaires des fêtes et la date limite pour commander, avec une photo de la vitrine.",
    tiktok_title="Boulangerie à Quimper, la vitrine d'en face est sur sa fiche Google. Et la vôtre ?",
    textes={
        'tiktok': "Boulangerie à Quimper, la vitrine d'en face est sur sa fiche Google. Et la vôtre ?\nAvant Noël, on choisit sa boulangerie sur Google Maps, puis on prend l'itinéraire.\n\n#FicheGoogle #Boulangerie #Quimper\n\n" + ABO2,
    })

add(S, '13:00', intention='offre', metier='general', angle='gain-de-temps', format='avant-apres', ton='constat', symptome=None,
    slug='offre-avant-apres-fiche-google',
    accroche="Une fiche Google oubliée, puis une fiche Google qui vit chaque semaine. Entre les deux, Proenligne fait le travail à votre place.",
    premier_commentaire="Vous gardez la main. Les réponses aux avis négatifs vous sont toujours soumises avant d'être publiées. 30 jours offerts, le lien est en bio.",
    visuel={'gabarit': 'avant-apres', 'surtitre': 'Proenligne anime votre fiche Google', 'titre': 'Votre fiche Google, avant et après Proenligne',
            'mot': 'avant et après',
            'carte': {'enseigne': 'Garage Bernard', 'metier': 'Garage', 'avant': 'Dernière photo il y a longtemps', 'apres': 'Photo lundi, publication jeudi'},
            'cta': 'offre',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Le lundi, une photo', 'texte': "Un chantier, une réalisation, votre atelier. Le client voit ce que vous faites en ce moment."},
                {'type': 'point', 'numero': '2', 'titre': 'Le jeudi, une publication', 'texte': "Une courte actualité montre que votre entreprise est active, même pendant les fêtes."},
                {'type': 'point', 'numero': '3', 'titre': 'Une réponse à chaque avis', 'texte': "Les réponses aux avis négatifs attendent toujours votre accord avant d'être publiées."},
                {'type': 'fin', 'titre': 'Essayez Proenligne gratuitement', 'texte': "30 jours offerts, sans engagement. Le lien est dans la bio."}]},
    textes={
        'instagram': "Une fiche Google oubliée, puis une fiche Google qui vit chaque semaine. Entre les deux, Proenligne fait le travail à votre place.\n\nVotre fiche Google, c'est ce que voient vos clients quand ils cherchent votre métier sur Google ou Google Maps, avec vos photos, vos avis et vos horaires. Une fiche Google oubliée fait douter. Une fiche Google active rassure.\n\nAvec Proenligne\n✅ une photo de votre travail paraît chaque lundi\n✅ une publication est faite le jeudi\n✅ chaque avis reçoit une réponse, et vous validez celles aux avis négatifs\n\nEssayez Proenligne gratuitement, 30 jours offerts, sans engagement. Lien en bio.\n\n#FicheGoogle #Artisan #Commercant #ReferencementLocal #GoogleBusinessProfile",
    })

add(S, '19:00', intention='utile', metier='paysagiste', angle='gain-de-temps', format='libre', ton='question', symptome='aucune-publication',
    slug='paysagiste-semaine-rennes',
    accroche="Paysagiste à Rennes, la journée finit à la nuit tombée. Et le soir, c'est encore votre fiche Google qui vous attend ?",
    premier_commentaire="Une astuce pour gagner du temps le soir. Prenez la photo du jardin terminé avant de ranger le matériel, tant qu'il reste un peu de lumière.",
    tiktok_title="Paysagiste à Rennes, le soir, votre fiche Google vous attend encore ?",
    youtube_title="Paysagiste à Rennes, combien de soirées donnez-vous à votre fiche Google ?",
    textes={
        'tiktok': "Paysagiste à Rennes, la journée finit à la nuit tombée. Et le soir, c'est encore votre fiche Google qui vous attend ?\nLes devis, les photos du jour, les avis à remercier. Tout se fait après le chantier.\n\n#FicheGoogle #Paysagiste #Rennes\n\n" + ABO,
        'instagram': "Paysagiste à Rennes, la journée finit à la nuit tombée. Et le soir, c'est encore votre fiche Google qui vous attend ?\n\nEn hiver, il fait nuit tôt et la journée de chantier est dense. Le soir, il reste les devis, et votre fiche Google, ce que voit un client qui cherche « paysagiste » sur Google Maps, avec vos photos et vos avis.\n\nTrier les photos de la journée, remercier un avis, écrire une publication. Rien de long. Mais le soir, après le froid, chaque petite tâche pèse.\n\nCombien de soirées par semaine passez-vous sur les devis et votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Paysagiste #Jardin #Rennes #ReferencementLocal",
        'youtube': "Paysagiste à Rennes, combien de soirées donnez-vous à votre fiche Google ?\n\nVotre fiche Google présente votre entreprise sur Google et Google Maps, avec vos photos de jardins, vos avis et votre numéro. La garder à jour prend du temps, souvent pris le soir.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis, en journée.\n\nÀ quelle heure posez-vous vraiment les outils le soir ?\n\n#FicheGoogle #Paysagiste #Rennes",
        'facebook': "Paysagiste à Rennes, la journée finit à la nuit tombée. Et le soir, c'est encore votre fiche Google qui vous attend ?\n\nSur Google Maps, chaque paysagiste a sa fiche Google, avec la note, les photos de jardins et les avis. Les clients la regardent avant de demander un devis.\n\nAlors, le soir, entre deux devis, vous choisissez une photo et vous répondez aux avis. Une soirée de plus passe sur le téléphone.\n\nQuel soir de la semaine consacrez-vous à votre fiche Google ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Paysagiste #Jardin #Rennes #ReferencementLocal",
    })

# ───────────────────────── DIMANCHE 20 ─────────────────────────
add(D, '13:00', intention='preuve', metier='serrurier', angle='preuve', format='question', ton='contre-intuitif', symptome='avis-sans-reponse',
    slug='serrurier-quiz-deux-fiches',
    accroche="Pour un serrurier, la meilleure note sur Google ne suffit pas toujours. Petit quiz du dimanche sur deux fiches Google.",
    premier_commentaire="Une réponse à un avis négatif n'a pas besoin d'être longue. Un merci, une explication en une phrase et une proposition d'en reparler suffisent.",
    visuel={'gabarit': 'question', 'surtitre': 'Serruriers, le quiz des deux fiches Google', 'titre': 'Quelle fiche Google le client bloqué dehors appelle-t-il ?',
            'mot': 'bloqué dehors',
            'reponses': ['A. Mieux notée, aucun avis répondu', 'B. Moins bien notée, répond à tout'],
            'cta': 'question', 'question': 'Votre réponse, A ou B ?',
            'slides': [
                {'type': 'point', 'numero': 'B', 'titre': 'La réponse est la B', 'texte': "En urgence, le client cherche quelqu'un de fiable. Des réponses calmes sous chaque avis le rassurent souvent."},
                {'type': 'point', 'numero': '2', 'titre': 'Un avis sans réponse inquiète', 'texte': "En serrurerie, le client a peur de l'arnaque. Un avis négatif resté sans réponse le fait douter."},
                {'type': 'point', 'numero': '3', 'titre': 'Une réponse courte suffit', 'texte': "Un merci, une explication en une phrase, une proposition d'en reparler. Le client voit un vrai professionnel."},
                {'type': 'fin', 'titre': 'À vous de jouer', 'texte': "Vos derniers avis ont-ils tous une réponse sur votre fiche Google ?"}]},
    textes={
        'instagram': "Pour un serrurier, la meilleure note sur Google ne suffit pas toujours. Petit quiz du dimanche sur deux fiches Google.\n\nUn client bloqué dehors ouvre Google Maps. Il voit des fiches Google de serruriers, avec la note, les avis, les photos et vos réponses. En urgence, il compare vite.\n\nA. La fiche Google de la serrurerie Martin, mieux notée, mais aucun avis n'a de réponse.\nB. La serrurerie Weber, un peu moins bien notée, mais une réponse calme sous chaque avis.\n\nLaquelle appelle-t-il ? Réponse dans le carrousel. Et vous, A ou B ?\n\n#FicheGoogle #Serrurier #Serrurerie #ReferencementLocal #GoogleBusinessProfile",
    })

add(D, '19:00', intention='utile', metier='coiffeur', angle='peur-de-perdre', format='avis', ton='replique', symptome='photos-anciennes',
    slug='coiffeuse-appels-montpellier',
    accroche="« Celui-là montre ses coupes, j'appelle. » Coiffeuse à Montpellier, votre fiche Google donne-t-elle envie de prendre rendez-vous ?",
    premier_commentaire="Une idée pour les fêtes. Une photo de chignon ou de coiffure de soirée, prise de dos avec l'accord de la cliente, montre ce que vous savez faire pour le réveillon.",
    tiktok_title="Coiffeuse à Montpellier, votre fiche Google fait-elle sonner le téléphone ?",
    youtube_title="Coiffeuse, votre fiche Google donne-t-elle envie d'appeler pour un rendez-vous ?",
    textes={
        'tiktok': "« Celui-là montre ses coupes, j'appelle. » Coiffeuse à Montpellier, votre fiche Google donne-t-elle envie de prendre rendez-vous ?\nAvant les fêtes, on cherche un salon sur Google Maps et on appelle celui qui montre son travail.\n\n#FicheGoogle #Coiffeuse #Montpellier\n\n" + ABO,
        'instagram': "« Celui-là montre ses coupes, j'appelle. » Coiffeuse à Montpellier, votre fiche Google donne-t-elle envie de prendre rendez-vous ?\n\nAvant les fêtes, une cliente cherche « coiffeur » sur Google Maps. Elle tombe sur des fiches Google, avec la note, les photos et le bouton Appeler.\n\nElle fait défiler les photos. Des coupes de la semaine, un balayage réussi, un avis remercié, elle appelle. Une devanture et deux photos anciennes, elle passe au salon suivant.\n\nQue voit une nouvelle cliente en premier sur votre fiche Google, vos coupes ou votre devanture ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Coiffeuse #Coiffure #Montpellier #ReferencementLocal",
        'youtube': "Coiffeuse à Montpellier, votre fiche Google donne-t-elle envie d'appeler pour un rendez-vous ?\n\nLa fiche Google, c'est ce qui apparaît quand une cliente cherche « coiffeur » près de chez elle, avec vos photos, vos avis, vos horaires et votre numéro. Avant les fêtes, elle appelle vite.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis.\n\nVos clientes prennent-elles rendez-vous plutôt par téléphone ou en ligne ?\n\n#FicheGoogle #Coiffeuse #Montpellier",
        'facebook': "« Celui-là montre ses coupes, j'appelle. » Coiffeuse à Montpellier, votre fiche Google donne-t-elle envie de prendre rendez-vous ?\n\nSur Google Maps, chaque salon a sa fiche Google, avec la note, les photos et le bouton Appeler. Une cliente qui ne vous connaît pas décide en regardant vos photos et vos avis.\n\nDes coupes récentes et des avis remerciés lui donnent envie d'appeler. Une fiche Google figée la renvoie au salon d'à côté.\n\nDe quand date la dernière photo de coupe sur votre fiche Google ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Coiffeuse #Coiffure #Montpellier #ReferencementLocal",
    })


def T(date, nom, champ, val):
    c = next(c for c in C if c['date'] == date and c['creneau_nominal'] == nom)
    *chemin, der = champ.split('.')
    o = c
    for k in chemin:
        o = o[int(k)] if isinstance(o, list) else o[k]
    if isinstance(o, list): o[int(der)] = val
    else: o[der] = val


# ───────── Corrections (vérificateur et relecture) ─────────
# ───────── Corrections après la relecture, passe 1 ─────────
P1 = json.load(open(os.path.join(ICI, '_props_2026-12-14_p1.json'), encoding='utf-8'))
for _id, (_d, _n, _ch) in {
    'eb25263': (M, '13:00', 'textes.linkedin'), 'ef8871b': (M, '19:00', 'tiktok_title'), 'e7cd94d': (M, '19:00', 'textes.tiktok'),
    'eacdf27': (M, '19:00', 'textes.instagram'), 'e48de53': (M, '19:00', 'textes.facebook'), 'e39986e': (ME, '13:00', 'textes.instagram'),
    'e12a4be': (ME, '13:00', 'visuel.slides.1.texte'), 'ee5d755': (ME, '13:00', 'visuel.slides.2.texte'), 'eac64c2': (ME, '19:00', 'premier_commentaire'),
    'e94212b': (J, '12:30', 'textes.tiktok'), 'e8cc1ee': (J, '13:00', 'textes.instagram'), 'e755983': (J, '13:00', 'textes.linkedin'),
    'e34008f': (J, '13:00', 'visuel.slides.2.texte'), 'e44eb46': (J, '19:00', 'premier_commentaire'), 'e6af40a': (J, '19:00', 'textes.facebook'),
    'ea7810e': (V, '19:00', 'youtube_title'), 'e91b056': (V, '19:00', 'textes.tiktok'), 'e39c8da': (V, '19:00', 'textes.youtube'),
    'eb3e716': (S, '12:30', 'premier_commentaire'), 'ec564e5': (S, '13:00', 'accroche'), 'e5f5548': (S, '13:00', 'premier_commentaire'),
    'ec1d33f': (S, '13:00', 'textes.instagram'), 'e28e803': (S, '19:00', 'textes.youtube'), 'e16a660': (D, '13:00', 'premier_commentaire'),
    'eb55601': (D, '13:00', 'visuel.reponses.0'), 'ea05b66': (D, '19:00', 'textes.instagram'),
}.items():
    T(_d, _n, _ch, P1[_id])
T(V, '19:00', 'youtube_title', "Garagiste à Nantes, un conducteur en panne compare les fiches Google. Quel garage appelle-t-il ?")
# ───────── Corrections après la relecture, passe 2 (et remise des slides chauffagiste au bon rang : « slide N » = slides[N-2]) ─────────
P2 = json.load(open(os.path.join(ICI, '_props_2026-12-14_p2.json'), encoding='utf-8'))
T(ME, '13:00', 'visuel.slides.0.texte', P1['e12a4be'])
T(ME, '13:00', 'visuel.slides.1.texte', P2['ee5d755'])
T(ME, '13:00', 'visuel.slides.2.texte', P2['ea02b66'])
T(M, '13:00', 'textes.linkedin', P2['eb25263'])
T(M, '19:00', 'textes.tiktok', P2['e7cd94d'])
T(J, '13:00', 'textes.linkedin', P2['e755983'])
# passe 3
T(ME, '13:00', 'visuel.slides.1.texte', "Dites simplement la cause du retard, par exemple une pièce manquante ou trop d'appels ce jour-là, sans accuser personne.")
#CORR

C.sort(key=lambda c: (c['date'], c['creneau_nominal']))
p = os.path.join(ICI, f'{LUNDI}.json')
ancien = {}
if os.path.exists(p):
    for c in json.load(open(p, encoding='utf-8'))['creneaux']:
        ancien[(c['date'], c['creneau_nominal'])] = c.get('media') or {}
for c in C:
    if ancien.get((c['date'], c['creneau_nominal'])):
        c['media'] = ancien[(c['date'], c['creneau_nominal'])]
json.dump({'lundi': LUNDI, 'creneaux': C}, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(C), 'entrées')

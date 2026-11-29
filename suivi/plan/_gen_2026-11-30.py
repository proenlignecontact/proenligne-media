# Générateur du plan de la semaine du 2026-11-30 (écrit par la tâche hebdomadaire ; source des textes)
import json, subprocess, os
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
LUNDI = '2026-11-30'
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


L, M, ME, J, V, S, D = '2026-11-30', '2026-12-01', '2026-12-02', '2026-12-03', '2026-12-04', '2026-12-05', '2026-12-06'
ABO = "Abonnez-vous pour d'autres astuces sur votre fiche Google. 30 jours offerts, lien en bio."
ABO2 = "Abonnez-vous pour voir les autres métiers et leur fiche Google. 30 jours offerts, lien en bio."

# ───────────────────────── LUNDI 30 ─────────────────────────
# Reprise amplifiée (plombier swipe « même note, mais sa fiche Google montre ses chantiers », YouTube 182 vues) :
# même angle sur un autre métier, en carrousel.
add(L, '13:00', intention='utile', metier='electricien', angle='peur-de-perdre', format='conseil', ton='contre-intuitif', symptome='concurrent-plus-riche',
    slug='electricien-meme-note-chantiers',
    accroche="Deux électriciens ont la même note sur Google. Le client appelle pourtant celui dont la fiche Google montre ses chantiers.",
    premier_commentaire="Un tableau électrique refait, photographié porte ouverte et bien éclairé, montre votre soin du détail mieux qu'une longue description.",
    visuel={'gabarit': 'conseil', 'surtitre': 'Électriciens, à note égale sur votre fiche Google', 'titre': 'Trois façons de faire la différence sur votre fiche Google',
            'mot': 'faire la différence',
            'points': ["Publiez une photo de chantier chaque semaine",
                       "Montrez un tableau refait plutôt que votre camion",
                       "Répondez aux avis, même aux plus courts"],
            'cta': 'question', 'question': 'Quelle photo de chantier montrez-vous en premier ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Une photo par semaine', 'texte': "Une photo récente montre au client que votre entreprise travaille en ce moment."},
                {'type': 'point', 'numero': '2', 'titre': 'Le travail avant le camion', 'texte': "Un tableau électrique propre et bien rangé rassure plus qu'une photo du véhicule."},
                {'type': 'point', 'numero': '3', 'titre': 'Des avis qui ont une réponse', 'texte': "Un simple merci sous chaque avis montre qu'une personne lit et suit sa fiche Google."},
                {'type': 'fin', 'titre': 'Et chez vous ?', 'texte': "Quelle est la photo de chantier la plus récente sur votre fiche Google ?"}]},
    textes={
        'instagram': "Deux électriciens ont la même note sur Google. Le client appelle pourtant celui dont la fiche Google montre ses chantiers.\n\nLa fiche Google, c'est la carte de visite que Google montre à votre place, avec vos photos, vos avis, vos horaires et votre téléphone. Quand deux notes se valent, le client regarde le reste.\n\nTrois façons de faire la différence.\n1. Publiez une photo de chantier chaque semaine.\n2. Montrez un tableau refait plutôt que votre camion.\n3. Répondez aux avis, même aux plus courts.\n\nQuelle photo de chantier mettriez-vous en premier sur votre fiche Google ?\n\n#FicheGoogle #Electricien #Electricite #ReferencementLocal #GoogleBusinessProfile",
    })

add(L, '19:00', intention='utile', metier='macon', angle='peur-de-perdre', format='fiche', ton='question', symptome='photos-anciennes',
    slug='macon-appels-bordeaux',
    accroche="Maçon à Bordeaux, votre fiche Google reste muette ? Le client regarde vos photos avant d'appeler.",
    premier_commentaire="Une idée de photo pour l'hiver. Une ouverture de mur porteur ou une chape fraîchement coulée montrent un vrai savoir-faire, même sans soleil.",
    tiktok_title="Maçon à Bordeaux, votre fiche Google reste muette ?",
    youtube_title="Maçon, votre fiche Google montre-t-elle vos chantiers récents ?",
    textes={
        'tiktok': "Maçon à Bordeaux, votre fiche Google reste muette ? Le client regarde vos photos avant d'appeler.\nSur Google Maps, une fiche Google avec des chantiers récents donne envie de décrocher le téléphone.\n\n#FicheGoogle #Macon #Bordeaux\n\n" + ABO,
        'instagram': "Maçon à Bordeaux, votre fiche Google reste muette ? Le client regarde vos photos avant d'appeler.\n\nAvant de confier un mur ou une terrasse, on tape « maçon » et sa ville sur Google Maps. Google affiche des fiches Google, avec la note, les photos et le bouton Appeler.\n\nSi la dernière photo date de plusieurs années, le client se demande si l'entreprise tourne encore. Il appelle celle qui montre un chantier de la semaine.\n\nDe quand date la dernière photo de votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Macon #Maconnerie #Bordeaux #ReferencementLocal",
        'youtube': "Maçon à Bordeaux, votre fiche Google montre-t-elle vos chantiers récents ?\n\nCherchez « maçon » dans votre ville. Les encadrés avec une note et des photos sont des fiches Google. C'est là que le client se fait une idée avant d'appeler.\n\nProenligne publie une photo de vos chantiers le lundi, une publication le jeudi, et répond à chaque avis.\n\nQuel chantier de cette année aimeriez-vous montrer sur votre fiche Google ?\n\n#FicheGoogle #Macon #Bordeaux",
        'facebook': "Maçon à Bordeaux, votre fiche Google reste muette ? Le client regarde vos photos avant d'appeler.\n\nSur Google Maps, chaque maçon a sa fiche Google, avec la note, les photos et le bouton Appeler. Le client la parcourt en quelques secondes.\n\nDes chantiers récents lui montrent une entreprise au travail. Une seule vieille photo le fait hésiter, et il passe à la suivante.\n\nCombien de chantiers de cette année voit-on sur votre fiche Google ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Macon #Maconnerie #Bordeaux #ReferencementLocal",
    })

# ───────────────────────── MARDI 1er ─────────────────────────
add(M, '13:00', intention='preuve', metier='paysagiste', angle='preuve', format='avant-apres', ton='avant-apres', symptome='aucune-publication',
    slug='paysagiste-avant-apres-publications',
    accroche="Avant, la fiche Google du paysagiste Durand n'avait aucune publication. Après, elle raconte un chantier chaque jeudi.",
    premier_commentaire="Une publication n'a pas besoin d'être longue. Deux phrases sur le chantier de la semaine et une photo suffisent, par exemple une haie taillée ou un massif préparé pour l'hiver.",
    visuel={'gabarit': 'avant-apres', 'surtitre': "Démonstration sur la fiche Google d'un paysagiste", 'titre': 'La même fiche Google, avec une publication chaque jeudi',
            'mot': 'chaque jeudi',
            'carte': {'enseigne': 'Paysages Durand', 'metier': 'Paysagiste', 'avant': 'Aucune publication', 'apres': 'Un chantier raconté chaque jeudi'},
            'cta': 'question', 'question': 'Votre fiche Google a-t-elle des publications récentes ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Avant, une fiche Google muette', 'texte': "Une adresse, un téléphone, et rien d'autre. Le client ne savait pas ce que faisait l'entreprise."},
                {'type': 'point', 'numero': '2', 'titre': 'Après, un chantier chaque jeudi', 'texte': "Une haie, un massif, une terrasse. Chaque jeudi, une publication courte montre un vrai chantier."},
                {'type': 'point', 'numero': '3', 'titre': 'Le client voit une équipe active', 'texte': "En comparant deux fiches Google, il repère vite celle qui donne des nouvelles."},
                {'type': 'fin', 'titre': 'Et la vôtre ?', 'texte': "Quelle a été la dernière publication sur votre fiche Google ?"}]},
    textes={
        'instagram': "Avant, la fiche Google du paysagiste Durand n'avait aucune publication. Après, elle raconte un chantier chaque jeudi.\n\nQuand on tape « paysagiste près de moi », Google affiche des fiches Google avec photos, avis et horaires. La vôtre en fait partie, et elle peut aussi porter des publications, comme de petites actualités.\n\nAvant, il y avait une adresse et un téléphone, rien d'autre. Après, chaque jeudi, deux phrases et une photo montrent la haie taillée ou le massif préparé pour l'hiver.\n\nLe client qui compare voit tout de suite quelle entreprise travaille en ce moment.\n\nQuand votre fiche Google a-t-elle eu sa dernière publication ?\n\n#FicheGoogle #Paysagiste #Jardin #ReferencementLocal #GoogleBusinessProfile",
        'linkedin': "La fiche Google d'une entreprise peut porter des publications, comme de petites actualités.\nBeaucoup de dirigeants l'ignorent, et laissent cette rubrique vide.\n\nLa fiche Google, c'est l'encadré que Google affiche quand on cherche votre métier dans votre ville, avec la note, les photos, les horaires et le téléphone.\n\nUn exemple fictif. Avant, la fiche Google de Paysages Durand affichait une adresse et un numéro, sans aucune publication. Le prospect ne savait pas ce que faisait l'équipe.\n\nAprès, chaque jeudi, une publication courte présente le chantier de la semaine, avec une photo. Une haie taillée, un massif préparé pour l'hiver, une terrasse posée.\n\nPour un client qui compare plusieurs entreprises, la différence se voit en quelques secondes. L'une donne des nouvelles, l'autre semble à l'arrêt.\n\nC'est ce que fait Proenligne chaque semaine, avec une photo le lundi, une publication le jeudi et une réponse à chaque avis.\n\nEssayez Proenligne gratuitement, 30 jours offerts, sans engagement. Rendez-vous sur la page Proenligne.\n\n#FicheGoogle #GoogleBusinessProfile #ReferencementLocal #Paysagiste #TPE",
    })

add(M, '19:00', intention='utile', metier='serrurier', angle='peur-de-perdre', format='recherche', ton='scene', symptome='fiche-oubliee', ab='A',
    slug='serrurier-classement-quimper',
    accroche="Serrurier à Quimper, un client bloqué dehors tape votre métier sur Google. Votre fiche Google apparaît où ?",
    premier_commentaire="Faites le test depuis le téléphone d'un proche, pas le vôtre. Tapez « serrurier » et votre ville sur Google Maps, et notez les fiches Google qui sortent avant la vôtre.",
    tiktok_title="Serrurier à Quimper, votre fiche Google apparaît où ?",
    youtube_title="Serrurier, un client bloqué dehors cherche sur Google. Votre fiche Google apparaît où ?",
    textes={
        'tiktok': "Serrurier à Quimper, un client bloqué dehors tape votre métier sur Google. Votre fiche Google apparaît où ?\nSur Google Maps, il appelle souvent l'une des premières fiches Google qu'il voit.\n\n#FicheGoogle #Serrurier #Quimper\n\n" + ABO2,
        'instagram': "Serrurier à Quimper, un client bloqué dehors tape votre métier sur Google. Votre fiche Google apparaît où ?\n\nIl est tard, la clé est restée à l'intérieur. Il sort son téléphone et tape « serrurier » sur Google Maps. Google lui montre des fiches Google, ces encadrés avec la note, les avis et le bouton Appeler.\n\nIl ne fait pas défiler longtemps. Il regarde les premières, lit deux avis, et appelle.\n\nVous avez déjà fait le test ? Votre fiche Google sort à quelle place ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Serrurier #Serrurerie #Quimper #ReferencementLocal",
        'youtube': "Serrurier à Quimper, un client bloqué dehors cherche sur Google. Votre fiche Google apparaît où ?\n\nAvant d'appeler un serrurier, le client ouvre sa fiche Google sur Google Maps et lit les avis, les horaires et vos réponses. En urgence, il choisit vite.\n\nProenligne fait vivre votre fiche Google, avec une photo le lundi, une publication le jeudi et une réponse à chaque avis.\n\nAvez-vous déjà cherché votre propre métier sur Google Maps ?\n\n#FicheGoogle #Serrurier #Quimper",
        'facebook': "Serrurier à Quimper, un client bloqué dehors tape votre métier sur Google. Votre fiche Google apparaît où ?\n\nEn urgence, personne ne fait défiler toute la liste. On ouvre Google Maps, on regarde les premières fiches Google, avec la note, les avis et le téléphone, et on appelle.\n\nUne fiche Google tenue à jour, avec des photos récentes et des avis qui ont une réponse, rassure tout de suite.\n\nQuand avez-vous regardé votre fiche Google pour la dernière fois ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Serrurier #Serrurerie #Quimper #ReferencementLocal",
    })

# ───────────────────────── MERCREDI 2 ─────────────────────────
add(ME, '13:00', intention='utile', metier='plombier', angle='peur-de-perdre', format='question', ton='constat', symptome='aucune-publication',
    slug='plombier-sondage-publications',
    accroche="Sur votre fiche Google, il existe une rubrique pour publier des actualités. Beaucoup de plombiers ne l'ont jamais ouverte.",
    premier_commentaire="Une précision. Les publications se créent depuis votre fiche Google, avec une photo et quelques lignes. Un chantier terminé ou un conseil contre le gel suffit.",
    visuel={'gabarit': 'question', 'surtitre': 'Plombiers, le petit sondage du mercredi', 'titre': 'Avez-vous déjà publié une actualité sur votre fiche Google ?',
            'mot': 'publié une actualité',
            'reponses': ['Oui, de temps en temps', 'Une fois, il y a longtemps', "Jamais, je ne savais pas"],
            'cta': 'question', 'question': 'Et vous, quelle réponse choisissez-vous ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Une rubrique souvent vide', 'texte': "Votre fiche Google peut afficher des publications, avec une photo et quelques lignes."},
                {'type': 'point', 'numero': '2', 'titre': 'Le client voit ce qui est récent', 'texte': "Une publication de la semaine lui montre que votre entreprise travaille en ce moment."},
                {'type': 'point', 'numero': '3', 'titre': 'Deux phrases suffisent', 'texte': "Un ballon d'eau chaude remplacé, un conseil contre le gel. Pas besoin d'écrire un roman."},
                {'type': 'fin', 'titre': 'À vous de répondre', 'texte': "De temps en temps, une fois, ou jamais ? Dites-le en commentaire."}]},
    textes={
        'instagram': "Sur votre fiche Google, il existe une rubrique pour publier des actualités. Beaucoup de plombiers ne l'ont jamais ouverte.\n\nVotre fiche Google, c'est ce qui s'affiche quand un client cherche « plombier » sur Google ou Google Maps, avec vos photos, vos avis et vos horaires. Elle peut aussi montrer de petites publications, avec une photo et deux phrases.\n\nUn ballon d'eau chaude remplacé, un conseil contre le gel, un chantier terminé. Le client qui compare voit une entreprise qui travaille en ce moment.\n\nEt vous, vous avez déjà publié une actualité sur votre fiche Google ? Oui, une fois, ou jamais ?\n\n#FicheGoogle #Plombier #Plomberie #ReferencementLocal #GoogleBusinessProfile",
    })

add(ME, '19:00', intention='utile', metier='coiffeur', angle='gain-de-temps', format='journee', ton='pendant-que', symptome='avis-sans-reponse',
    slug='coiffeuse-swipe-soirees-angers',
    accroche="Coiffeuse à Angers, pendant que le salon ferme, les avis de votre fiche Google attendent une réponse.",
    premier_commentaire="Une astuce pour gagner du temps. Préparez trois débuts de réponse aux avis positifs, puis ajoutez à chaque fois un mot sur la coupe ou la couleur du client.",
    tiktok_title="Coiffeuse à Angers, les avis de votre fiche Google attendent le soir",
    youtube_title="Coiffeuse, le salon ferme, mais les avis de votre fiche Google attendent encore",
    textes={
        'tiktok': "Coiffeuse à Angers, pendant que le salon ferme, les avis de votre fiche Google attendent une réponse.\nLes photos à publier, les avis à lire, les horaires à corriger. Et la soirée y passe.\n\n#FicheGoogle #Coiffeuse #Angers\n\n" + ABO,
        'instagram': "Coiffeuse à Angers, pendant que le salon ferme, les avis de votre fiche Google attendent une réponse.\n\nLa journée, vous coupez, vous colorez, vous conseillez. Le soir, il reste la fiche Google, ce que Google montre quand on cherche « coiffeuse » près de chez soi, avec vos photos, vos avis et vos horaires.\n\nUne réponse à un avis, une photo d'un balayage, une publication. Chaque tâche est courte, mais elles s'empilent, et c'est souvent votre soirée qui y passe.\n\nVous répondez à vos avis plutôt le soir, le matin, ou entre deux clientes ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Coiffeuse #Coiffure #Angers #ReferencementLocal",
        'youtube': "Coiffeuse à Angers, le salon ferme, mais les avis de votre fiche Google attendent encore.\n\nLa fiche Google, c'est l'encadré qui présente votre salon sur Google et Google Maps, avec vos photos, vos avis et vos horaires. Une cliente qui cherche une coiffeuse regarde souvent si les avis ont une réponse.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis à votre place.\n\nCombien de temps passez-vous sur votre fiche Google chaque semaine ?\n\n#FicheGoogle #Coiffeuse #Angers",
        'facebook': "Coiffeuse à Angers, pendant que le salon ferme, les avis de votre fiche Google attendent une réponse.\n\nQuand on tape « coiffeuse près de moi », Google affiche des fiches Google avec photos, avis et horaires. La vôtre en fait partie, et les clientes y lisent vos réponses.\n\nRépondre, publier, mettre une photo. Ce n'est jamais long, mais ça finit souvent tard, une fois le salon balayé.\n\nÀ quel moment de la journée vous occupez-vous de votre fiche Google ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Coiffeuse #Coiffure #Angers #ReferencementLocal",
    })

# ───────────────────────── JEUDI 3 ─────────────────────────
add(J, '12:30', intention='utile', metier='serrurier', angle='peur-de-perdre', format='recherche', ton='scene', symptome='fiche-oubliee', ab='B',
    slug='serrurier-classement-quimper',
    accroche="Serrurier à Quimper, en urgence, vous sortez sur Google ?",
    premier_commentaire="En urgence, le client lit souvent deux ou trois avis avant d'appeler. Une réponse calme sous chaque avis peut faire pencher son choix.",
    tiktok_title="Serrurier à Quimper, en urgence, vous sortez sur Google ?",
    textes={
        'tiktok': "Serrurier à Quimper, en urgence, vous sortez sur Google ?\nBloqué dehors, le client ouvre Google Maps et appelle l'une des premières fiches Google qu'il voit.\n\n#FicheGoogle #Serrurier #Quimper\n\n" + ABO,
    })

add(J, '13:00', intention='utile', metier='autoecole', angle='gain-de-temps', format='conseil', ton='question', symptome='aucune-publication',
    slug='autoecole-idees-publications',
    accroche="Que publier sur la fiche Google d'une auto-école quand il ne se passe « rien » ? Trois idées faciles.",
    premier_commentaire="Une idée de plus. En décembre, une publication sur la conduite par temps de brouillard ou de verglas intéresse aussi les parents des élèves.",
    visuel={'gabarit': 'conseil', 'surtitre': 'Auto-écoles, trois idées pour votre fiche Google', 'titre': 'Quoi publier sur votre fiche Google cette semaine',
            'mot': 'cette semaine',
            'points': ["Annoncez les nouvelles dates du code",
                       "Partagez un conseil de conduite de saison",
                       "Félicitez un élève, s'il est d'accord"],
            'cta': 'question', 'question': 'Que publieriez-vous en premier ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Les dates du code', 'texte': "Une nouvelle session ou un stage de vacances, c'est une information utile pour les familles."},
                {'type': 'point', 'numero': '2', 'titre': 'Un conseil de saison', 'texte': "Brouillard, pluie, nuit qui tombe tôt. Un conseil court montre votre sérieux de moniteur."},
                {'type': 'point', 'numero': '3', 'titre': 'Un permis réussi', 'texte': "Une photo de l'élève avec son accord, et deux mots de félicitations. Rien ne parle mieux."},
                {'type': 'fin', 'titre': 'À vous', 'texte': "Laquelle de ces trois idées allez-vous publier sur votre fiche Google cette semaine ?"}]},
    textes={
        'instagram': "Que publier sur la fiche Google d'une auto-école quand il ne se passe « rien » ? Trois idées faciles.\n\nSur Google Maps, chaque auto-école a sa fiche Google, avec la note, les photos et les horaires. Les parents la regardent souvent avant d'inscrire leur enfant. Elle peut aussi afficher de petites publications.\n\nTrois idées pour cette semaine.\n1. Annoncez les nouvelles dates du code.\n2. Partagez un conseil de conduite de saison.\n3. Félicitez un élève, s'il est d'accord.\n\nLaquelle publieriez-vous en premier ?\n\n#FicheGoogle #AutoEcole #Permis #ReferencementLocal #GoogleBusinessProfile",
        'linkedin': "Que publier sur la fiche Google d'une auto-école quand il ne se passe rien de nouveau ?\nLa question revient souvent chez les gérants, et la rubrique reste vide.\n\nLa fiche Google, c'est ce que Google affiche quand on cherche « auto-école » dans sa ville, avec la note, les avis, les horaires et le téléphone. Les familles la consultent souvent avant une inscription.\n\nElle peut aussi afficher des publications, comme de courtes actualités. Trois idées simples, qui ne demandent aucune préparation.\n\nAnnoncer les prochaines sessions de code ou les stages de vacances.\nPartager un conseil de conduite de saison, pour le brouillard ou la nuit qui tombe tôt.\nFéliciter un élève reçu, avec son accord.\n\nPour un parent qui compare deux auto-écoles, une fiche Google qui donne des nouvelles montre une équipe présente.\n\nProenligne s'en occupe chaque semaine, avec une photo le lundi, une publication le jeudi et une réponse à chaque avis. Essayez Proenligne gratuitement, 30 jours offerts, sans engagement.\n\n#FicheGoogle #GoogleBusinessProfile #ReferencementLocal #AutoEcole #TPE",
    })

# Reprise amplifiée, 2e déclinaison : même angle (à note égale, la fiche Google qui montre le travail) sur un autre métier, en vidéo.
add(J, '19:00', intention='utile', metier='chauffagiste', angle='peur-de-perdre', format='fiche', ton='replique', symptome='concurrent-plus-riche', ab='A',
    slug='chauffagiste-concurrent-montpellier',
    accroche="« Lui, au moins, on voit ses chaudières. » Chauffagiste à Montpellier, sa fiche Google montre son travail, et la vôtre ?",
    premier_commentaire="À note égale, les photos font souvent la différence. Une chaudière posée proprement, avec les raccords bien alignés, montre votre travail mieux qu'un long discours.",
    tiktok_title="Chauffagiste à Montpellier, sa fiche Google montre son travail, et la vôtre ?",
    youtube_title="Chauffagiste, à note égale, sa fiche Google montre son travail, et la vôtre ?",
    textes={
        'tiktok': "« Lui, au moins, on voit ses chaudières. » Chauffagiste à Montpellier, sa fiche Google montre son travail, et la vôtre ?\nMême note sur Google Maps. Le client appelle celui dont la fiche Google montre des chantiers récents.\n\n#FicheGoogle #Chauffagiste #Montpellier\n\n" + ABO,
        'instagram': "« Lui, au moins, on voit ses chaudières. » Chauffagiste à Montpellier, sa fiche Google montre son travail, et la vôtre ?\n\nLe client compare deux chauffagistes sur Google Maps. Deux fiches Google, la même note. L'une montre des chaudières posées cette semaine. L'autre n'a rien de neuf depuis longtemps.\n\nIl ne connaît aucun des deux. Il appelle celui qu'il voit au travail.\n\nQuelle installation récente aimeriez-vous montrer sur votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Chauffagiste #Chauffage #Montpellier #ReferencementLocal",
        'youtube': "Chauffagiste à Montpellier, à note égale, sa fiche Google montre son travail, et la vôtre ?\n\nLa fiche Google, c'est ce que le client voit quand il cherche « chauffagiste » sur Google ou Google Maps, avec les photos, les avis et le téléphone. Quand deux notes se valent, il regarde les photos.\n\nProenligne publie une photo de vos chantiers le lundi, une publication le jeudi, et répond à chaque avis.\n\nQuelle est la photo la plus récente de votre fiche Google ?\n\n#FicheGoogle #Chauffagiste #Montpellier",
        'facebook': "« Lui, au moins, on voit ses chaudières. » Chauffagiste à Montpellier, sa fiche Google montre son travail, et la vôtre ?\n\nSur Google Maps, chaque chauffagiste a sa fiche Google, avec la note, les photos et le bouton Appeler. Quand la chaudière tombe en panne, le client compare vite.\n\nÀ note égale, il garde souvent la fiche Google qui montre des installations récentes. Elle lui prouve que l'entreprise travaille en ce moment.\n\nVotre fiche Google montre-t-elle vos chantiers de cet automne ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Chauffagiste #Chauffage #Montpellier #ReferencementLocal",
    })

# ───────────────────────── VENDREDI 4 ─────────────────────────
add(V, '13:00', intention='preuve', metier='estheticienne', angle='preuve', format='avant-apres', ton='avant-apres', symptome='horaires-faux',
    slug='estheticienne-avant-apres-horaires-fetes',
    accroche="Avant, la fiche Google de l'institut Bernard affichait ses horaires d'été en décembre. Après, elle montre les horaires des fêtes.",
    premier_commentaire="Une précision utile. Votre fiche Google accepte des horaires exceptionnels pour un jour précis, comme le 24 décembre, sans toucher à vos horaires habituels.",
    visuel={'gabarit': 'avant-apres', 'surtitre': "Démonstration sur la fiche Google d'un institut", 'titre': 'La même fiche Google, avec les horaires des fêtes',
            'mot': 'horaires des fêtes',
            'carte': {'enseigne': 'Institut Bernard', 'metier': 'Esthéticienne', 'avant': "Les horaires d'été en décembre", 'apres': 'Les horaires des fêtes à jour'},
            'cta': 'question', 'question': 'Vos horaires des fêtes sont-ils sur votre fiche Google ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': "Avant, des horaires d'été", 'texte': "En décembre, la fiche Google affichait encore les horaires de juillet. Une cliente pouvait trouver porte close."},
                {'type': 'point', 'numero': '2', 'titre': 'Après, les horaires des fêtes', 'texte': "Les ouvertures du dimanche et les fermetures du 25 sont indiquées jour par jour."},
                {'type': 'point', 'numero': '3', 'titre': 'Ce que voit la cliente', 'texte': "Un institut qui tient sa fiche Google à jour. Elle réserve son soin sans avoir à appeler."},
                {'type': 'fin', 'titre': 'Et chez vous ?', 'texte': "Vos horaires de décembre sont-ils déjà sur votre fiche Google ?"}]},
    textes={
        'instagram': "Avant, la fiche Google de l'institut Bernard affichait ses horaires d'été en décembre. Après, elle montre les horaires des fêtes.\n\nSur Google Maps, chaque institut a sa fiche Google, avec la note, les photos et les horaires. Une cliente qui veut offrir un soin vérifie souvent l'heure d'ouverture avant de se déplacer.\n\nAvant, la fiche Google affichait encore les horaires de juillet. Après, les ouvertures du dimanche et les fermetures du 25 sont indiquées jour par jour.\n\nLa cliente voit un institut qui suit sa fiche Google. Elle vient sans hésiter.\n\nVos horaires de décembre sont-ils déjà sur votre fiche Google ?\n\n#FicheGoogle #Estheticienne #InstitutDeBeaute #ReferencementLocal #GoogleBusinessProfile",
    })

add(V, '19:00', intention='utile', metier='boulangerie', angle='peur-de-perdre', format='recherche', ton='question', symptome='aucune-publication',
    slug='boulangerie-classement-caen',
    accroche="Boulangerie à Caen, quand on cherche une boulangerie sur Google, votre fiche Google donne envie d'entrer ?",
    premier_commentaire="En décembre, une photo de la vitrine des fêtes ou des premières bûches sur votre fiche Google donne une bonne raison de pousser votre porte.",
    tiktok_title="Boulangerie à Caen, votre fiche Google donne envie d'entrer ?",
    youtube_title="Boulangerie, quand on cherche sur Google, votre fiche Google donne envie d'entrer ?",
    textes={
        'tiktok': "Boulangerie à Caen, quand on cherche une boulangerie sur Google, votre fiche Google donne envie d'entrer ?\nTapez « boulangerie Caen » sur Google Maps. On choisit souvent celle dont les photos donnent faim.\n\n#FicheGoogle #Boulangerie #Caen\n\n" + ABO2,
        'instagram': "Boulangerie à Caen, quand on cherche une boulangerie sur Google, votre fiche Google donne envie d'entrer ?\n\nCherchez « boulangerie » dans votre ville. Les encadrés avec une note et des photos sont des fiches Google. C'est là qu'un client de passage choisit où acheter son pain.\n\nUne vitrine photographiée cette semaine, une publication pour les fêtes, un horaire à jour. Il voit une boulangerie vivante et prend l'itinéraire.\n\nQuelle photo de votre vitrine mettriez-vous en premier sur votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Boulangerie #Boulanger #Caen #ReferencementLocal",
        'youtube': "Boulangerie à Caen, quand on cherche sur Google, votre fiche Google donne envie d'entrer ?\n\nQuand on tape « boulangerie près de moi », Google affiche des fiches Google avec photos, avis et horaires. La vôtre en fait partie. Le client de passage choisit souvent celle qui donne faim.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis.\n\nAvez-vous déjà cherché votre boulangerie sur Google Maps, comme un client ?\n\n#FicheGoogle #Boulangerie #Caen",
        'facebook': "Boulangerie à Caen, quand on cherche une boulangerie sur Google, votre fiche Google donne envie d'entrer ?\n\nUn client de passage ouvre Google Maps et tape « boulangerie ». Il voit des fiches Google, avec la note, les photos et l'itinéraire.\n\nIl regarde les vitrines, les pains, les horaires. Une fiche Google sans photo récente ne lui dit rien, et il marche jusqu'à la suivante.\n\nVotre fiche Google montre-t-elle votre vitrine des fêtes ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Boulangerie #Boulanger #Caen #ReferencementLocal",
    })

# ───────────────────────── SAMEDI 5 ─────────────────────────
add(S, '12:30', intention='utile', metier='chauffagiste', angle='peur-de-perdre', format='fiche', ton='replique', symptome='concurrent-plus-riche', ab='B',
    slug='chauffagiste-concurrent-montpellier',
    accroche="Chauffagiste à Montpellier, sa fiche Google vit, et la vôtre ?",
    premier_commentaire="Une photo d'installation par semaine suffit à montrer que votre entreprise travaille en ce moment.",
    tiktok_title="Chauffagiste à Montpellier, sa fiche Google vit, et la vôtre ?",
    textes={
        'tiktok': "Chauffagiste à Montpellier, sa fiche Google vit, et la vôtre ?\nMême note sur Google Maps. L'une montre des chaudières posées cette semaine, l'autre rien de neuf.\n\n#FicheGoogle #Chauffagiste #Montpellier\n\n" + ABO,
    })

add(S, '13:00', intention='offre', metier='general', angle='gain-de-temps', format='conseil', ton='constat', symptome=None,
    slug='offre-fiche-google-trois-gestes',
    accroche="Une fiche Google vivante tient en trois gestes par semaine. Proenligne les fait à votre place.",
    premier_commentaire="Pendant l'essai, vous gardez la main. Les réponses aux avis négatifs vous sont toujours soumises avant d'être publiées. 30 jours offerts, le lien est en bio.",
    visuel={'gabarit': 'conseil', 'surtitre': 'Proenligne anime votre fiche Google', 'titre': 'Trois gestes par semaine pour votre fiche Google',
            'mot': 'Trois gestes',
            'points': ["Une photo de votre travail publiée le lundi",
                       "Une publication sur votre fiche Google le jeudi",
                       "Une réponse à chaque avis, validée par vous si négatif"],
            'cta': 'offre',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Le lundi, une photo', 'texte': "Chaque lundi, une photo de votre travail paraît sur votre fiche Google."},
                {'type': 'point', 'numero': '2', 'titre': 'Le jeudi, une publication', 'texte': "Chaque jeudi, une courte actualité montre que votre entreprise est active."},
                {'type': 'point', 'numero': '3', 'titre': 'Chaque avis a sa réponse', 'texte': "Vous validez toujours les réponses aux avis négatifs avant leur publication."},
                {'type': 'fin', 'titre': 'Essayez Proenligne gratuitement', 'texte': "30 jours offerts, sans engagement. Le lien est dans la bio."}]},
    textes={
        'instagram': "Une fiche Google vivante tient en trois gestes par semaine. Proenligne les fait à votre place.\n\nLa fiche Google, c'est la carte de visite que Google montre à votre place, avec vos photos, vos avis, vos horaires et votre téléphone. Pour qu'elle montre une entreprise active, il faut s'en occuper chaque semaine.\n\nAvec Proenligne\n✅ une photo de votre travail est publiée le lundi\n✅ une publication paraît le jeudi\n✅ chaque avis reçoit une réponse, et vous validez celles aux avis négatifs\n\nEssayez Proenligne gratuitement, 30 jours offerts, sans engagement. Lien en bio.\n\n#FicheGoogle #Artisan #Commercant #ReferencementLocal #GoogleBusinessProfile",
    })

add(S, '19:00', intention='preuve', metier='garage', angle='preuve', format='avis', ton='scene', symptome='avis-sans-reponse',
    slug='garagiste-swipe-appels-tours',
    accroche="Garagiste à Tours, une voiture tombe en panne et le client fait défiler les fiches Google. Il appelle laquelle ?",
    premier_commentaire="Un exemple de réponse à un avis. « Merci Thomas pour votre confiance, bonne route avec votre embrayage tout neuf. » Le client qui lit voit un garage qui suit ses clients.",
    tiktok_title="Garagiste à Tours, le client fait défiler les fiches Google, il appelle laquelle ?",
    youtube_title="Garagiste, en panne, le client compare les fiches Google. Il appelle laquelle ?",
    textes={
        'tiktok': "Garagiste à Tours, une voiture tombe en panne et le client fait défiler les fiches Google. Il appelle laquelle ?\nCelle qui montre l'atelier et des avis avec une réponse lui donne confiance.\n\n#FicheGoogle #Garagiste #Tours\n\n" + ABO,
        'instagram': "Garagiste à Tours, une voiture tombe en panne et le client fait défiler les fiches Google. Il appelle laquelle ?\n\nUne démonstration simple. Sur Google Maps, il voit deux garages. Le premier a une fiche Google sans photo récente, et des avis laissés sans réponse. Le second montre son atelier cette semaine, et chaque avis a quelques mots de merci.\n\nLa même note, pas la même impression. C'est le second qu'il appelle.\n\nSur votre fiche Google, vos avis ont-ils tous une réponse ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Garagiste #Garage #Tours #ReferencementLocal",
        'youtube': "Garagiste à Tours, en panne, le client compare les fiches Google. Il appelle laquelle ?\n\nSur Google Maps, chaque garage a sa fiche Google, avec la note, les photos et le bouton Appeler. C'est elle qu'on regarde avant de vous appeler.\n\nProenligne montre votre atelier le lundi, publie une actualité le jeudi, et répond à chaque avis.\n\nQue regardez-vous en premier sur la fiche Google d'un garage ?\n\n#FicheGoogle #Garagiste #Tours",
        'facebook': "Garagiste à Tours, une voiture tombe en panne et le client fait défiler les fiches Google. Il appelle laquelle ?\n\nDeux garages sur Google Maps, la même note. Sur l'une des fiches Google, des photos anciennes et des avis sans réponse. Sur l'autre, l'atelier de la semaine et un merci sous chaque avis.\n\nLe client ne connaît ni l'un ni l'autre. Il appelle celui qui a l'air de s'occuper de ses clients.\n\nCombien d'avis de votre fiche Google attendent une réponse ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Garagiste #Garage #Tours #ReferencementLocal",
    })

# ───────────────────────── DIMANCHE 6 ─────────────────────────
add(D, '13:00', intention='utile', metier='chauffagiste', angle='peur-de-perdre', format='question', ton='contre-intuitif', symptome='photos-anciennes',
    slug='chauffagiste-quiz-photo-chaudiere',
    accroche="La plus belle photo d'une fiche Google de chauffagiste n'est pas toujours celle qu'on croit. Petit quiz du dimanche.",
    premier_commentaire="Une astuce de prise de vue. Photographiez l'installation à hauteur d'yeux, chaufferie rangée, et sans le carton d'emballage dans le coin.",
    visuel={'gabarit': 'question', 'surtitre': 'Chauffagistes, le petit quiz du dimanche', 'titre': 'Quelle photo rassure le plus sur votre fiche Google ?',
            'mot': 'rassure le plus',
            'reponses': ['A. Le logo sur la camionnette', 'B. Une chaudière posée cette semaine', "C. Une photo d'un catalogue"],
            'cta': 'question', 'question': 'Votre réponse, A, B ou C ?',
            'slides': [
                {'type': 'point', 'numero': 'B', 'titre': 'La bonne réponse est la B', 'texte': "Une chaudière posée cette semaine montre votre vrai travail, et qu'il est récent."},
                {'type': 'point', 'numero': '2', 'titre': 'Pourquoi pas le logo', 'texte': "Il a sa place sur votre fiche Google, mais il ne dit rien de la qualité de vos installations."},
                {'type': 'point', 'numero': '3', 'titre': 'Et la photo de catalogue ?', 'texte': "Le client la reconnaît vite. Elle montre un produit, pas votre savoir-faire."},
                {'type': 'fin', 'titre': 'À vous de jouer', 'texte': "Quelle installation de cette semaine allez-vous photographier pour votre fiche Google ?"}]},
    textes={
        'instagram': "La plus belle photo d'une fiche Google de chauffagiste n'est pas toujours celle qu'on croit. Petit quiz du dimanche.\n\nAvant d'appeler, le client ouvre votre fiche Google sur Google Maps, l'encadré avec la note, les avis et les photos. Ce sont souvent les photos qu'il regarde en premier.\n\nA. Le logo sur la camionnette.\nB. Une chaudière posée cette semaine.\nC. Une photo d'un catalogue.\n\nLaquelle rassure le plus ? Réponse dans le carrousel. Et vous, A, B ou C ?\n\n#FicheGoogle #Chauffagiste #Chauffage #ReferencementLocal #GoogleBusinessProfile",
    })

add(D, '19:00', intention='utile', metier='estheticienne', angle='gain-de-temps', format='journee', ton='pendant-que', symptome='avis-sans-reponse',
    slug='estheticienne-soirees-rennes',
    accroche="Esthéticienne à Rennes, pendant que la cabine refroidit, vous répondez encore aux avis de votre fiche Google ?",
    premier_commentaire="Une astuce. Répondez aux avis par petits paquets, deux fois par semaine, plutôt qu'un peu chaque soir. Vous gagnez des soirées entières.",
    tiktok_title="Esthéticienne à Rennes, encore le soir sur votre fiche Google ?",
    youtube_title="Esthéticienne, vous répondez encore le soir aux avis de votre fiche Google ?",
    textes={
        'tiktok': "Esthéticienne à Rennes, pendant que la cabine refroidit, vous répondez encore aux avis de votre fiche Google ?\nLa dernière cliente est partie, et la soirée file sur le téléphone.\n\n#FicheGoogle #Estheticienne #Rennes\n\n" + ABO,
        'instagram': "Esthéticienne à Rennes, pendant que la cabine refroidit, vous répondez encore aux avis de votre fiche Google ?\n\nVotre fiche Google, c'est ce que voit une cliente quand elle cherche un institut sur Google Maps, avec vos photos, vos avis et vos horaires. Elle lit vos réponses avant de réserver.\n\nAlors le soir, une fois la cabine rangée, vous répondez. Un avis, puis un autre, puis une photo à publier. Et la soirée y passe.\n\nVous gardez un moment fixe pour vos avis, ou vous répondez au fil de l'eau ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Estheticienne #InstitutDeBeaute #Rennes #ReferencementLocal",
        'youtube': "Esthéticienne à Rennes, vous répondez encore le soir aux avis de votre fiche Google ?\n\nLa fiche Google, c'est l'encadré qui présente votre institut sur Google et Google Maps, avec vos photos, vos avis et vos horaires. Les réponses aux avis comptent pour la cliente qui hésite.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis à votre place.\n\nÀ quelle heure répondez-vous d'habitude à vos avis ?\n\n#FicheGoogle #Estheticienne #Rennes",
        'facebook': "Esthéticienne à Rennes, pendant que la cabine refroidit, vous répondez encore aux avis de votre fiche Google ?\n\nAvant de réserver, beaucoup de clientes lisent la fiche Google de l'institut, ce que Google affiche avec les photos, les avis et les horaires. Elles regardent aussi si vous répondez.\n\nRépondre prend peu de temps à chaque fois. Mis bout à bout, ce sont souvent des soirées entières.\n\nCombien de soirées par semaine donnez-vous à votre fiche Google ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Estheticienne #InstitutDeBeaute #Rennes #ReferencementLocal",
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
P1 = json.load(open(os.path.join(ICI, '_props_2026-11-30_p1.json'), encoding='utf-8'))
T(M, '13:00', 'premier_commentaire', P1['e61ff11'])
T(M, '13:00', 'visuel.titre', "Chaque jeudi, cette fiche Google montre un nouveau chantier")
T(M, '13:00', 'visuel.mot', "nouveau chantier")
T(ME, '13:00', 'premier_commentaire', P1['e714558'])
T(ME, '13:00', 'textes.instagram', P1['e7c1c8c'])
T(ME, '19:00', 'tiktok_title', "Coiffeuse à Angers, le soir, les avis de votre fiche Google vous attendent ?")
T(ME, '19:00', 'textes.tiktok', P1['ee4a497'])
T(J, '12:30', 'accroche', "Serrurier à Quimper, un client bloqué dehors trouve-t-il votre fiche Google ?")
T(J, '12:30', 'tiktok_title', "Serrurier à Quimper, un client bloqué dehors trouve-t-il votre fiche Google ?")
T(J, '12:30', 'textes.tiktok', P1['ef42b6d'])
T(J, '13:00', 'premier_commentaire', P1['e38da36'])
T(J, '13:00', 'textes.linkedin', P1['e184265'])
T(J, '13:00', 'visuel.titre', "Que publier sur votre fiche Google cette semaine ?")
T(J, '19:00', 'youtube_title', P1['e0adbcb'])
T(J, '19:00', 'tiktok_title', P1['e426e95'])
T(J, '19:00', 'textes.tiktok', P1['ed24376'])
T(J, '19:00', 'textes.instagram', P1['e3e49ea'])
T(J, '19:00', 'textes.youtube', P1['e3d37a0'])
T(V, '13:00', 'visuel.titre', "Cette fiche Google affiche maintenant les horaires des fêtes")
T(V, '13:00', 'visuel.slides.3.texte', "Elle voit un institut qui tient sa fiche Google à jour, et elle vient sans hésiter.")
T(V, '13:00', 'visuel.slides.1.texte', "Les ouvertures du dimanche et la fermeture du jour de Noël sont indiquées jour par jour.")
T(V, '13:00', 'premier_commentaire', "Une précision utile. Votre fiche Google accepte des horaires exceptionnels pour un jour précis, comme la veille de Noël, sans toucher à vos horaires habituels.")
_c = next(c for c in C if c['date'] == V and c['creneau_nominal'] == '13:00')
_c['textes']['instagram'] = _c['textes']['instagram'].replace("les fermetures du 25 sont indiquées", "la fermeture du jour de Noël sont indiquées")
T(S, '12:30', 'accroche', "Chauffagiste à Montpellier, votre concurrent montre ses chantiers sur sa fiche Google. Et vous ?")
T(S, '12:30', 'tiktok_title', "Chauffagiste à Montpellier, votre concurrent montre ses chantiers sur Google. Et vous ?")
T(S, '12:30', 'textes.tiktok', P1['eea2b08'])
T(S, '13:00', 'premier_commentaire', P1['ed49424'])
T(S, '13:00', 'visuel.titre', "Trois gestes par semaine font vivre votre fiche Google")
T(S, '13:00', 'visuel.points.2', "Une réponse à chaque avis, que vous validez si l'avis est négatif")
T(S, '13:00', 'visuel.slides.0.titre', "Le lundi, on montre votre travail")
T(S, '13:00', 'visuel.slides.1.titre', "Le jeudi, une actualité est publiée")
T(S, '19:00', 'premier_commentaire', P1['e57589c'])
T(S, '19:00', 'youtube_title', P1['ef04555'])
T(S, '19:00', 'textes.youtube', P1['e4a85cc'])
T(S, '19:00', 'textes.facebook', P1['ec32694'])
T(D, '13:00', 'accroche', P1['ec10b85'])
T(D, '13:00', 'textes.instagram', P1['e9994c4'])
T(D, '13:00', 'visuel.slides.1.titre', "Le logo ne suffit pas")
T(D, '13:00', 'visuel.slides.2.titre', "La photo de catalogue ne trompe personne")
T(D, '19:00', 'accroche', P1['ea9738a'])
T(D, '19:00', 'tiktok_title', P1['ef06a0d'])
T(D, '19:00', 'textes.tiktok', P1['e5eea8c'])
T(D, '19:00', 'textes.instagram', P1['ecf92fc'])
T(D, '19:00', 'textes.facebook', P1['eb216c0'])

# ───────── Corrections après la relecture, passe 2 ─────────
P2 = json.load(open(os.path.join(ICI, '_props_2026-11-30_p2.json'), encoding='utf-8'))
T(ME, '13:00', 'premier_commentaire', P2['e714558'])
T(V, '13:00', 'visuel.slides.2.texte', "Elle voit un institut qui tient sa fiche Google à jour. Elle sait quand venir.")
T(V, '13:00', 'visuel.slides.3.texte', P2['ee842ea'])
T(D, '13:00', 'visuel.slides.2.titre', P2['ee813ed'])
T(D, '19:00', 'textes.tiktok', P2['e5eea8c'])
T(D, '19:00', 'textes.facebook', P2['eb216c0'])

# Longueur imposée par outils/visuel.py (titre de slide ≤ 40), relu à nouveau
T(D, '13:00', 'visuel.slides.2.titre', "La photo de catalogue ne rassure pas")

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

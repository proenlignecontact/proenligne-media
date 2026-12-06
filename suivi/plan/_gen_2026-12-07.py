# Générateur du plan de la semaine du 2026-12-07 (écrit par la tâche hebdomadaire ; source des textes)
import json, subprocess, os
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
LUNDI = '2026-12-07'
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


L, M, ME, J, V, S, D = '2026-12-07', '2026-12-08', '2026-12-09', '2026-12-10', '2026-12-11', '2026-12-12', '2026-12-13'
ABO = "Abonnez-vous pour d'autres astuces sur votre fiche Google. 30 jours offerts, lien en bio."
ABO2 = "Abonnez-vous pour voir les autres métiers et leur fiche Google. 30 jours offerts, lien en bio."


# ───────────────────────── LUNDI 7 ─────────────────────────
# Reprise amplifiée n°1 (chauffagiste Nantes « votre fiche Google est-elle prête pour l'hiver ? », YouTube 60 vues pour une médiane de 4) :
# même angle sur un autre métier, en carrousel.
add(L, '13:00', intention='utile', metier='plombier', angle='peur-de-perdre', format='conseil', ton='question', symptome='horaires-faux',
    slug='plombier-fiche-google-prete-hiver',
    accroche="Plombier, votre fiche Google est-elle prête pour les premières gelées ? Trois vérifications avant les appels d'urgence.",
    premier_commentaire="Une astuce de saison. Une courte publication sur la protection des compteurs contre le gel montre votre métier et rend service aux clients du quartier.",
    visuel={'gabarit': 'conseil', 'surtitre': "Plombiers, avant le froid sur votre fiche Google", 'titre': 'Votre fiche Google est-elle prête pour l\'hiver ?',
            'mot': "prête pour l'hiver",
            'points': ["Vérifiez vos horaires et vos jours d'astreinte",
                       "Ajoutez une photo récente d'un dépannage",
                       "Répondez aux derniers avis reçus"],
            'cta': 'question', 'question': 'Laquelle de ces vérifications faites-vous en premier ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Des horaires justes', 'texte': "Un client qui a une fuite un samedi doit savoir tout de suite si vous intervenez."},
                {'type': 'point', 'numero': '2', 'titre': 'Une photo de cette saison', 'texte': "Un ballon d'eau chaude remplacé la semaine dernière montre que vous travaillez en ce moment."},
                {'type': 'point', 'numero': '3', 'titre': 'Des avis qui ont une réponse', 'texte': "En urgence, le client lit deux ou trois avis. Une réponse polie le rassure."},
                {'type': 'fin', 'titre': 'Et vous ?', 'texte': "Par quelle vérification commencez-vous sur votre fiche Google cette semaine ?"}]},
    textes={
        'instagram': "Plombier, votre fiche Google est-elle prête pour les premières gelées ? Trois vérifications avant les appels d'urgence.\n\nQuand un tuyau gèle, le client tape « plombier » sur Google Maps. Il tombe sur des fiches Google, ces encadrés avec la note, les horaires, les photos et le bouton Appeler. Il choisit vite, souvent en quelques secondes.\n\n1. Vérifiez vos horaires et vos jours d'astreinte.\n2. Ajoutez une photo récente d'un dépannage.\n3. Répondez aux derniers avis reçus.\n\nLaquelle de ces trois vérifications faites-vous en premier ?\n\n#FicheGoogle #Plombier #Plomberie #ReferencementLocal #GoogleBusinessProfile",
    })

# Reprise amplifiée n°3 (auto-école Caen « pendant que vous êtes en leçon, un futur élève passe votre fiche Google ») : même idée, autre métier.
add(L, '19:00', intention='utile', metier='paysagiste', angle='peur-de-perdre', format='recherche', ton='pendant-que', symptome='fiche-oubliee',
    slug='paysagiste-classement-brest',
    accroche="Paysagiste à Brest, pendant que vous taillez une haie, un client cherche un paysagiste sur Google. Il voit votre fiche Google ?",
    premier_commentaire="Un test simple. Depuis le téléphone d'un proche, tapez « paysagiste » et votre ville sur Google Maps, puis comptez les fiches Google qui passent avant la vôtre.",
    tiktok_title="Paysagiste à Brest, un client vous cherche sur Google. Il voit votre fiche Google ?",
    youtube_title="Paysagiste, pendant que vous taillez une haie, un client cherche votre fiche Google",
    textes={
        'tiktok': "Paysagiste à Brest, pendant que vous taillez une haie, un client cherche un paysagiste sur Google. Il voit votre fiche Google ?\nIl ne fait pas défiler toute la liste. Il appelle souvent l'une des premières.\n\n#FicheGoogle #Paysagiste #Brest\n\n" + ABO2,
        'instagram': "Paysagiste à Brest, pendant que vous taillez une haie, un client cherche un paysagiste sur Google. Il voit votre fiche Google ?\n\nIl tape « paysagiste Brest » sur son téléphone. Google lui montre une liste de fiches Google, avec la note, les photos de jardins et le bouton Appeler.\n\nVous avez les mains dans la terre, le téléphone dans le camion. Lui regarde les premières fiches Google, lit deux avis, et choisit.\n\nVous avez déjà cherché votre métier et votre ville sur Google Maps, comme un client ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Paysagiste #Jardin #Brest #ReferencementLocal",
        'youtube': "Paysagiste à Brest, pendant que vous taillez une haie, un client cherche votre fiche Google.\n\nVotre fiche Google, c'est l'encadré que Google affiche quand on cherche « paysagiste » près de chez soi, avec vos photos de jardins, vos avis et votre numéro.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis, pendant que vous travaillez.\n\nÀ quelle place sort votre fiche Google quand on cherche votre métier ?\n\n#FicheGoogle #Paysagiste #Brest",
        'facebook': "Paysagiste à Brest, pendant que vous taillez une haie, un client cherche un paysagiste sur Google. Il voit votre fiche Google ?\n\nSur Google Maps, chaque paysagiste a sa fiche Google, avec la note, les photos et l'itinéraire. Le client compare en quelques secondes, sans vous connaître.\n\nUne fiche Google avec des jardins récents et des avis qui ont une réponse lui donne envie d'appeler. Une fiche Google oubliée, il la passe.\n\nQuand avez-vous ajouté une photo de jardin sur votre fiche Google pour la dernière fois ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Paysagiste #Jardin #Brest #ReferencementLocal",
    })

# ───────────────────────── MARDI 8 ─────────────────────────
add(M, '13:00', intention='preuve', metier='electricien', angle='preuve', format='avant-apres', ton='avant-apres', symptome='aucune-publication',
    slug='electricien-avant-apres-publications',
    accroche="Avant, la fiche Google d'Électricité Martin n'avait rien publié depuis longtemps. Après, elle montre un chantier chaque jeudi.",
    premier_commentaire="Une idée de publication facile. Un tableau électrique remis aux normes, photographié porte ouverte, avec une phrase sur ce qui a été changé.",
    visuel={'gabarit': 'avant-apres', 'surtitre': "Démonstration sur la fiche Google d'un électricien", 'titre': 'La même fiche Google, avec un chantier chaque jeudi',
            'mot': 'chaque jeudi',
            'carte': {'enseigne': 'Électricité Martin', 'metier': 'Électricien', 'avant': 'Aucune publication récente', 'apres': 'Un chantier publié chaque jeudi'},
            'cta': 'question', 'question': 'Votre fiche Google a-t-elle une publication récente ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Avant, une fiche Google figée', 'texte': "Un numéro, une adresse, et la dernière publication date d'il y a longtemps."},
                {'type': 'point', 'numero': '2', 'titre': 'Après, un chantier chaque jeudi', 'texte': "Un tableau refait, des prises posées, une borne installée. Deux phrases et une photo."},
                {'type': 'point', 'numero': '3', 'titre': 'Ce que voit le client', 'texte': "Il compare deux fiches Google et repère celle qui travaille en ce moment."},
                {'type': 'fin', 'titre': 'Et la vôtre ?', 'texte': "De quand date la dernière publication de votre fiche Google ?"}]},
    textes={
        'instagram': "Avant, la fiche Google d'Électricité Martin n'avait rien publié depuis longtemps. Après, elle montre un chantier chaque jeudi.\n\nUn exemple inventé, mais très courant. La fiche Google, c'est l'encadré que Google affiche quand on cherche « électricien » dans sa ville, avec la note, les photos, les horaires et les publications.\n\nAvant, il y avait un numéro et une adresse, rien d'autre. Après, chaque jeudi, une photo et deux phrases racontent un tableau refait ou une borne installée.\n\nLe client qui compare voit une entreprise au travail.\n\nDe quand date la dernière publication de votre fiche Google ?\n\n#FicheGoogle #Electricien #Electricite #ReferencementLocal #GoogleBusinessProfile",
        'linkedin': "Une fiche Google qui ne publie rien donne l'impression d'une entreprise à l'arrêt.\nC'est pourtant le cas de beaucoup d'artisans très occupés.\n\nLa fiche Google, c'est l'encadré que Google montre quand un prospect cherche votre métier dans votre ville. On y trouve la note, les avis, les photos, les horaires et des publications, comme de petites actualités.\n\nUn exemple fictif. Avant, la fiche Google d'Électricité Martin affichait un numéro et une adresse, sans aucune publication récente.\n\nAprès, chaque jeudi, une publication courte présente un chantier de la semaine, avec une photo. Un tableau remis aux normes, une borne de recharge posée, une rénovation terminée.\n\nUn prospect qui compare deux électriciens voit tout de suite lequel travaille en ce moment.\n\nC'est ce que fait Proenligne chaque semaine, avec une photo le lundi, une publication le jeudi et une réponse à chaque avis.\n\nEssayez Proenligne gratuitement, 30 jours offerts, sans engagement. Rendez-vous sur la page Proenligne.\n\n#FicheGoogle #GoogleBusinessProfile #ReferencementLocal #Electricien #Artisanat",
    })

add(M, '19:00', intention='utile', metier='serrurier', angle='peur-de-perdre', format='fiche', ton='question', symptome='avis-sans-reponse', ab='A',
    slug='serrurier-appels-lyon',
    accroche="Serrurier à Lyon, un seul appel aujourd'hui ? Le client a peut-être lu votre fiche Google avant de choisir.",
    premier_commentaire="En urgence, le client a peur de tomber sur un serrurier malhonnête. Des réponses calmes et polies sous vos avis le rassurent avant même d'appeler.",
    tiktok_title="Serrurier à Lyon, un seul appel aujourd'hui ? Regardez votre fiche Google",
    youtube_title="Serrurier, un seul appel aujourd'hui ? Le client a lu votre fiche Google",
    textes={
        'tiktok': "Serrurier à Lyon, un seul appel aujourd'hui ? Le client a peut-être lu votre fiche Google avant de choisir.\nEn urgence, il cherche un serrurier qui inspire confiance.\n\n#FicheGoogle #Serrurier #Lyon\n\n" + ABO,
        'instagram': "Serrurier à Lyon, un seul appel aujourd'hui ? Le client a peut-être lu votre fiche Google avant de choisir.\n\nUne porte claquée, et le client ouvre Google Maps. Il voit des fiches Google de serruriers, avec la note, les avis et le bouton Appeler.\n\nIl a peur de tomber sur une arnaque. Alors il lit les avis, et surtout les réponses. Un avis resté sans réponse le fait hésiter. Une réponse calme le rassure.\n\nVos derniers avis ont-ils tous une réponse sur votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Serrurier #Serrurerie #Lyon #ReferencementLocal",
        'youtube': "Serrurier à Lyon, un seul appel aujourd'hui ? Le client a lu votre fiche Google avant de choisir.\n\nAvant d'appeler un serrurier, le client ouvre sa fiche Google sur Google Maps et lit les avis, les horaires et vos réponses. En urgence, la confiance se joue là.\n\nProenligne répond à chaque avis, publie une photo le lundi et une actualité le jeudi.\n\nQue lisez-vous en premier sur la fiche Google d'un artisan que vous ne connaissez pas ?\n\n#FicheGoogle #Serrurier #Lyon",
        'facebook': "Serrurier à Lyon, un seul appel aujourd'hui ? Le client a peut-être lu votre fiche Google avant de choisir.\n\nLa fiche Google, c'est ce que Google montre à votre place quand on cherche « serrurier », avec vos avis, vos horaires et votre téléphone. En urgence, le client la lit vite, mais il la lit.\n\nDes avis sans réponse le font douter. Des réponses posées lui montrent un professionnel sérieux, et c'est celui-là qu'il appelle.\n\nRépondez-vous à vos avis le jour même, ou plutôt en fin de semaine ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Serrurier #Serrurerie #Lyon #ReferencementLocal",
    })

# ───────────────────────── MERCREDI 9 ─────────────────────────
# Reprise amplifiée n°4 (coiffeuse Angers « pendant que le salon ferme, les avis de votre fiche Google attendent ») : même sujet, autre métier, en sondage.
add(ME, '13:00', intention='utile', metier='estheticienne', angle='gain-de-temps', format='question', ton='constat', symptome='avis-sans-reponse',
    slug='estheticienne-sondage-heure-avis',
    accroche="Les avis de votre fiche Google arrivent pendant les soins. La réponse, elle, attend souvent le soir.",
    premier_commentaire="Une astuce qui fait gagner du temps. Gardez trois débuts de réponse dans les notes de votre téléphone, puis ajoutez un mot sur le soin de la cliente.",
    visuel={'gabarit': 'question', 'surtitre': 'Esthéticiennes, le petit sondage du mercredi', 'titre': 'Quand répondez-vous aux avis de votre fiche Google ?',
            'mot': 'Quand répondez-vous',
            'reponses': ['Entre deux soins', 'Le soir, une fois rentrée', "Le dimanche, d'un seul coup"],
            'cta': 'question', 'question': 'Et vous, quelle réponse choisissez-vous ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Les avis arrivent en journée', 'texte': "La cliente laisse son avis en sortant de la cabine, pendant que vous êtes déjà avec la suivante."},
                {'type': 'point', 'numero': '2', 'titre': 'La réponse attend le soir', 'texte': "Une fois l'institut fermé, il reste les avis de votre fiche Google à lire et à remercier."},
                {'type': 'point', 'numero': '3', 'titre': 'Une réponse courte suffit', 'texte': "Un merci et un mot sur le soin. Deux phrases, et la cliente se sent écoutée."},
                {'type': 'fin', 'titre': 'À vous de répondre', 'texte': "Entre deux soins, le soir ou le dimanche ? Dites-le en commentaire."}]},
    textes={
        'instagram': "Les avis de votre fiche Google arrivent pendant les soins. La réponse, elle, attend souvent le soir.\n\nQuand une cliente cherche un institut près de chez elle, Google affiche des fiches Google avec les photos, les avis et les horaires. Elle lit les avis, et elle regarde si l'institut répond.\n\nEn journée, vous êtes en cabine. Les avis s'accumulent, et la réponse se fait une fois l'institut fermé, sur le canapé.\n\nEt vous, vous répondez entre deux soins, le soir, ou le dimanche d'un seul coup ?\n\n#FicheGoogle #Estheticienne #InstitutDeBeaute #ReferencementLocal #GoogleBusinessProfile",
    })

add(ME, '19:00', intention='preuve', metier='garage', angle='preuve', format='fiche', ton='replique', symptome='concurrent-plus-riche',
    slug='garagiste-swipe-concurrent-lille',
    accroche="« Celui-là, au moins, on voit son atelier. » Garagiste à Lille, à note égale, quelle fiche Google le client garde-t-il ?",
    premier_commentaire="Une photo qui marche bien pour un garage. Le pont élévateur avec une voiture en cours de réparation, atelier rangé, prise de face et bien éclairée.",
    tiktok_title="Garagiste à Lille, à note égale, quelle fiche Google le client garde-t-il ?",
    youtube_title="Garagiste, même note sur Google, mais quelle fiche Google le client garde-t-il ?",
    textes={
        'tiktok': "« Celui-là, au moins, on voit son atelier. » Garagiste à Lille, à note égale, quelle fiche Google le client garde-t-il ?\nDeux garages, la même note. Il garde celui qui montre son travail.\n\n#FicheGoogle #Garagiste #Lille\n\n" + ABO2,
        'instagram': "« Celui-là, au moins, on voit son atelier. » Garagiste à Lille, à note égale, quelle fiche Google le client garde-t-il ?\n\nUne démonstration en deux fiches Google. Même note, même quartier. La première montre une façade photographiée il y a longtemps. La seconde montre l'atelier cette semaine, une voiture sur le pont, et un merci sous chaque avis.\n\nLe client ne connaît aucun des deux garages. Il garde le second et l'appelle.\n\nQuelle photo de votre atelier montreriez-vous en premier sur votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Garagiste #Garage #Lille #ReferencementLocal",
        'youtube': "Garagiste à Lille, même note sur Google, mais quelle fiche Google le client garde-t-il ?\n\nSur Google Maps, chaque garage a sa fiche Google, avec la note, les photos et le bouton Appeler. Quand deux notes se valent, le client regarde le reste, les photos récentes et les réponses aux avis.\n\nProenligne montre votre atelier le lundi, publie une actualité le jeudi, et répond à chaque avis.\n\nQu'est-ce qui vous fait choisir un garage que vous ne connaissez pas ?\n\n#FicheGoogle #Garagiste #Lille",
        'facebook': "« Celui-là, au moins, on voit son atelier. » Garagiste à Lille, à note égale, quelle fiche Google le client garde-t-il ?\n\nDeux garages sur Google Maps, la même note. Sur la première fiche Google, une vieille façade et des avis sans réponse. Sur la seconde, l'atelier de la semaine et des réponses à chaque avis.\n\nRien ne dit que le premier travaille moins bien. Mais c'est le second que le client appelle.\n\nVotre fiche Google montre-t-elle votre atelier tel qu'il est aujourd'hui ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Garagiste #Garage #Lille #ReferencementLocal",
    })

# ───────────────────────── JEUDI 10 ─────────────────────────
add(J, '12:30', intention='utile', metier='serrurier', angle='peur-de-perdre', format='fiche', ton='question', symptome='avis-sans-reponse', ab='B',
    slug='serrurier-appels-lyon',
    accroche="Serrurier à Lyon, vos réponses aux avis donnent-elles confiance sur votre fiche Google ?",
    premier_commentaire="Un client bloqué dehors lit souvent vos réponses aux avis avant d'appeler. Quelques mots calmes suffisent à le rassurer.",
    tiktok_title="Serrurier à Lyon, vos réponses aux avis donnent confiance sur Google ?",
    textes={
        'tiktok': "Serrurier à Lyon, vos réponses aux avis donnent-elles confiance sur votre fiche Google ?\nIl lit les avis et vos réponses, puis il appelle celui qui inspire confiance.\n\n#FicheGoogle #Serrurier #Lyon\n\n" + ABO,
    })

add(J, '13:00', intention='utile', metier='autoecole', angle='peur-de-perdre', format='conseil', ton='contre-intuitif', symptome='avis-negatif-seul',
    slug='autoecole-repondre-avis-recale',
    accroche="Un avis d'élève déçu sur la fiche Google de votre auto-école peut devenir votre meilleure vitrine. Tout dépend de la réponse.",
    premier_commentaire="Une précision. Attendez le lendemain pour répondre à un avis négatif. Une réponse écrite à froid est presque toujours plus juste.",
    visuel={'gabarit': 'conseil', 'surtitre': 'Auto-écoles, un avis déçu sur votre fiche Google', 'titre': 'Trois règles pour répondre à un élève déçu',
            'mot': 'élève déçu',
            'points': ["Remerciez l'élève d'avoir pris le temps d'écrire",
                       "Expliquez sans vous justifier ni accuser",
                       "Proposez d'en parler de vive voix"],
            'cta': 'question', 'question': 'Comment répondez-vous à un avis déçu ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Un merci pour commencer', 'texte': "Même déçu, l'élève a pris le temps d'écrire. Le remercier calme tout de suite le ton."},
                {'type': 'point', 'numero': '2', 'titre': 'Expliquer sans accuser', 'texte': "Un examen raté arrive à tout le monde. Rappelez ce que vous proposez pour la suite."},
                {'type': 'point', 'numero': '3', 'titre': 'Une porte ouverte', 'texte': "Proposez un rendez-vous ou un appel. Les parents qui lisent voient une école à l'écoute."},
                {'type': 'fin', 'titre': 'Et vous ?', 'texte': "Avez-vous déjà répondu à un avis déçu sur votre fiche Google ?"}]},
    textes={
        'instagram': "Un avis d'élève déçu sur la fiche Google de votre auto-école peut devenir votre meilleure vitrine. Tout dépend de la réponse.\n\nAvant d'inscrire leur enfant, les parents lisent la fiche Google de l'auto-école sur Google Maps, avec la note, les avis et les réponses. Ils lisent aussi les avis mécontents, et surtout ce que vous y avez répondu.\n\nTrois règles simples.\n1. Remerciez l'élève d'avoir pris le temps d'écrire.\n2. Expliquez sans vous justifier ni accuser.\n3. Proposez d'en parler de vive voix.\n\nAvez-vous déjà répondu à un avis déçu sur votre fiche Google ?\n\n#FicheGoogle #AutoEcole #Permis #ReferencementLocal #GoogleBusinessProfile",
        'linkedin': "Un avis négatif sur la fiche Google d'une auto-école n'est pas forcément une mauvaise nouvelle.\nLa réponse que vous y laissez compte souvent davantage que l'avis lui-même.\n\nLa fiche Google, c'est ce que Google affiche quand une famille cherche « auto-école » dans sa ville, avec la note, les avis, les horaires et le téléphone. Les parents y lisent les avis, et les réponses de l'école.\n\nUn élève recalé à l'examen laisse parfois un avis amer. Trois règles pour y répondre.\n\nRemercier l'élève d'avoir pris le temps d'écrire.\nExpliquer sans se justifier ni accuser.\nProposer d'en parler de vive voix.\n\nPour un parent qui hésite, une réponse calme montre une équipe qui suit ses élèves, même quand tout ne se passe pas bien.\n\nProenligne répond à chaque avis, et vous soumet toujours les réponses aux avis négatifs avant publication. Essayez Proenligne gratuitement, 30 jours offerts, sans engagement.\n\nComment répondez-vous aujourd'hui à un avis d'élève déçu ?\n\n#FicheGoogle #GoogleBusinessProfile #ReferencementLocal #AutoEcole #TPE",
    })

# Reprise amplifiée n°2 (électricien Saint-Brieuc « encore devant votre fiche Google à 23 h », YouTube 75 vues) : même angle, autre métier, en vidéo.
add(J, '19:00', intention='utile', metier='coiffeur', angle='gain-de-temps', format='journee', ton='scene', symptome='avis-sans-reponse', ab='A',
    slug='coiffeuse-semaine-toulouse',
    accroche="Il est 23 h. Coiffeuse à Toulouse, vous êtes encore sur votre fiche Google, alors que le salon est fermé depuis des heures ?",
    premier_commentaire="Une astuce pour vos soirées. Prenez les photos de coupes pendant la journée, juste après le brushing, et publiez-les plus tard d'un seul coup.",
    tiktok_title="Coiffeuse à Toulouse, encore sur votre fiche Google à 23 h ?",
    youtube_title="Coiffeuse, il est 23 h et vous êtes encore sur votre fiche Google ?",
    textes={
        'tiktok': "Il est 23 h. Coiffeuse à Toulouse, vous êtes encore sur votre fiche Google, alors que le salon est fermé depuis des heures ?\nUn avis, une photo, une publication. Et la soirée file.\n\n#FicheGoogle #Coiffeuse #Toulouse\n\n" + ABO,
        'instagram': "Il est 23 h. Coiffeuse à Toulouse, vous êtes encore sur votre fiche Google, alors que le salon est fermé depuis des heures ?\n\nLa fiche Google, c'est ce que voit une cliente quand elle tape « coiffeuse » sur Google Maps, avec vos photos, vos avis et vos horaires. Elle mérite d'être tenue à jour, alors vous vous y mettez le soir.\n\nUne réponse à un avis, une photo de balayage, une publication pour les fêtes. Chaque tâche est petite. Mises bout à bout, elles prennent vos soirées.\n\nCombien de soirées par semaine passez-vous sur votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Coiffeuse #Coiffure #Toulouse #ReferencementLocal",
        'youtube': "Coiffeuse à Toulouse, il est 23 h et vous êtes encore sur votre fiche Google ?\n\nVotre fiche Google présente votre salon sur Google et Google Maps, avec vos photos, vos avis et vos horaires. La garder vivante prend du temps, souvent pris sur vos soirées.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis, en journée et à votre place.\n\nÀ quelle heure fermez-vous vraiment votre journée ?\n\n#FicheGoogle #Coiffeuse #Toulouse",
        'facebook': "Il est 23 h. Coiffeuse à Toulouse, vous êtes encore sur votre fiche Google, alors que le salon est fermé depuis des heures ?\n\nSur Google Maps, chaque salon a sa fiche Google, avec la note, les photos et les avis. Les clientes la regardent avant de réserver, et vous le savez.\n\nAlors le soir, vous répondez aux avis et vous cherchez la bonne photo. Ce n'est jamais long, mais ça finit toujours tard.\n\nVous gardez un soir fixe pour votre fiche Google, ou vous y touchez un peu chaque jour ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Coiffeuse #Coiffure #Toulouse #ReferencementLocal",
    })

# ───────────────────────── VENDREDI 11 ─────────────────────────
add(V, '13:00', intention='preuve', metier='boulangerie', angle='preuve', format='avant-apres', ton='avant-apres', symptome='aucune-publication',
    slug='boulangerie-avant-apres-buches',
    accroche="Avant, la fiche Google de la boulangerie Petit ne parlait jamais des fêtes. Après, elle annonce les bûches dès le début de décembre.",
    premier_commentaire="Une précision pratique. Une publication sur votre fiche Google peut porter un bouton Appeler, pratique pour prendre les commandes de bûches.",
    visuel={'gabarit': 'avant-apres', 'surtitre': "Démonstration sur la fiche Google d'une boulangerie", 'titre': 'La même fiche Google, qui annonce les bûches',
            'mot': 'annonce les bûches',
            'carte': {'enseigne': 'Boulangerie Petit', 'metier': 'Boulangerie', 'avant': 'Aucune publication pour les fêtes', 'apres': 'Les bûches annoncées dès décembre'},
            'cta': 'question', 'question': 'Vos fêtes sont-elles annoncées sur votre fiche Google ?',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Avant, rien sur les fêtes', 'texte': "La fiche Google montrait la façade et les horaires. Les clients découvraient les bûches en vitrine, trop tard."},
                {'type': 'point', 'numero': '2', 'titre': 'Après, une publication par semaine', 'texte': "Une photo des bûches, les parfums de l'année et la date limite pour commander."},
                {'type': 'point', 'numero': '3', 'titre': 'Ce que voit le client', 'texte': "En cherchant une boulangerie, il sait déjà où commander son dessert de Noël."},
                {'type': 'fin', 'titre': 'Et chez vous ?', 'texte': "Vos bûches sont-elles déjà sur votre fiche Google ?"}]},
    textes={
        'instagram': "Avant, la fiche Google de la boulangerie Petit ne parlait jamais des fêtes. Après, elle annonce les bûches dès le début de décembre.\n\nCherchez « boulangerie » dans votre ville. Les encadrés avec une note, des photos et des horaires sont des fiches Google. Ils peuvent aussi afficher des publications, comme une petite vitrine en ligne.\n\nAvant, il y avait la façade et les horaires. Après, chaque semaine de décembre, une photo des bûches, les parfums de l'année et la date limite pour commander.\n\nLe client qui cherche une boulangerie sait déjà où commander son dessert.\n\nVos bûches sont-elles déjà sur votre fiche Google ?\n\n#FicheGoogle #Boulangerie #Boulanger #ReferencementLocal #GoogleBusinessProfile",
    })

# Reprise amplifiée n°3, 2e déclinaison (auto-école Caen, « pendant que vous êtes en leçon ») : même idée sur un autre métier, autre accroche.
add(V, '19:00', intention='utile', metier='macon', angle='peur-de-perdre', format='fiche', ton='pendant-que', symptome='photos-anciennes',
    slug='macon-appels-lorient',
    accroche="Maçon à Lorient, pendant que vous montez un mur, un client compare les fiches Google. Il passe la vôtre ?",
    premier_commentaire="Une idée de photo pour l'hiver. Un mur en parpaings monté proprement, photographié en fin de journée avant de bâcher, montre un chantier sérieux.",
    tiktok_title="Maçon à Lorient, pendant votre chantier, on passe votre fiche Google ?",
    youtube_title="Maçon, pendant que vous montez un mur, un client compare les fiches Google",
    textes={
        'tiktok': "Maçon à Lorient, pendant que vous montez un mur, un client compare les fiches Google. Il passe la vôtre ?\nIl regarde les photos de chantier, puis il appelle celui qui montre son travail.\n\n#FicheGoogle #Macon #Lorient\n\n" + ABO,
        'instagram': "Maçon à Lorient, pendant que vous montez un mur, un client compare les fiches Google. Il passe la vôtre ?\n\nIl a un projet de terrasse ou d'extension. Il tape « maçon » sur Google Maps et voit des fiches Google, avec la note, les photos et le bouton Appeler.\n\nVous êtes sur le chantier, le téléphone dans la poche. Lui fait défiler les photos. S'il ne voit que de vieux travaux, il passe à la suivante.\n\nQuel chantier de cette année aimeriez-vous voir en premier sur votre fiche Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Macon #Maconnerie #Lorient #ReferencementLocal",
        'youtube': "Maçon à Lorient, pendant que vous montez un mur, un client compare les fiches Google.\n\nQuand on tape « maçon près de moi », Google affiche des fiches Google avec photos, avis et horaires. La vôtre en fait partie, et ce sont souvent les photos de chantier qui font décrocher le téléphone.\n\nProenligne publie une photo de vos chantiers le lundi, une publication le jeudi, et répond à chaque avis.\n\nDe quand date la dernière photo de chantier sur votre fiche Google ?\n\n#FicheGoogle #Macon #Lorient",
        'facebook': "Maçon à Lorient, pendant que vous montez un mur, un client compare les fiches Google. Il passe la vôtre ?\n\nVotre fiche Google, c'est la vitrine que Google affiche à votre place, avec vos photos, vos avis et votre téléphone. Le client la parcourt pendant que vous travaillez.\n\nDes chantiers récents lui montrent une entreprise active. De vieilles photos le font hésiter, et il appelle ailleurs.\n\nCombien de chantiers de cette année voit-on sur votre fiche Google ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Macon #Maconnerie #Lorient #ReferencementLocal",
    })

# ───────────────────────── SAMEDI 12 ─────────────────────────
add(S, '12:30', intention='utile', metier='coiffeur', angle='gain-de-temps', format='journee', ton='scene', symptome='avis-sans-reponse', ab='B',
    slug='coiffeuse-semaine-toulouse',
    accroche="Coiffeuse à Toulouse, le salon est fermé, mais votre fiche Google vous attend encore ?",
    premier_commentaire="Regrouper les réponses aux avis sur un seul moment de la semaine libère souvent plusieurs soirées.",
    tiktok_title="Coiffeuse à Toulouse, le salon est fermé, votre fiche Google vous attend ?",
    textes={
        'tiktok': "Coiffeuse à Toulouse, le salon est fermé, mais votre fiche Google vous attend encore ?\nLes avis, les photos, les publications. Tout se fait le soir.\n\n#FicheGoogle #Coiffeuse #Toulouse\n\n" + ABO,
    })

add(S, '13:00', intention='offre', metier='general', angle='gain-de-temps', format='conseil', ton='constat', symptome=None,
    slug='offre-fiche-google-vos-soirees',
    accroche="Vos soirées valent mieux qu'une fiche Google à tenir à jour. Proenligne s'occupe de la vôtre à votre place.",
    premier_commentaire="Vous gardez toujours la main. Les réponses aux avis négatifs vous sont soumises avant d'être publiées. 30 jours offerts, le lien est en bio.",
    visuel={'gabarit': 'conseil', 'surtitre': 'Proenligne anime votre fiche Google', 'titre': 'Votre fiche Google vit, vos soirées restent libres',
            'mot': 'soirées restent libres',
            'points': ["Une photo de votre travail chaque lundi",
                       "Une publication sur votre fiche Google le jeudi",
                       "Une réponse à chaque avis, validée par vous si négatif"],
            'cta': 'offre',
            'slides': [
                {'type': 'point', 'numero': '1', 'titre': 'Une photo chaque lundi', 'texte': "Chaque lundi, une photo de votre travail paraît sur votre fiche Google."},
                {'type': 'point', 'numero': '2', 'titre': 'Une actualité le jeudi', 'texte': "Chaque jeudi, une courte publication montre que votre entreprise est active."},
                {'type': 'point', 'numero': '3', 'titre': 'Une réponse à chaque avis', 'texte': "Les réponses aux avis négatifs attendent toujours votre accord avant d'être publiées."},
                {'type': 'fin', 'titre': 'Essayez Proenligne gratuitement', 'texte': "30 jours offerts, sans engagement. Le lien est dans la bio."}]},
    textes={
        'instagram': "Vos soirées valent mieux qu'une fiche Google à tenir à jour. Proenligne s'occupe de la vôtre à votre place.\n\nQuand un client cherche votre métier sur Google ou Google Maps, il tombe sur votre fiche Google, avec vos photos, vos avis et vos horaires. Pour qu'elle montre une entreprise active, il faut s'en occuper régulièrement.\n\nAvec Proenligne\n✅ une photo de votre travail paraît chaque lundi\n✅ une publication est faite le jeudi\n✅ chaque avis reçoit une réponse, et vous validez celles aux avis négatifs\n\nEssayez Proenligne gratuitement, 30 jours offerts, sans engagement. Lien en bio.\n\n#FicheGoogle #Artisan #Commercant #ReferencementLocal #GoogleBusinessProfile",
    })

add(S, '19:00', intention='utile', metier='chauffagiste', angle='peur-de-perdre', format='fiche', ton='question', symptome='photos-anciennes',
    slug='chauffagiste-swipe-clients-vannes',
    accroche="Chauffagiste à Vannes, quand une chaudière lâche, le client fait défiler les fiches Google. Il garde la vôtre ?",
    premier_commentaire="Une photo qui rassure en hiver. Une chaudière posée proprement, raccords alignés et chaufferie rangée, prise à hauteur d'yeux.",
    tiktok_title="Chauffagiste à Vannes, une chaudière lâche. Le client garde votre fiche Google ?",
    youtube_title="Chauffagiste, une chaudière lâche, le client fait défiler les fiches Google. Il garde la vôtre ?",
    textes={
        'tiktok': "Chauffagiste à Vannes, quand une chaudière lâche, le client fait défiler les fiches Google. Il garde la vôtre ?\nIl passe celles qui semblent oubliées, et garde celle qui montre des chantiers récents.\n\n#FicheGoogle #Chauffagiste #Vannes\n\n" + ABO,
        'instagram': "Chauffagiste à Vannes, quand une chaudière lâche, le client fait défiler les fiches Google. Il garde la vôtre ?\n\nIl a froid, et il est pressé. Sur Google Maps, il voit des fiches Google de chauffagistes, avec la note, les photos et le bouton Appeler. Il les passe une à une, comme des cartes.\n\nUne fiche Google sans photo récente, il la passe. Une fiche Google qui montre une chaudière posée cette semaine, il s'arrête et appelle.\n\nQue garde-t-on, selon vous, en faisant défiler les fiches Google ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Chauffagiste #Chauffage #Vannes #ReferencementLocal",
        'youtube': "Chauffagiste à Vannes, une chaudière lâche, le client fait défiler les fiches Google. Il garde la vôtre ?\n\nLa fiche Google, c'est ce que voit un client quand il cherche « chauffagiste » sur Google Maps, avec les photos, les avis et le téléphone. En hiver, il choisit vite.\n\nProenligne publie une photo de vos installations le lundi, une publication le jeudi, et répond à chaque avis.\n\nQuelle installation de cet hiver aimeriez-vous montrer sur votre fiche Google ?\n\n#FicheGoogle #Chauffagiste #Vannes",
        'facebook': "Chauffagiste à Vannes, quand une chaudière lâche, le client fait défiler les fiches Google. Il garde la vôtre ?\n\nAvant d'appeler un chauffagiste, on ouvre sa fiche Google sur Google Maps, avec la note, les photos et les avis. En plein hiver, on ne s'attarde pas.\n\nDes photos récentes et des avis qui ont une réponse font la différence. Le client garde la fiche Google qui montre une entreprise au travail.\n\nVotre fiche Google montre-t-elle vos chantiers de cet hiver ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Chauffagiste #Chauffage #Vannes #ReferencementLocal",
    })

# ───────────────────────── DIMANCHE 13 ─────────────────────────
add(D, '13:00', intention='utile', metier='serrurier', angle='peur-de-perdre', format='question', ton='contre-intuitif', symptome='aucune-publication',
    slug='serrurier-quiz-publication',
    accroche="Pour un serrurier, la publication la plus utile sur sa fiche Google ne parle pas d'urgence. Petit quiz du dimanche.",
    premier_commentaire="Une idée concrète. Une photo de serrure multipoints posée sur une porte d'entrée, avec deux phrases sur ce qu'elle change pour la sécurité du logement.",
    visuel={'gabarit': 'question', 'surtitre': 'Serruriers, le petit quiz du dimanche', 'titre': 'Quelle publication rassure le plus sur votre fiche Google ?',
            'mot': 'rassure le plus',
            'reponses': ['A. Une promotion sur les clés', 'B. Une serrure posée cette semaine', 'C. Un rappel de vos horaires'],
            'cta': 'question', 'question': 'Votre réponse, A, B ou C ?',
            'slides': [
                {'type': 'point', 'numero': 'B', 'titre': 'La bonne réponse est la B', 'texte': "Une serrure posée cette semaine montre votre vrai travail, et qu'il est récent."},
                {'type': 'point', 'numero': '2', 'titre': 'La promotion inquiète', 'texte': "En serrurerie, une remise trop belle fait souvent penser aux arnaques. Le client se méfie."},
                {'type': 'point', 'numero': '3', 'titre': 'Les horaires ont leur place', 'texte': "Ils sont utiles, mais ils ne montrent rien de votre savoir-faire."},
                {'type': 'fin', 'titre': 'À vous de jouer', 'texte': "Quel chantier de cette semaine allez-vous montrer sur votre fiche Google ?"}]},
    textes={
        'instagram': "Pour un serrurier, la publication la plus utile sur sa fiche Google ne parle pas d'urgence. Petit quiz du dimanche.\n\nVotre fiche Google, c'est l'encadré qui vous présente sur Google Maps, avec la note, les avis, les photos et des publications. Un client méfiant la lit avant de vous confier sa porte.\n\nA. Une promotion sur les clés.\nB. Une serrure posée cette semaine.\nC. Un rappel de vos horaires.\n\nLaquelle rassure le plus ? Réponse dans le carrousel. Et vous, A, B ou C ?\n\n#FicheGoogle #Serrurier #Serrurerie #ReferencementLocal #GoogleBusinessProfile",
    })

add(D, '19:00', intention='utile', metier='plombier', angle='peur-de-perdre', format='fiche', ton='replique', symptome='concurrent-plus-riche',
    slug='plombier-duel-saint-brieuc',
    accroche="« Lui, il répond à tous ses avis. » Plombier à Saint-Brieuc, la fiche Google d'en face bouge, et la vôtre ?",
    premier_commentaire="Une réponse à un avis n'a pas besoin d'être longue. « Merci pour votre confiance, bonne fin d'hiver avec votre nouveau chauffe-eau. » suffit.",
    tiktok_title="Plombier à Saint-Brieuc, la fiche Google d'en face bouge, et la vôtre ?",
    youtube_title="Plombier, la fiche Google de votre concurrent bouge, et la vôtre ?",
    textes={
        'tiktok': "« Lui, il répond à tous ses avis. » Plombier à Saint-Brieuc, la fiche Google d'en face bouge, et la vôtre ?\nMême quartier, même métier. Le client appelle celui qui a l'air présent.\n\n#FicheGoogle #Plombier #SaintBrieuc\n\n" + ABO2,
        'instagram': "« Lui, il répond à tous ses avis. » Plombier à Saint-Brieuc, la fiche Google d'en face bouge, et la vôtre ?\n\nLe client compare deux plombiers sur Google Maps. Deux fiches Google, deux notes proches. Chez l'un, des photos de la semaine et une réponse sous chaque avis. Chez l'autre, rien de neuf depuis longtemps.\n\nIl ne sait pas lequel travaille le mieux. Il appelle celui qui a l'air présent.\n\nRépondez-vous à tous vos avis, même aux plus courts ?\n\n30 jours offerts, lien en bio.\n\n#FicheGoogle #Plombier #Plomberie #SaintBrieuc #ReferencementLocal",
        'youtube': "Plombier à Saint-Brieuc, la fiche Google de votre concurrent bouge, et la vôtre ?\n\nVotre fiche Google, c'est ce qui s'affiche quand un client cherche « plombier » sur Google ou Google Maps, avec vos photos, vos avis et vos horaires. Il la compare à celle du voisin.\n\nProenligne publie une photo le lundi, une publication le jeudi, et répond à chaque avis.\n\nQu'est-ce qui vous ferait choisir un plombier plutôt qu'un autre sur Google Maps ?\n\n#FicheGoogle #Plombier #SaintBrieuc",
        'facebook': "« Lui, il répond à tous ses avis. » Plombier à Saint-Brieuc, la fiche Google d'en face bouge, et la vôtre ?\n\nSur Google Maps, deux plombiers du même quartier. L'une des fiches Google montre des chantiers récents et répond à chaque avis. L'autre semble endormie.\n\nLe client ne connaît ni l'un ni l'autre. Il appelle celui qui donne des nouvelles.\n\nQuand avez-vous répondu à un avis sur votre fiche Google pour la dernière fois ?\n\nEssayez Proenligne gratuitement, 30 jours offerts.\n\n#FicheGoogle #Plombier #Plomberie #SaintBrieuc #ReferencementLocal",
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
P1 = json.load(open(os.path.join(ICI, '_props_2026-12-07_p1.json'), encoding='utf-8'))
T(L, '13:00', 'accroche', P1['ec4b262'])
T(L, '13:00', 'textes.instagram', P1['ea06857'])
T(L, '13:00', 'visuel.surtitre', P1['ea8e298'])
T(L, '13:00', 'visuel.slides.0.titre', P1['e1bc9ad'])
T(L, '13:00', 'visuel.slides.1.titre', P1['ebaab95'])
T(L, '19:00', 'youtube_title', P1['e4c55ee'])
T(L, '19:00', 'tiktok_title', P1['edccdfa'])
T(L, '19:00', 'textes.tiktok', P1['e975dfe'])
T(L, '19:00', 'textes.youtube', P1['e8b3b01'])
T(M, '13:00', 'premier_commentaire', P1['edb5edb'])
T(M, '13:00', 'textes.instagram', P1['ea698e9'])
T(M, '13:00', 'textes.linkedin', P1['e5cb3a8'])
T(M, '13:00', 'visuel.titre', P1['e5b2280'])
T(M, '13:00', 'visuel.slides.0.titre', P1['e139973'])
T(M, '13:00', 'visuel.slides.0.texte', P1['e657ce9'])
T(M, '13:00', 'visuel.slides.1.titre', P1['e040eee'])
T(M, '13:00', 'visuel.slides.1.texte', P1['e808618'])
T(M, '19:00', 'premier_commentaire', P1['ec84ae8'])
T(M, '19:00', 'youtube_title', P1['e711328'])
T(M, '19:00', 'textes.tiktok', P1['e7a597b'])
T(M, '19:00', 'textes.youtube', P1['e0fc04e'])
T(M, '19:00', 'textes.facebook', P1['eb36851'])
T(ME, '13:00', 'visuel.slides.1.texte', P1['e982871'])
T(ME, '13:00', 'visuel.slides.2.texte', P1['eff8363'])
T(ME, '19:00', 'premier_commentaire', P1['ef1b4a0'])
T(ME, '19:00', 'textes.instagram', P1['e061345'])
T(J, '12:30', 'textes.tiktok', P1['e631e02'])
T(J, '19:00', 'textes.youtube', P1['e652794'])
T(V, '13:00', 'accroche', P1['e3c809a'])
T(V, '13:00', 'textes.instagram', P1['ef83b19'])
T(V, '13:00', 'visuel.titre', P1['e8de2b4'])
T(V, '19:00', 'tiktok_title', P1['ed78b84'])
T(S, '12:30', 'textes.tiktok', P1['e40b2eb'])
T(S, '13:00', 'premier_commentaire', P1['e549d3c'])
T(S, '13:00', 'visuel.slides.0.titre', P1['e69d5f4'])
T(S, '13:00', 'visuel.slides.1.titre', P1['eda1aa6'])
T(S, '13:00', 'visuel.slides.2.titre', P1['e138dce'])
T(S, '19:00', 'premier_commentaire', P1['ed65993'])
T(D, '13:00', 'premier_commentaire', P1['e9a15f9'])
T(D, '19:00', 'premier_commentaire', P1['ee8577e'])
_c = next(c for c in C if c['date'] == S and c['creneau_nominal'] == '12:30')
_old = _c['accroche']
_c['accroche'] = "Coiffeuse à Toulouse, votre fiche Google vous prend vos soirées ?"
_c['tiktok_title'] = "Coiffeuse à Toulouse, votre fiche Google vous prend vos soirées ?"
_c['textes']['tiktok'] = _c['textes']['tiktok'].replace(_old, _c['accroche'])
T(L, '19:00', 'tiktok_title', "Paysagiste à Brest, un client cherche sur Google. Voit-il votre fiche Google ?")
T(M, '13:00', 'premier_commentaire', "Une précision utile. Avant de photographier un chantier, demandez l'accord du propriétaire et évitez de montrer son adresse ou son visage.")
# ───────── Corrections après la relecture, passe 2 ─────────
P2 = json.load(open(os.path.join(ICI, '_props_2026-12-07_p2.json'), encoding='utf-8'))
T(S, '19:00', 'premier_commentaire', P2['ed65993'])
# Longueurs et mot mis en avant imposés par outils/visuel.py (relus à nouveau)
T(M, '13:00', 'visuel.slides.1.titre', "Après, elle publie chaque jeudi")
T(V, '13:00', 'visuel.mot', "annonce ses bûches")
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

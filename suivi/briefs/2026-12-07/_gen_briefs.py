# Briefs vidéo de la semaine du 2026-12-07 (tirage suivi/plan/2026-12-07-videos.json ; Le Mans → Brest, électricien → garagiste le mercredi)
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
B = [
 dict(slug='paysagiste-classement-brest', moteur='plan-sequence', angle='Plus de clients', metier='paysagiste', ville='Brest', ambiance=2, entreprise='', lieu='',
      accroches=["On vous voit sur *Google* ?", "Vous sortez sur *Google* ?"],
      accroches_dites=["Paysagiste à Brest, votre fiche Google sort à quelle place ?", "Paysagiste à Brest, pendant que vous taillez une haie, un client trouve votre fiche Google ?"],
      voix=[{'scene': 'Probleme', 'texte': "Le client appelle souvent les premiers de la liste."},
            {'scene': 'Bascule', 'texte': "Pro en ligne fait vivre votre fiche Google."},
            {'scene': 'Bascule', 'texte': "Et vos jardins se voient, même quand vous taillez.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, le lien est en bio."}],
      offre_ligne="Vos jardins *se montrent.*"),
 dict(slug='serrurier-appels-lyon', moteur='cinetique', angle="Plus d'appels", metier='serrurier', ville='Lyon', ambiance=0, valeur='1',
      accroches=["Serrurier à Lyon, un appel via votre *fiche Google* ?", "Serrurier à Lyon, un seul appel ? Voyez votre *fiche Google*."],
      voix=[{'scene': 'Probleme', 'texte': "En urgence, on lit d'abord les avis."},
            {'scene': 'Bascule', 'texte': "Pro en ligne répond à chacun, calmement."},
            {'scene': 'Bascule', 'texte': "Et le client bloqué dehors est rassuré avant d'appeler.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Lien en bio, trente jours offerts pour essayer."}],
      offre_ligne="Des avis qui *inspirent confiance.*"),
 dict(slug='garagiste-swipe-concurrent-lille', moteur='swipe', angle='Face au concurrent', metier='garagiste', ville='Lille', ambiance=1, entreprise='',
      accroches=["Garagiste à Lille, à note égale, on garde quelle fiche Google ?",
                 "Garagiste à Lille, le garage d'en face montre son atelier sur sa fiche Google. Et vous ?"],
      voix=[{'scene': 'Probleme', 'texte': "Le garage d'en face montre son atelier."},
            {'scene': 'Bascule', 'texte': "Pro en ligne montre votre atelier chaque lundi."},
            {'scene': 'Bascule', 'texte': "Et cette fois, c'est vous qu'on garde.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, voyez le lien en bio."}],
      offre_ligne="Votre atelier, *enfin visible.*"),
 dict(slug='coiffeuse-semaine-toulouse', moteur='plan-sequence', angle='Du temps libre', metier='coiffeuse', ville='Toulouse', ambiance=2, entreprise='', lieu='',
      accroches=["Coiffeuse à Toulouse, encore sur votre *fiche Google* à 23 h ?", "Coiffeuse à Toulouse, *Google* vous prend vos soirées ?"],
      voix=[{'scene': 'Probleme', 'texte': "Un avis, une photo, et la soirée file."},
            {'scene': 'Bascule', 'texte': "Pro en ligne s'en occupe à votre place."},
            {'scene': 'Bascule', 'texte': "Le salon fermé, votre soirée vous appartient.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Le lien est en bio, trente jours offerts."}],
      offre_ligne="Le salon fermé, *la tête libre.*"),
 dict(slug='macon-appels-lorient', moteur='cinetique', angle="Plus d'appels", metier='maçon', ville='Lorient', ambiance=0, valeur='2',
      accroches=["Maçon à Lorient, votre *fiche Google* fait-elle appeler ?", "Maçon à Lorient, votre *fiche Google* montre vos murs ?"],
      voix=[{'scene': 'Probleme', 'texte': "Pendant votre chantier, un client compare les fiches Google."},
            {'scene': 'Bascule', 'texte': "Pro en ligne publie vos chantiers chaque lundi."},
            {'scene': 'Bascule', 'texte': "Et le client s'arrête sur vos murs.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Pour essayer, trente jours offerts, lien en bio."}],
      offre_ligne="Vos chantiers, *bien en vue.*"),
 dict(slug='chauffagiste-swipe-clients-vannes', moteur='swipe', angle='Plus de clients', metier='chauffagiste', ville='Vannes', ambiance=1, entreprise='',
      accroches=["Chauffagiste à Vannes, une chaudière lâche. Le client garde votre fiche Google ?",
                 "Chauffagiste à Vannes, votre fiche Google donne envie d'appeler ?"],
      voix=[{'scene': 'Probleme', 'texte': "Une fiche Google endormie, on la passe."},
            {'scene': 'Bascule', 'texte': "Pro en ligne montre vos chaudières posées."},
            {'scene': 'Bascule', 'texte': "Et cette fois, on s'arrête chez vous.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, lien en bio."}],
      offre_ligne="Cet hiver, *on vous garde.*"),
 dict(slug='plombier-duel-saint-brieuc', moteur='plan-sequence', angle='Face au concurrent', metier='plombier', ville='Saint-Brieuc', ambiance=2, entreprise='', lieu='',
      accroches=["Plombier à Saint-Brieuc, votre concurrent bouge sur *Google*.", "Plombier à Saint-Brieuc, vos avis *Google* ont une réponse ?"],
      voix=[{'scene': 'Probleme', 'texte': "Chez lui, une réponse sous chaque avis."},
            {'scene': 'Bascule', 'texte': "Pro en ligne réveille votre fiche Google, chaque semaine."},
            {'scene': 'Bascule', 'texte': "Et le client vous choisit, vous.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Essayez gratuitement, trente jours offerts, lien en bio."}],
      offre_ligne="Votre *fiche Google* répond présent."),
]
for b in B:
    b.setdefault('musique', True)
    p = os.path.join(ICI, b['slug'] + '.json')
    if os.path.exists(p):
        b['audio_src'] = json.load(open(p, encoding='utf-8')).get('audio_src', {})
    json.dump(b, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B), 'briefs')

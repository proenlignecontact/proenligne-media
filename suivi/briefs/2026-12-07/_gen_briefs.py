# Briefs vidéo de la semaine du 2026-12-07 (tirage suivi/plan/2026-12-07-videos.json ; Le Mans → Brest, électricien → garagiste le mercredi)
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
B = [
 dict(slug='paysagiste-classement-brest', moteur='plan-sequence', angle='Plus de clients', metier='paysagiste', ville='Brest', ambiance=2, entreprise='', lieu='',
      accroches=["*Google* vous montre où ?", "Votre *fiche Google*, où ?"],
      accroches_dites=["Paysagiste à Brest, Google vous montre à quelle place ?", "Paysagiste à Brest, pendant la taille, on trouve votre fiche Google ?"],
      voix=[{'scene': 'Probleme', 'texte': "On appelle souvent l'un des premiers."},
            {'scene': 'Bascule', 'texte': "Pro en ligne fait vivre votre fiche Google."},
            {'scene': 'Bascule', 'texte': "Et vos jardins se voient, même pendant la taille.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, le lien est en bio."}],
      offre_ligne="Vos jardins *se montrent.*"),
 dict(slug='serrurier-appels-lyon', moteur='cinetique', angle="Plus d'appels", metier='serrurier', ville='Lyon', ambiance=0, valeur='1',
      accroches=["Serrurier à Lyon, un seul appel via *Google* ?", "Serrurier à Lyon, vos réponses rassurent sur *Google* ?"],
      voix=[{'scene': 'Probleme', 'texte': "En urgence, on lit d'abord les avis."},
            {'scene': 'Bascule', 'texte': "Pro en ligne répond à chacun, calmement."},
            {'scene': 'Bascule', 'texte': "Et le client bloqué dehors, c'est vous qu'il appelle.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Lien en bio, trente jours offerts pour essayer."}],
      offre_ligne="Des avis qui *inspirent confiance.*"),
 dict(slug='garagiste-swipe-concurrent-lille', moteur='swipe', angle='Face au concurrent', metier='garagiste', ville='Lille', ambiance=1, entreprise='',
      accroches=["Garagiste à Lille, à note égale, on garde quelle fiche Google ?",
                 "Garagiste à Lille, l'autre fiche Google montre son atelier. Et vous ?"],
      voix=[{'scene': 'Probleme', 'texte': "La sienne montre l'atelier, pas la vôtre."},
            {'scene': 'Bascule', 'texte': "Pro en ligne montre votre atelier chaque lundi."},
            {'scene': 'Bascule', 'texte': "Et cette fois, c'est vous qu'on garde.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, voyez le lien en bio."}],
      offre_ligne="Votre atelier, *enfin visible.*"),
 dict(slug='coiffeuse-semaine-toulouse', moteur='plan-sequence', angle='Du temps libre', metier='coiffeuse', ville='Toulouse', ambiance=2, entreprise='', lieu='',
      accroches=["Coiffeuse à Toulouse, encore sur *Google* à 23 h ?", "Coiffeuse à Toulouse, votre *fiche Google* vous attend ?"],
      voix=[{'scene': 'Probleme', 'texte': "Un avis, une photo, et la soirée file."},
            {'scene': 'Bascule', 'texte': "Pro en ligne s'en occupe en journée."},
            {'scene': 'Bascule', 'texte': "Le salon fermé, votre soirée vous appartient.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Le lien est en bio, trente jours offerts."}],
      offre_ligne="Le salon fermé, *la tête libre.*"),
 dict(slug='macon-appels-lorient', moteur='cinetique', angle="Plus d'appels", metier='maçon', ville='Lorient', ambiance=0, valeur='0',
      accroches=["Maçon à Lorient, on passe votre *fiche Google* ?", "Maçon à Lorient, votre *fiche Google* montre vos murs ?"],
      voix=[{'scene': 'Probleme', 'texte': "Pendant votre chantier, on compare les fiches Google."},
            {'scene': 'Bascule', 'texte': "Pro en ligne publie vos chantiers chaque lundi."},
            {'scene': 'Bascule', 'texte': "Et le client s'arrête sur vos murs.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Pour essayer, trente jours offerts, lien en bio."}],
      offre_ligne="Vos chantiers, *bien en vue.*"),
 dict(slug='chauffagiste-swipe-clients-vannes', moteur='swipe', angle='Plus de clients', metier='chauffagiste', ville='Vannes', ambiance=1, entreprise='',
      accroches=["Chauffagiste à Vannes, une chaudière lâche. On garde votre fiche Google ?",
                 "Chauffagiste à Vannes, votre fiche Google donne envie d'appeler ?"],
      voix=[{'scene': 'Probleme', 'texte': "Une fiche Google endormie, on la passe."},
            {'scene': 'Bascule', 'texte': "Pro en ligne montre vos chaudières posées."},
            {'scene': 'Bascule', 'texte': "Et cette fois, on s'arrête chez vous.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, lien en bio."}],
      offre_ligne="Cet hiver, *on vous garde.*"),
 dict(slug='plombier-duel-saint-brieuc', moteur='plan-sequence', angle='Face au concurrent', metier='plombier', ville='Saint-Brieuc', ambiance=2, entreprise='', lieu='',
      accroches=["Plombier à Saint-Brieuc, sa *fiche Google* bouge, et vous ?", "Plombier à Saint-Brieuc, lui répond sur *Google*."],
      voix=[{'scene': 'Probleme', 'texte': "Chez lui, une réponse sous chaque avis."},
            {'scene': 'Bascule', 'texte': "Pro en ligne réveille la vôtre, chaque semaine."},
            {'scene': 'Bascule', 'texte': "Et le client vous choisit, vous.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Essayez gratuitement, trente jours, lien en bio."}],
      offre_ligne="Votre *fiche Google* répond présent."),
]
for b in B:
    b.setdefault('musique', True)
    p = os.path.join(ICI, b['slug'] + '.json')
    if os.path.exists(p):
        b['audio_src'] = json.load(open(p, encoding='utf-8')).get('audio_src', {})
    json.dump(b, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B), 'briefs')

# Briefs vidéo de la semaine du 2026-12-14 (tirage suivi/plan/2026-12-14-videos.json ; Le Mans → Brest le lundi)
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
B = [
 dict(slug='electricien-concurrent-brest', moteur='cinetique', angle='Face au concurrent', metier='électricien', ville='Brest', ambiance=2, valeur='Votre voisin',
      accroches=["Électricien à Brest, le voisin a une *fiche Google* vivante.", "Électricien à Brest, votre voisin a des photos sur *Google*."],
      voix=[{'scene': 'Probleme', 'texte': "Même note, mais lui montre ses chantiers."},
            {'scene': 'Bascule', 'texte': "Avec Pro en ligne, votre fiche Google vit aussi."},
            {'scene': 'Bascule', 'texte': "Et ce matin, le client voit vos chantiers.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, le lien est en bio."}],
      offre_ligne="Vos chantiers, *sous les yeux.*"),
 dict(slug='estheticienne-swipe-soirees-bordeaux', moteur='swipe', angle='Du temps libre', metier='esthéticienne', ville='Bordeaux', ambiance=0, entreprise='',
      accroches=["Esthéticienne à Bordeaux, vos soirées passent sur votre fiche Google ?",
                 "Esthéticienne à Bordeaux, votre fiche Google vous attend après le dernier soin ?"],
      voix=[{'scene': 'Probleme', 'texte': "Chaque soir, vous gérez les avis et les photos."},
            {'scene': 'Bascule', 'texte': "Pro en ligne s'en charge pendant que vous travaillez."},
            {'scene': 'Bascule', 'texte': "Et votre soirée redevient la vôtre.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Le lien est en bio, trente jours offerts."}],
      offre_ligne="Vos soirées, *rien qu'à vous.*"),
 dict(slug='autoecole-classement-tours', moteur='plan-sequence', angle='Plus de clients', metier='auto-école', ville='Tours', ambiance=1, entreprise='', lieu='',
      accroches=["Votre place sur *Google* ?", "Vous êtes où, sur *Google* ?"],
      accroches_dites=["Auto-école à Tours, un futur élève trouve votre fiche Google ?", "Auto-école à Tours, à quelle place un élève voit votre fiche Google ?"],
      voix=[{'scene': 'Probleme', 'texte': "Il regarde les premières fiches Google, rarement plus bas."},
            {'scene': 'Bascule', 'texte': "Pro en ligne fait vivre votre fiche Google chaque semaine."},
            {'scene': 'Bascule', 'texte': "Et les familles du coin voient une fiche Google vivante.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts pour essayer, lien en bio."}],
      offre_ligne="Les familles *vous trouvent.*"),
 dict(slug='boulangerie-concurrent-quimper', moteur='cinetique', angle='Face au concurrent', metier='boulangerie', ville='Quimper', ambiance=2, valeur="Celle d'en face",
      accroches=["Boulangerie à Quimper, sa vitrine de Noël est sur *Google*.", "Boulangerie à Quimper, l'autre est sur *Google*. Et vous ?"],
      voix=[{'scene': 'Probleme', 'texte': "En face, la vitrine est déjà sur Google."},
            {'scene': 'Bascule', 'texte': "Pro en ligne montre votre boutique chaque lundi."},
            {'scene': 'Bascule', 'texte': "Et votre vitrine de Noël se voit aussi.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, voyez le lien en bio."}],
      offre_ligne="Votre vitrine, *aussi sur Google.*"),
 dict(slug='garagiste-swipe-appels-nantes', moteur='swipe', angle="Plus d'appels", metier='garagiste', ville='Nantes', ambiance=0, entreprise='',
      accroches=["Garagiste à Nantes, on clique sur votre fiche Google ?",
                 "Garagiste à Nantes, votre fiche Google donne envie d'appuyer sur Appeler ?"],
      voix=[{'scene': 'Probleme', 'texte': "Une fiche Google sans photo récente, on la passe."},
            {'scene': 'Bascule', 'texte': "Pro en ligne publie votre atelier chaque semaine."},
            {'scene': 'Bascule', 'texte': "Et là, le pouce s'arrête sur vous.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, lien dans la bio."}],
      offre_ligne="Le pouce *s'arrête chez vous.*"),
 dict(slug='paysagiste-semaine-rennes', moteur='plan-sequence', angle='Du temps libre', metier='paysagiste', ville='Rennes', ambiance=1, entreprise='', lieu='',
      accroches=["Paysagiste à Rennes, le soir, la *fiche Google* vous attend ?", "Paysagiste à Rennes, vos soirées passent sur *Google* ?"],
      voix=[{'scene': 'Probleme', 'texte': "Un devis, un avis, et la soirée passe."},
            {'scene': 'Bascule', 'texte': "Pro en ligne s'occupe de votre fiche Google."},
            {'scene': 'Bascule', 'texte': "Le soir, vous rangez les outils, c'est tout.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Trente jours offerts, lien en bio."}],
      offre_ligne="Le soir, *les outils rangés.*"),
 dict(slug='coiffeuse-appels-montpellier', moteur='cinetique', angle="Plus d'appels", metier='coiffeuse', ville='Montpellier', ambiance=2, valeur='1',
      accroches=["Coiffeuse à Montpellier, on vous appelle grâce à *Google* ?", "Coiffeuse à Montpellier, vos coupes se voient sur *Google* ?"],
      voix=[{'scene': 'Probleme', 'texte': "Avant d'appeler, on regarde vos coupes."},
            {'scene': 'Bascule', 'texte': "Pro en ligne montre votre travail chaque lundi."},
            {'scene': 'Bascule', 'texte': "Et le téléphone du salon se remet à sonner.", 'ancre': 3.0},
            {'scene': 'Offre', 'texte': "Pour vous lancer, trente jours offerts, lien en bio."}],
      offre_ligne="Vos coupes *font appeler.*"),
]
for b in B:
    b.setdefault('musique', True)
    p = os.path.join(ICI, b['slug'] + '.json')
    if os.path.exists(p):
        b['audio_src'] = json.load(open(p, encoding='utf-8')).get('audio_src', {})
    json.dump(b, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B), 'briefs')

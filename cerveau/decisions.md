# Journal des décisions

Chaque lot hebdomadaire ajoute ici ses décisions, avec le chiffre qui les justifie.

## 2026-10-31 — Mise en place

- Grille : 06:30 texte (X + Facebook), 13:00 visuel (Instagram + Facebook), 19:00 vidéo (TikTok + Instagram + YouTube).
- Règle n°1 : toujours écrire « fiche Google » et expliquer ce que c'est. Le public ne comprend pas « la fiche » seul.
- TikTok en DIRECT_POST pour les nouveaux posts (le mode UPLOAD ne publie pas).
- Pas encore de statistiques : rotation équilibrée des métiers, formats et offres.

## 2026-10-31 — Offre

- Appel à l'action unique : « Essayez gratuitement », sans aucun prix (demande de l'équipe). Plus de 14,99 €, d'offre annuelle ni de « centimes par jour ».
- Vidéos : le skill est utilisé via une copie adaptée (`outils/adapter-skill.py`) dont la scène Offre affiche « Essayez gratuitement · Sans engagement » et dont les contrôles refusent tout montant.
- Pour l'analyse : les 4 productions de reprise affichaient encore un prix ; à garder en tête en comparant avec les suivantes.

## 2026-10-31 — Lot de la semaine du 2 au 8 novembre

- **Pas de pondération 70/30** : 0 publication mesurée (analyse du 31/10 : 19 publications non mesurées ou trop récentes ; seuil = 5 par valeur). Rotation équilibrée.
- **Angles rééquilibrés** (exploration) : les 4 productions passées étaient toutes « peur-de-perdre ». Cette semaine : peur-de-perdre 9, gain-de-temps 7, preuve 5 sur 21 créneaux.
- **Les 11 métiers** sont couverts (électricien en texte seulement, déjà en vidéo le 31/10) ; vidéos sur 7 métiers jamais traités en vidéo (chauffagiste, garage, auto-école, coiffeur, serrurier, esthéticienne, maçon) pour ne pas répéter plombier/électricien.
- **Formats vidéo** : 3 « fiche », 2 « avis », 1 « recherche », 1 « journée », tirés par le skill (aucun « libre » cette semaine, pour comparer avec les 3 « libre » passés).
- **« mois » banni des textes publiés** : la preuve s'écrit « en un semestre » dans les textes (la vidéo et les visuels gardent « 6 mois », chiffre autorisé).
- **Comptes** (relevé du 31/10) : TikTok 87 vues compte, 0 abonné ; Facebook 40 vues de médias, 5 impressions ; YouTube 1 like. Trop faible pour orienter les plateformes.
- **Postiz** : les pièces jointes sont refusées (« URL must contain the domain: uploads.postiz.com »). Seuls les textes de 06:30 sont programmés ; les visuels et vidéos attendent dans `suivi/a-programmer/2026-11-02.json`.
- **Résolu le 31/10 à 21h45** : le refus venait du connecteur Postiz officiel (bug #2278). Programmation via le connecteur personnalisé « postiz » (outils `mcp__postiz__*`) ; les 35 posts avec médias sont programmés et la tâche hebdomadaire a été recréée avec ce connecteur.

## 2026-10-31 — Corrections après audit

- **Anti-doublon** : verrou `suivi/verrou-<lundi>.json` posé au début de chaque exécution (une seconde exécution simultanée s'arrête) ; fiches écrites par `cerveau/fiche.py`, qui complète une fiche existante au lieu d'en créer une seconde.
- **Contrôle avant programmation** : `cerveau/verifier.py` sur le plan (règles, vocabulaire, rotation, ressemblance des accroches à 40 %). Motif : les 3 posts « preuve » de la semaine du 2/11 partageaient 57 à 67 % de leurs mots.
- **Analyse** : portée en secours quand il n'y a pas de vues ; verdicts normalisés par canal ; section « Comptes » pour piloter X et Facebook texte ; exploration 50 / 50 tant que moins de 30 publications mesurées.
- **Heure UTC calculée** par `outils/heure_utc.py` (plus de décalage écrit en dur dans le prompt).
- **Tâche de secours** le dimanche à 16h04 : même consigne ; ne fait que les stats si la semaine est déjà pleine.
- **Anciens posts à prix** (1/11 19:00 et 2/11 09:00–09:20) supprimés : 14,99 €/mois, pas de « fiche Google » en accroche, TikTok en UPLOAD, et 4 publications Facebook le lundi.

## 2026-11-01 — Exécution de secours (dimanche 16 h) : semaine du 2/11 déjà pleine

- **Aucune programmation** : les 49 posts de la grille (7 × (2 + 2 + 3)) sont en file dans Postiz, tous en QUEUE, aux bonnes heures UTC (05:30 / 12:00 / 18:00). Rien à ajouter, rien modifié.
- **Pas de pondération 70 / 30** : 1 publication mesurée (seuil 30 pour sortir de l'exploration 50 / 50 ; seuil 5 par valeur) ; 57 trop récentes. Le plan de la semaine, déjà programmé le 31/10, n'est pas touché.
- **Premier signal TikTok** (relevé du 1/11, non encore « mesuré » car < 48 h) : la vidéo électricien du 31/10 19:00 en DIRECT_POST affiche 774 vues et 1 like en moins de 24 h, contre 2 vues sur Instagram, 1 sur YouTube et 0 sur Facebook pour la même production. Le mode DIRECT_POST publie bien (le post du 28/10 en UPLOAD n'a toujours pas d'identifiant TikTok). À confirmer avec les 7 vidéos de la semaine avant toute décision sur les canaux.
- **Comptes** : TikTok 861 vues de compte (+774), 0 abonné ; Facebook 5 impressions, 40 vues de médias (inchangé) ; YouTube 1 like. Toujours trop faible pour piloter X et Facebook texte.

## 2026-11-01 — Ajout de la page LinkedIn Proenligne

- **Où** : créneau 13:00 (visuel), **du lundi au vendredi seulement** → 5 posts LinkedIn par semaine, 54 posts au total.
- **Pourquoi ce créneau** : la mi-journée en semaine est l'une des meilleures plages LinkedIn ; l'engagement chute après 17h et le week-end (sources : guides 2026 AdCreate, Publer). 5 posts par semaine est la fréquence optimale indiquée pour une page de PME (minimum 3, maximum utile 1 par jour). 06:30 et 19:00 écartés.
- **Contenu** : même visuel que Instagram/Facebook, texte réécrit pour des gérants d'entreprise (ton pro, accroche « fiche Google » dans les ~200 premiers caractères visibles avant « voir plus », 700–1 300 caractères, ≤ 5 hashtags, pas de lien externe, ≤ 3 ✅). Contrôlé par `cerveau/verifier.py`.
- **Semaine du 2/11** : 5 posts LinkedIn ajoutés à la main sur les créneaux de 13:00 du lundi au vendredi (visuels existants), fiches complétées.
- **Stats** : la page LinkedIn est dans le relevé de l'API depuis le 01/11 16h30 (compte : vues de page, clics, partages, engagement, commentaires, abonnés). Stats par post attendues dès les premières publications.

## 2026-11-01 — Contenu à engagement (mise en place « viralité »)

- **Mix éditorial 70 / 20 / 10** (utile / preuve / offre) : au moins 13 créneaux utiles sur 21, au plus 3 posts offre ; les 3 ✅ et « Essayez Proenligne gratuitement » réservés aux posts offre. Motif : tous les posts de la semaine du 2/11 étaient des posts d'offre (21/21), ce qui limite partages et commentaires.
- **Grille portée à 61 posts** : Facebook reçoit la vidéo verticale à 19:00 (Reels), le créneau 13:00 devient un carrousel (3–5 slides, `outils/visuel.py --carrousel`), LinkedIn page du lundi au vendredi.
- **Premier commentaire** systématique (question ou précision, ≤ 300 caractères) ; **heures variées** ± 45 min par `outils/heure_utc.py --varier` ; **A/B TikTok** : 2 vidéos par semaine (mardi, jeudi) avec variante B en TikTok seul à 12:30 deux jours plus tard, dimension `ab` dans l'analyse.
- **Engagement pondéré** dans `cerveau/analyse.py` : likes × 1, enregistrements × 1,5, commentaires × 2, partages × 3 ; nouvelles dimensions `intention`, `jour_semaine`, `heure_paris`, `ab`.
- **Amplification** : `cerveau/amplifier.py` (tâche quotidienne 08:23) inscrit dans `suivi/amplifier.json` toute publication ≥ 2 × la médiane de son canal (≥ 5 posts mesurés sur 14 jours) ; la tâche hebdo doit reprendre ces sujets.
- **3 ambiances sonores** (`PUB_AMBIANCE=0|1|2`) en alternance, jamais la même deux jours de suite.
- **Vérificateur étendu** : mix, premier commentaire, rotation des formats texte et des gabarits visuels, ton ≤ 5 par semaine, ressemblance des accroches contre toutes les fiches, entrées A/B acceptées.
- **Semaine du 2/11 corrigée** : 7 posts YouTube recréés en vertical (Shorts) avec premier commentaire ; 7 Reels Facebook ajoutés à 19:00.
- **Non retenu** (choix de Maxime) : séries récurrentes avec un personnage fictif ; LinkedIn depuis un profil personnel. **Impossible via Postiz** : réponse aux commentaires, sons tendance TikTok (compte Business requis).

## 2026-11-01 17 h — Semaine du 2/11 remise à zéro pour tester le nouveau pipeline

- Les 61 posts programmés à la main (31/10 et 1/11) ont été supprimés de Postiz ; fiches, plan, médias et rapport de la semaine retirés du dépôt (jamais publiés, donc sans valeur statistique).
- La tâche hebdomadaire est déclenchée manuellement pour produire la semaine entière selon la nouvelle consigne (mix 70/20/10, carrousels, premiers commentaires, A/B, heures variées). Objectif : contrôler la conformité des posts générés sans intervention humaine.

## 2026-11-01 (dimanche, tâche hebdomadaire) — Semaine du 2 au 8 novembre, pipeline complet

- **Pas de pondération 70 / 30, exploration 50 / 50** : 1 publication mesurée au total (analyse du 01/11 ; seuil 30 pour sortir du démarrage, 5 par valeur). Aucune dimension n'atteint le seuil : aucun verdict appliqué.
- **Amplification** : `suivi/amplifier.json` vide (aucun post ≥ 2 × la médiane, faute de 5 posts mesurés par canal) : rien à reprendre.
- **Mix** : 15 utiles, 4 preuves, 2 offres sur 21 créneaux (≥ 13 / 2 à 5 / ≤ 3). Motif : semaine précédente 21/21 en offre, à corriger pour mesurer l'effet du contenu utile.
- **Vidéos sur 7 métiers** : paysagiste et boulangerie (jamais en vidéo), garage, plombier, coiffeur, serrurier, auto-école avec des symptômes nouveaux (service-invisible, réponses-tardives, pas-de-nouveauté, horaires-faux, concurrent-plus-riche). Mises en scène : 2 fiche, 2 avis, 2 recherche, 1 journée.
- **Angles** : gain-de-temps 9, peur-de-perdre 8, preuve 4 — rééquilibrage (les 3 fiches passées étaient toutes peur-de-perdre).
- **A/B TikTok** : garage (A mardi 19:00 « Pendant que vous êtes sous une voiture… » / B jeudi 12:30 « 5 étoiles sur votre fiche Google… ») et plombier (A jeudi « Il est 22 h… » / B samedi 12:30 « Vous trouvez les fuites sans casser… ») : ouverture « pendant que » / « scène » contre ouverture « constat chiffré ».
- **TikTok surveillé en priorité** : la vidéo du 31/10 en DIRECT_POST a fait 774 vues en < 24 h contre 0 à 2 ailleurs (non encore « mesurée »). Les 9 TikTok de la semaine sont en DIRECT_POST pour confirmer.
- **Outil** : `outils/visuel.py` n'affiche plus « Essayez gratuitement » en pied de la dernière slide d'un carrousel sauf si `cta = offre` (règle : jamais d'offre dans le visuel d'un contenu utile).

## 2026-11-01 17 h 30 (Paris) — 2e exécution (lancée à la main) : semaine du 2/11 déjà pleine

- **Aucune programmation, aucun média** : les 63 posts (61 de la grille + 2 variantes B) programmés une demi-heure plus tôt par l'exécution précédente sont tous en file dans Postiz et correspondent exactement à `suivi/plan/2026-11-02-ids.json`. Rien supprimé ni modifié.
- **Stats** : relevé frais reçu (action « success »). Toujours 1 publication mesurée → exploration 50 / 50, aucune décision chiffrée. À noter : la vidéo TikTok du 31/10 (774 vues la veille) renvoie désormais « Aucune statistique renvoyée par la plateforme » ; à surveiller au prochain relevé.

## 2026-11-01 18 h — Relecture de la 1re semaine générée sans intervention : règles n°3 et n°4

- **Constat** (lecture intégrale des 63 posts, 7 briefs vidéo, 14 briefs visuels) : la mécanique tient (63 posts en 23 min, mix 15/4/2, premiers commentaires, heures variées, LinkedIn en semaine, A/B, verrou efficace face à une 2e exécution), mais des textes passent le vérificateur sans avoir de sens pour un lecteur (« Nouveauté tue sur votre fiche Google, clients partis », « Des semaines sans merci sur votre fiche Google », « Réponse tardive sur votre fiche Google, élève perdu »), du jargon en accroche (« les fuites sans casser »), des contradictions texte / visuel (quiz dont la 1re slide coche la réponse alors que le texte dit « réponse dans le carrousel » ; « il voit 3 choses » vs une seule bonne réponse ; « 3 photos » pour 3 conseils), la même phrase d'explication copiée 42 fois, « Weber » dans 8 briefs sur 9, et des résultats chiffrés de clients (×3 appels, 100 appels, semestre) dans 5 créneaux.
- **Règle n°3 (Maxime)** : aucune statistique ni résultat chiffré de nos clients, nulle part. `preuve` = démonstration. Angle « preuve » et chiffres ×3 / 100 / 6 retirés du skill vidéo adapté ; regex STATS dans `cerveau/regles_texte.py`, appliquée par le vérificateur, `visuel.py` et `brief.py valider`.
- **Règle n°4** : relecture « lecteur humain » de chaque élément textuel par un agent indépendant avant tout rendu (`cerveau/relecture.py`, `cerveau/relecture-consigne.md`), empreinte des textes contrôlée, `verifier.py --relecture` bloquant. Ordre de la tâche : plan → briefs (sans rendu) → relecture → rendu → programmation.
- **Vérificateur** : règles n°1-2-3 sur tous les éléments (dont briefs vidéo avec `--briefs`), phrases complètes (sujet + verbe) pour accroches et `suite`, quiz sans `bonne`, titre-question, explication variée (≤ 4 copies), noms fictifs ≤ 3 par semaine, angle « preuve » refusé.
- **Visuels** : plus de réponse pré-cochée, typographie française (pas de « ? » orphelin), blocs plus grands pour moins de vide.
- **Règle n°5 (Maxime, 1/11 18 h)** : aucun « : » dans un texte publié, ça ne fait pas naturel. 147 occurrences dans la semaine générée. Contrôle mécanique dans `regles_texte.problemes`, critère n°7 de la relecture, prompts mis à jour.
- **Relecture test sur la semaine du 2/11** : 426 éléments, 75 refus (stats clients, classement Google affirmé, télégraphique, contradictions texte/visuel, Weber ×7). Verdicts conservés dans `suivi/relecture/2026-11-02.json`.

## 2026-11-01 18 h 15 — Semaine du 2/11 remise à zéro une 2e fois, relance avec les 5 règles et la relecture

- Les 63 posts du 1er essai supprimés de Postiz ; fiches, plan, médias, briefs et rapport retirés. Les verdicts de la relecture test sont archivés dans `suivi/relecture/archives/2026-11-02-essai1*.json` (75 refus sur 426) pour comparaison avec le 2e essai.

## 2026-11-01 soir — Semaine du 2/11, essai 2 (tâche hebdomadaire relancée à la main)

- **Exploration 50 / 50, aucune décision chiffrée** : relevé frais du 01/11 (action « success »), 1 seule publication mesurée (Instagram, 0 vue) sur 3 fiches ; seuil de 30 non atteint, aucune dimension à 5 publications.
- **Amplification** : `suivi/amplifier.json` vide, rien à reprendre.
- **Mix** : 15 utiles, 4 preuves (démonstrations sans chiffre), 2 offres. 11 métiers. Tons 3 fois chacun (question 4, contre-intuitif 2).
- **Vidéos** : mises en scène fiche, avis et journée seulement ; la mise en scène « recherche » est écartée parce qu'elle montre la fiche « remonter N° 1 », une promesse de classement invérifiable.
- **A/B TikTok** : garage (A mardi « « Ils ne lisent pas leurs avis ? » », réplique / B jeudi 12:30, constat) et plombier (A jeudi « Pendant que vous réparez une fuite… » / B samedi 12:30, question).
- **Historique des pubs** : les 7 entrées du 01/11 issues de l'essai 1 (vidéos jamais publiées) sont gardées dans `historique-pubs.json` par prudence ; elles bloquent des formulations proches.
- **Relecture** : 4 passes (82, 26, 21 puis 3 refus). Relecteurs neufs en parallèle par tranche de jours ; à partir de la passe 3, les verdicts « ok » des créneaux sans changement ni refus sont repris (fichier `part0`). Arrêt à la règle des 4 passes avec 3 éléments encore refusés (corrigés depuis dans les sources) : rien n'a été rendu ni programmé.

## 2026-11-01 (dimanche soir, exécution de secours) — Semaine du 2/11 rendue et programmée

- **Reprise à l'étape 7** : la tâche du matin avait laissé plan, briefs et relecture validés (433/433) mais rien de rendu ni programmé ; Postiz était vide pour la semaine. L'exécution de secours a rendu les 9 vidéos, 7 images et 7 carrousels, puis programmé les **63 posts** (tous en QUEUE), sans toucher au plan ni aux briefs validés (2 corrections de forme dans les briefs visuels, 1 élément relu à nouveau, 0 refus).
- **Exploration 50 / 50 maintenue, aucune décision chiffrée** : relevé du 01/11 (16 h 51 UTC), 1 publication mesurée sur 3 fiches, 8 trop récentes ; seuils (30 au total, 5 par valeur) non atteints. Rien dans `suivi/amplifier.json`.
- **Mix** : 15 utiles / 4 preuves / 2 offres ; A/B TikTok garage (mardi → jeudi 12:30) et plombier (jeudi → samedi 12:30) ; ambiances 0/1/2 en alternance.
- **À surveiller au prochain relevé** : les 9 TikTok en DIRECT_POST et les 5 premiers posts LinkedIn page (stats par post attendues) ; Facebook texte de 06:30 toujours sans stat par post.

## 2026-11-04 — TikTok en UPLOAD (provisoire)

- L'application TikTok n'est pas validée : la publication directe est refusée (« App not approved for public posting », post du 2/11 19:29). Tous les posts TikTok passent en `content_posting_method: UPLOAD` (téléversement dans la boîte de réception TikTok, publication finalisée à la main) jusqu'à la validation de l'application.
- Conséquence pour l'analyse : un TikTok en UPLOAD n'a pas d'identifiant tant qu'il n'est pas publié à la main ; ne pas le compter comme « publié sans audience ».

## 2026-11-04 (mercredi soir) — Semaine du 9/11, tâche hebdomadaire

- **Exploration 50 / 50 maintenue, aucune décision chiffrée** : relevé frais du 04/11 (action « success »), 11 publications mesurées sur 26 fiches (seuil de 30 non atteint) ; aucune valeur à 5 publications mesurées hors « video » (8, indice 1,12) et « utile » (6, indice 1,17), tous deux « dans la moyenne ». Le créneau vidéo concentre l'audience (TikTok 778 vues sur 1 post mesuré, 2 138 vues cumulées sur le compte) : rien ne justifie encore de déplacer la grille.
- **Amplification** : `suivi/amplifier.json` vide, rien à reprendre.
- **Moteurs vidéo** : aucune vidéo swipe / cinétique / plan-séquence encore mesurée (les premières partent le 5/11) ; rotation du tirage suivie telle quelle.
- **Mix** : 16 utiles, 3 preuves (garage, auto-école, serrurier, démonstrations sans chiffre), 2 offres (institut mercredi, garage samedi). 11 métiers, chaque ton 3 fois.
- **Actualité** : le jour férié du mercredi 11 novembre sert de sujet utile (boulangerie, horaires exceptionnels, lundi 13:00).
- **A/B TikTok** : maçon swipe (A mardi, B jeudi 12:30) et plombier plan-séquence (A jeudi, B samedi 12:30).
- **Outil** : `outils/pub-video.py` cherche aussi les skills dans `~/.claude/skills/**` (emplacement des skills synchronisés) ; deux textes fixes adaptés : « Vos appels aujourd'hui : N » (deux-points, swipe « Plus d'appels ») → « Appels aujourd'hui · N », et « Après dix heures de chantier. » (cinétique « Du temps libre », faux pour une coiffeuse) → « Après une longue journée de travail. ».
- **À surveiller** : le décor plan-séquence « Plus de clients » montre la carte « Votre entreprise » remonter au N° 1 avec « Les clients du coin vous trouvent, vous. » (texte fixe du skill), proche d'une promesse de classement ; deux vidéos de la semaine l'utilisent (lundi, jeudi). À arbitrer par Maxime (texte fixe à adapter ou combinaison à écarter).

## 2026-11-04 (21 h 20 UTC) — Relance anticipée de la tâche hebdomadaire, semaine du 9/11

- Les 63 posts de la semaine (61 de la grille + 2 variantes B) étaient déjà programmés par l'exécution de 20 h 30, déjà conforme à l'audit vidéo du 4/11 (écran final 14,99 € · 30 jours offerts · Lien en bio, accroche métier + ville, `offre_ligne` variable) : rien de reprogrammé ni de régénéré, selon la consigne (étape 3 seule).
- Relevé du 04/11 (21 h 22 UTC) : toujours 11 publications mesurées, exploration 50 / 50, aucune décision nouvelle.

## 2026-11-08 (dimanche, exécution de secours) — Statistiques, semaine du 9/11 déjà programmée

- **Passage à l'exploitation 70 / 30** : 32 publications mesurées sur 52 fiches (seuil de 30 franchi, relevé brut du 08/11).
- **À renforcer (indice ≥ 1,2, au moins 5 publications)** : créneau visuel 13:00 (10 posts, indice 1,50), format conseil (5, 1,80), ton réplique (5, 1,50), symptôme avis sans réponse (6, 1,42), angle gain de temps (14, 1,36), intention utile (19, 1,23), Instagram (11, 1,27), jeudi (6, 1,33) et lundi (6, 1,24). À appliquer dans le plan de la semaine du 16/11 (la semaine du 9/11 est déjà programmée et n'est pas modifiée).
- **Comptes** : TikTok 7 375 vues (+1 997 depuis le 07/11), Facebook 30 engagements (+6), LinkedIn 11 commentaires (+2), YouTube 19 min regardées (+2). TikTok n'a qu'un post mesuré (les autres en UPLOAD sans identifiant) : pas de verdict TikTok ni A/B possible.
- **Amplification** : les entrées `a_reprendre` de `suivi/amplifier.json` restent en place, la semaine du 9/11 étant déjà pleine ; à reprendre par la tâche du 15/11.
- Postiz injoignable dans cette exécution : la présence des 63 posts n'a pas pu être revérifiée dans Postiz (le dépôt les donne programmés depuis le 04/11).

## 2026-11-08 (dimanche 16 h 30 UTC) — Tâche hebdomadaire, semaine du 9/11 déjà programmée

- **Postiz joint au 1er essai** : les 63 posts de la semaine (61 de la grille + 2 variantes B TikTok) sont bien présents dans Postiz, tous en QUEUE ; rien n'est reprogrammé ni régénéré (consigne, étape 3 seule).
- **Relevé frais du 08/11 (16 h 33 UTC, action réussie)** : toujours 32 publications mesurées, verdicts inchangés par rapport à l'exécution de secours ; décisions 70 / 30 du jour maintenues, à appliquer au plan du 16/11.
- **Comptes** : TikTok 7 770 vues (+2 392 depuis le relevé précédent), 45 j'aime ; Facebook 31 engagements ; LinkedIn 11 commentaires ; YouTube 19 min regardées.
- **Amplification** : entrées `a_reprendre` laissées en place pour la tâche du 15/11 (semaine du 9/11 pleine).

## 2026-11-11 (mercredi) — Revue du process après une semaine et demie de données (décisions de Maxime)

- **Mesure corrigée** : nos premiers commentaires étaient comptés comme de l'engagement. Une fois retirés (`convertir_stats.py`, tout l'historique reconverti), il reste **1 seul commentaire venu de l'extérieur** sur la période (Instagram 18 commentaires bruts pour 18 premiers commentaires, LinkedIn 7 pour 7). Les verdicts « à renforcer » du 08/11 (créneau visuel 13:00, format conseil, ton réplique, avis sans réponse, angle gain de temps, intention utile, Instagram, jeudi, lundi) reposaient sur nos propres commentaires : **ils sont annulés** et ne s'appliquent pas au plan du 16/11. Analyse corrigée : `cerveau/analyses/2026-11-11.md` — engagement médian nul partout, tous les indices d'engagement à 1,00 ; on décide désormais sur l'« indice vues ». À cette date, seuls signaux (indice vues ≥ 1,2, au moins 5 posts) : format vidéo « journée » (1,27), ton « scène » (1,58), samedi (1,29) et vendredi (1,25), 19:45 (1,27). Trop faibles en volume pour réorienter la grille : simple préférence dans le tirage.
- **Amplificateur** : plancher de **50 vues** en plus du « 2 × médiane ». Les 6 entrées en attente (7 à 15 vues) sont closes et passées dans `repris` sans reprise hebdomadaire ; la variante électricien Le Mans déjà programmée pour le 12/11 est conservée.
- **Grille allégée à partir de la semaine du 16/11** (Facebook 4 vues sur 29 posts, LinkedIn 0 vue mesurée, X sans stats ; TikTok 11 723 vues, YouTube Shorts ≈ 50 vues par vidéo) : suppression du créneau 06:30 (X + Facebook texte + image), carrousel de 13:00 sur Instagram seul (+ LinkedIn mardi et jeudi), vidéos supplémentaires sans LinkedIn. 37 posts de grille + 2 variantes B + 70 vidéos supplémentaires = 109 posts par semaine (au lieu de 147). Mix ramené à 14 créneaux : utile ≥ 9, preuve 2 à 4, offre ≤ 2, ton 4 fois au plus.
- **Conversion TikTok** : 1 abonné pour 11 723 vues (0,09 pour 1 000). Chaque légende TikTok invite à s'abonner (contrôlé par les vérificateurs). Liens de bio marqués `utm_source=<réseau>&utm_medium=bio&utm_campaign=organique` (réglage manuel). Ratio suivi chaque semaine dans la section « Conversion » de l'analyse. Point de départ : 1 abonné, 11 723 vues.
- **Premier commentaire** : devient un complément d'information, jamais une question (le vérificateur refuse « ? ») ; la question d'un contenu utile va dans le texte.
- **Non fait, en attente** : validation de l'application TikTok (action n°3, hors process) — tant qu'elle manque, TikTok reste en UPLOAD et ses vidéos ne sont pas mesurables une par une.

## 2026-11-15 (dimanche) — Tâche hebdomadaire, semaine du 16/11

- **Relevé frais du 15/11 (action réussie, 08 h 36 UTC)** : 71 publications mesurées sur 54 fiches. Engagement médian toujours nul sur tous les canaux : décision sur l'« indice vues ». Aucune valeur n'atteint 1,2 avec au moins 5 publications (meilleur signal : format « recherche », 6 posts, indice d'engagement 1,17, indice vues 1,00). Aucune réorientation de la grille ; la vidéo « recherche » est gardée dans le tirage (boulangerie Bordeaux, plombier Montpellier).
- **Conversion TikTok** : 2 abonnés pour 12 866 vues, soit **0,16 pour 1 000** (contre 0,09 le 11/11, 1 abonné pour 11 723 vues). +1 abonné pour +1 143 vues depuis le 11/11 : trop peu pour conclure, à suivre la semaine prochaine (première semaine complète avec « Abonnez-vous » dans chaque légende).
- **Comptes** : TikTok +682 vues sur le dernier relevé ; Facebook 63 engagements (+5) ; YouTube 79 min regardées (+4) ; LinkedIn 30 commentaires (+2, hors maison non distinguable au niveau compte).
- **Amplification** : `a_reprendre` vide (plancher de 50 vues), rien à reprendre.
- **Moteurs vidéo** : aucune vidéo swipe / cinétique / plan-séquence mesurable par post (TikTok en UPLOAD), rotation des trois moteurs conservée telle que tirée.
- **Mix** : 11 utiles, 2 preuves (paysagiste avant/après, garage horaires), 1 offre (samedi). Tons : question 3, constat 2, scène 2, avant-après 2, réplique 2, contre-intuitif 2, pendant-que 1.
- **Écarts au tirage** : coiffeuse du dimanche tirée « Le Mans », passée à **Rennes** (l'outil exige « à <ville> » dans l'accroche, « au Mans » ne passe pas, et « sur Le Mans » a été refusé en relecture).
- **Outil** (`outils/pub-video.py`) : limiteur de crête après la normalisation finale (la vidéo serrurier sortait à +0,8 dB de crête) ; ligne « Tapez « métier ville » » du plan-séquence « Plus de clients » passée en petite taille dès 17 caractères (elle était coupée à droite pour « boulangerie Bordeaux »).

## 2026-11-22 (dimanche) — Tâche hebdomadaire, semaine du 23/11

- **Relevé frais du 22/11 (action réussie, 08 h 36 UTC)** : 97 publications mesurées (71 fiches). Engagement médian toujours nul sur tous les canaux : décision sur l'« indice vues ». Aucune valeur n'atteint 1,2 avec au moins 5 publications (signaux sous le seuil : symptômes « pas de nouveauté » 1,33 et « avis négatif seul » 1,30 sur 3 posts chacun, format vidéo « avis » 1,15 sur 6). Aucune réorientation de la grille ; exploration maintenue.
- **Conversion TikTok** : 2 abonnés pour 12 873 vues, soit **0,16 pour 1 000**, inchangé depuis le 15/11 (+0 abonné pour +7 vues au niveau du compte). Les vues TikTok du compte n'augmentent presque plus : les vidéos en UPLOAD restent dans la boîte de réception tant qu'elles ne sont pas publiées à la main.
- **Comptes** : Facebook 85 engagements (+3), YouTube 110 min regardées (+3), LinkedIn 34 commentaires, TikTok 23 vidéos publiées.
- **Amplification** : 1 sujet à reprendre (esthéticienne « nouveau soin absent de la fiche Google », YouTube 98 vues pour une médiane de 43). Repris deux fois : carrousel coiffeur « nouvelle prestation invisible » (lundi 13:00, même angle sur un autre métier) et vidéo swipe esthéticienne Lyon avec une autre accroche (lundi 19:00). Passé dans `repris`.
- **Moteurs vidéo** : toujours aucune vidéo mesurable par post sur TikTok ; rotation swipe / cinétique / plan-séquence conservée telle que tirée.
- **Mix** : 11 utiles, 2 preuves (maçon et institut, avant / après sans chiffre), 1 offre (samedi). Tons : scène 3, question 4, avant-après 2, constat 2, réplique 2, contre-intuitif 2.
- **Écart au tirage** : plombier du jeudi tiré « Le Mans », passé à **Brest** (« à Le Mans » ne passe pas dans l'accroche, même problème que le 15/11).

## 2026-11-29 (dimanche) — Tâche hebdomadaire, semaine du 30/11

- **Relevé frais du 29/11 (action réussie, 08 h 36 UTC)** : 118 publications mesurées (88 fiches). Engagement médian toujours nul sur tous les canaux : décision sur l'« indice vues ».
- **Seul verdict au seuil** : symptôme « aucune-publication », indice vues **1,50** sur 6 publications (à renforcer). Passé de 1 à 4 créneaux cette semaine (paysagiste avant / après publications, sondage plombier, idées de publications auto-école, vidéo boulangerie Caen). Autres signaux sous le seuil, non suivis : avis-négatif-seul 1,33 (3 posts), format vidéo « avis » 1,17 (6 posts).
- **Conversion TikTok** : 2 abonnés pour 12 873 vues, soit **0,16 pour 1 000**, inchangé depuis le 15/11 (+0 abonné, +0 vue au niveau du compte). Tant que les TikTok restent en UPLOAD dans la boîte de réception sans être publiés à la main, ni les vues ni le ratio ne bougent.
- **Comptes** : Facebook 106 engagements (+3), YouTube 131 min regardées (+6), LinkedIn 36 commentaires, TikTok 23 vidéos publiées (inchangé).
- **Amplification** : 1 sujet à reprendre, plombier swipe Brest « même note, mais sa fiche Google montre ses chantiers » (YouTube 182 vues pour une médiane de 43, meilleur score à ce jour). Repris deux fois : carrousel électricien « même note, fiche Google qui montre les chantiers » (lundi 13:00) et vidéo cinétique « Face au concurrent » chauffagiste Montpellier (jeudi 19:00, A/B, variante B samedi 12:30). Passé dans `repris`.
- **Moteurs vidéo** : aucune vidéo swipe / cinétique / plan-séquence mesurable par post sur TikTok (UPLOAD). Sur YouTube, la meilleure vidéo mesurée est un swipe « Face au concurrent » : un seul point, pas une décision ; rotation des trois moteurs conservée.
- **Mix** : 10 utiles, 3 preuves (paysagiste et institut avant / après sans chiffre, garagiste démonstration de deux fiches Google), 1 offre (samedi). Tons : question 3, contre-intuitif 2, avant-après 2, scène 2, constat 2, pendant-que 2, réplique 1.
- **Écart au tirage** : maçon du lundi tiré « Le Mans », passé à **Bordeaux** (même problème « à Le Mans » que les semaines précédentes ; Le Mans devrait sortir de `suivi/villes-pubs.json` ou l'outil accepter « au Mans »).

## 2026-12-06 (dimanche) — Tâche hebdomadaire, semaine du 07/12

- **Relevé frais du 06/12 (action réussie, 08 h 35 UTC)** : 137 publications mesurées (108 fiches). Engagement médian toujours nul sur tous les canaux, décision sur l'« indice vues ».
- **Seul verdict au seuil** : symptôme « aucune-publication », indice vues **1,50** sur 6 publications (à renforcer, inchangé depuis le 29/11). Gardé à 3 créneaux (électricien avant / après publications, boulangerie avant / après bûches, quiz serrurier sur la publication qui rassure). Signal sous le seuil exploré une fois : avis-negatif-seul 1,43 sur 3 posts (carrousel auto-école « répondre à un élève déçu »). Heure 13:45 à 0,67 sur 5 posts (« à réduire ») : simple bruit à ce volume, les heures restent tirées par `heure_utc.py --varier`.
- **Conversion TikTok** : 2 abonnés pour 12 878 vues, soit **0,16 pour 1 000**, inchangé depuis le 15/11 (+0 abonné, +2 vues). Tant que les TikTok restent en UPLOAD sans être publiés à la main, le ratio ne peut pas bouger.
- **Comptes** : Facebook 127 engagements (+3), YouTube 136 min regardées, LinkedIn 38 commentaires, TikTok 23 vidéos publiées (inchangé).
- **Amplification** : 4 sujets à reprendre, tous des vidéos YouTube (60 à 75 vues pour une médiane de 1 à 4). Repris cette semaine : chauffagiste Nantes « fiche Google prête pour l'hiver » → carrousel plombier (lun) ; électricien Saint-Brieuc « encore sur votre fiche Google à 23 h » → vidéo plan-séquence coiffeuse Toulouse (jeu, A/B) ; auto-école Caen « pendant que vous êtes en leçon » → vidéos paysagiste Brest (lun) et maçon Lorient (ven) ; coiffeuse Angers « les avis attendent le soir » → sondage esthéticienne (mer). Passés dans `repris`.
- **Moteurs vidéo** : toujours rien de mesurable par post sur TikTok. Sur YouTube, les 4 vidéos amplifiées sont 2 swipe, 1 cinétique et 1 plan-séquence, avec 3 angles différents : aucun moteur ne se détache, rotation conservée.
- **Mix** : 10 utiles, 3 preuves (électricien et boulangerie avant / après, garagiste démonstration de deux fiches Google), 1 offre (samedi). Tons : question 3, pendant-que 2, avant-après 2, constat 2, contre-intuitif 2, réplique 2, scène 1.
- **Écarts au tirage** : paysagiste du lundi tiré « Le Mans », passé à **Brest** (même problème « à Le Mans ») ; métier du mercredi électricien → **garagiste** (un électricien swipe « Face au concurrent » venait de passer le 04/12 en vidéo supplémentaire).

## 2026-12-13 (dimanche) — Tâche hebdomadaire, semaine du 14/12

- **Relevé frais du 13/12 (action réussie, 08 h 36 UTC)** : 151 publications mesurées (124 fiches). Engagement médian toujours nul sur tous les canaux, décision sur l'« indice vues ».
- **Aucun verdict au seuil cette semaine.** Le symptôme « aucune-publication » retombe à 1,00 sur 8 publications (il était à 1,50 sur 6) : il n'est plus « à renforcer » et revient à un usage normal (2 créneaux : vidéo esthéticienne et vidéo paysagiste). Signal sous le seuil exploré une fois : avis-negatif-seul 1,56 sur 3 posts (carrousel chauffagiste « répondre à un client resté sans chauffage »).
- **Conversion TikTok** : 2 abonnés pour 12 878 vues, soit **0,16 pour 1 000**, inchangé depuis le 15/11 (+0 abonné, +0 vue). Tant que les TikTok restent en UPLOAD sans être publiés à la main, le ratio ne peut pas bouger.
- **Comptes** : Facebook 148 engagements (+3), YouTube 138 min regardées (+0), LinkedIn 40 commentaires, TikTok 23 vidéos publiées (inchangé).
- **Amplification** : `a_reprendre` vide, rien à reprendre.
- **Moteurs vidéo** : toujours rien de mesurable par post sur TikTok ; rotation swipe / cinétique / plan-séquence conservée telle que tirée.
- **Saison** : semaine d'avant Noël, sujets de saison (horaires des fêtes, bons cadeaux, vitrine de Noël, coiffure de réveillon), sans changer la grille.
- **Mix** : 10 utiles, 3 preuves (salon Durand avant / après, garagiste démonstration en swipe, quiz serrurier des deux fiches Google), 1 offre (samedi). Tons : question 3, scène 3, constat 2, contre-intuitif 2, réplique 2, avant-après 1, pendant-que 1.
- **Écart au tirage** : électricien du lundi tiré « Le Mans », passé à **Brest** (même problème « à Le Mans », 5e semaine de suite).

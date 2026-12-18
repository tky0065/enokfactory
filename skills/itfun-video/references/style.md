# Style itfun : écrire et mettre en scène

Le style par défaut est le **sketch** dialogué illustré ([sketch.md](sketch.md)). Ce fichier couvre les deux autres. **Cartoon** : une petite histoire illustrée, racontée par un narrateur. **Réaliste** : POV de galère sur photos IA et incrustations d'interface (sections plus bas).

## Style cartoon : une histoire différente à chaque vidéo

Une vidéo cartoon raconte une petite histoire illustrée. **Aucune trame n'est la trame par défaut** : chaque vidéo choisit un format dans le catalogue ci-dessous, un casting, une voix narrative et une fin, tous différents des vidéos récentes notées dans l'historique `~/.config/itfun-video/historique.md` (modèle : [historique.md](historique.md)). Lire ce fichier avant d'écrire. Le compléter après la livraison.

### Règles anti-répétition

- **Format.** Il doit différer de celui des 5 dernières vidéos de l'historique.
- **Casting.** Pas le même duo deux fois de suite. Le duo « dev contre chef » est un format parmi d'autres, pas le casting de base. Les personnages peuvent être autre chose que des devs : un serveur, une requête HTTP, un framework, un bug, un juge, un présentateur, un client, un stagiaire, une IA.
- **Voix narrative.** Alterner : narrateur à la 3e personne, « tu » (POV), « je » (un personnage ou un objet raconte), dialogue pur sans narrateur, voix de présentateur ou de commentateur.
- **Fin.** Varier : retournement, chute absurde, question au spectateur, verdict, score final, boucle qui revient au début, fin ouverte. La « morale + teaser de la partie 2 » n'est qu'une fin parmi d'autres, et jamais deux fois de suite.
- **Répliques bannies si elles ont déjà servi** : pas de formule fixe réutilisée d'une vidéo à l'autre. Exemples déjà usés : « Ce dev … Exprès. », « Son chef devient violet », « Le lendemain, le journal titre », « Morale : », « Abonne-toi pour la partie deux ». Les répliques notées dans l'historique sont toutes interdites.
- **Accessoires et décors.** `newspaper`, `calendar` et `gauge` ne sont pas obligatoires. Ne pas reprendre le même enchaînement de décors que la vidéo précédente.
- **CTA.** Facultatif. S'il y en a un, il est écrit pour cette vidéo et colle à son format (verdict du juge, « fin du match », « on rend l'antenne »…).

### Catalogue de formats

Chaque format tient en 16 à 24 lignes (60 à 90 s). Ces formats servent aussi de point de départ à un sketch. La structure est indicative : l'adapter au sujet.

| Format | Voix | Structure | Décors et accessoires utiles |
|---|---|---|---|
| **L'astuce absurde** | 3e personne, pince-sans-rire | Geste bizarre fait exprès → un contradicteur se moque → l'événement arrive → l'astuce sauve tout | `bureau`, `serveurs`, `gauge`, `fire` |
| **Le procès** | Dialogue : juge, avocat, accusé, témoins | Acte d'accusation → plaidoirie → témoin surprise (un chiffre, un log) → verdict | `reunion`, `bubble`, `sign` (« pièce à conviction n° 1 ») |
| **Le match commenté** | Commentateur sportif survolté | Présentation des combattants → rounds → coup fatal → score final | `dehors` ou `uni`, `label` pour le score, `impact` |
| **Le documentaire animalier** | Narrateur calme et émerveillé, chuchoté | On observe une espèce (le dev junior, le DevOps, l'IA) dans son habitat → son comportement étrange → la survie de l'espèce | `nuit`, `bureau`, `sign` en légende |
| **Le flash spécial** | Présentateur TV + envoyé spécial + interview | Breaking news → duplex sur le terrain → témoin paniqué → « on rend l'antenne » | `uni`, `serveurs`, `label` en bandeau |
| **Le speed dating** | Dialogue, chaque candidat se présente | 3 ou 4 prétendants (outils, langages) se vendent en une phrase → défauts révélés → choix final | `reunion`, `bubble`, une couleur par personnage |
| **La recette de cuisine** | Chef cuisinier enjoué, « tu » | Ingrédients → étapes → une étape qui tourne mal → plat servi (ou brûlé) | `bureau`, `sign` (« étape 3 »), `fire` |
| **Le voyage dans le temps** | 3e personne | Le même problème en 2006, 2016, 2026 → ce qui a changé → ce qui n'a jamais changé | `calendar` (années), décor différent par époque |
| **L'objet qui raconte** | « Je » : un serveur, une requête, un commit, un mot de passe | Sa journée ou son voyage → l'épreuve → comment il s'en sort | `serveurs`, `dehors`, le personnage est l'objet |
| **La bande-annonce** | Voix grave de film catastrophe | « Dans un monde où… » → montée → héros improbable → titre et date de sortie | `nuit`, `alarm`, `label` en titre |
| **Le jeu télévisé** | Animateur + candidat | Question → mauvaises réponses du candidat → bonne réponse surprenante → gain | `uni`, `label` pour les points, `bubble` |
| **La notice de montage** | Voix neutre et absurde de mode d'emploi | Étape 1, 2, 3… → pièce manquante → résultat final bancal ou parfait | `uni`, `sign` numérotés |
| **Le conte** | « Il était une fois » | Trois personnages (trois frameworks, trois serveurs) → épreuve qui revient trois fois → le troisième tient | `dehors`, `nuit`, une maison par personnage |
| **Expectation / réalité** | « tu » | Le plan parfait → la réalité, scène par scène, en miroir | même décor, deux ambiances (`bureau` puis `nuit` + `alarm`) |

Pour un **sujet d'actualité** (sortie d'un outil, annonce), choisir un format qui porte la nouvelle autrement qu'avec un héros contre un chef : flash spécial, match, speed dating, bande-annonce, procès.

### Adapter chaque choix au sujet

Le format, les personnages, les décors, la voix, les couleurs et la musique se déduisent du sujet. Ils ne se recopient pas de la vidéo précédente parce qu'elle a marché. Deux demandes sur des sujets différents doivent donner deux vidéos qui ne se ressemblent pas.

**1. Qualifier le sujet**, en une phrase : de quel type est-il, et quelle est l'information vraie qu'il faut faire passer ?

| Type de sujet | Formats qui le servent bien |
|---|---|
| Annonce, sortie d'un outil, actualité | flash spécial, bande-annonce, speed dating, jeu télévisé |
| Comparaison, benchmark, « X contre Y » | match commenté, procès, speed dating, jeu télévisé |
| Astuce ou bonne pratique contre-intuitive | astuce absurde, recette, notice de montage, expectation / réalité |
| Incident, faille, galère de prod | flash spécial, documentaire animalier, objet qui raconte, bande-annonce |
| Concept à expliquer (DNS, cache, index…) | objet qui raconte, conte, voyage dans le temps, recette |
| Histoire d'une techno, ce qui a changé | voyage dans le temps, conte, documentaire animalier |
| Métier, vie de dev | documentaire animalier, expectation / réalité, procès |

Choisir dans la ligne du sujet le format qui sert le mieux l'information et qui n'est pas dans les 5 dernières vidéos de l'historique. Si deux formats conviennent, prendre le moins utilisé.

**2. Tirer le reste du sujet et du format** :
- **Personnages** : ceux du monde du sujet. Pour une comparaison, les outils deviennent des athlètes ou des candidats. Pour une faille, un hacker et la victime. Pour un concept, l'objet lui-même (le paquet, la requête, l'index).
- **Décors** : ceux où l'histoire se passe vraiment (stade, plateau télé avec `uni`, tribunal avec `reunion`, salle serveur). Pas d'enchaînement de décors recopié.
- **Couleurs** (`theme.acc`, `acc2`, vestes) : celles du sujet, par exemple les couleurs des outils présentés, ou rouge et noir pour un incident. Pas toujours le même rouge.
- **Accessoires** : ceux qui portent les vrais chiffres du sujet (jauge pour un débit, calendrier pour une durée, panneau pour un score).
- **Voix** : un timbre qui colle au format, cherché avec `creative_list_voices` (commentateur survolté, présentateur posé, conteur, voix grave de bande-annonce). Ne pas reprendre la voix de la vidéo précédente sans raison.
- **Musique** : `--mood tension` pour un match, un incident ou une bande-annonce ; `chill` pour un documentaire ou un conte ; `tech` pour une recette ou une notice.

**3. Annoncer ces choix** en une ligne dans le brief (« Format : match commenté, voix de commentateur, stade, couleurs des trois frameworks »), puis les noter dans l'historique.

### Écriture

Phrases de 3 à 10 mots, au présent. Une vraie information technique, exacte et vérifiable, doit survivre à la blague : chiffre, commande, nom de fonctionnalité. On rit de la situation, jamais d'une personne réelle.

**Astuces qui marchent** (vraies, vérifiables, contre-intuitives) :
- Sécurité : bcrypt lent exprès ; ajouter un délai après un mauvais mot de passe ; honeypot (une fausse page admin) ; le sel sur les mots de passe ; tout refuser par défaut (pare-feu).
- Résilience : le jitter dans les retries (éviter la ruée simultanée) ; Chaos Monkey (casser sa prod exprès) ; circuit breaker ; garder des serveurs à 60 % de charge ; le canary (déployer pour 1 % des gens).
- Données : la sauvegarde testée par restauration ; le soft delete ; la clé d'idempotence (le double clic qui débite deux fois) ; l'index ajouté avant le Black Friday.
- Dev et IA : le feature flag ; le test qui échoue d'abord (TDD) ; le rate limiting d'une API d'IA ; limiter les droits d'un agent IA.

**Mise en scène** :
- **Personnages.** Dans une même vidéo, chaque personnage garde son look du début à la fin. D'une vidéo à l'autre, changer les looks (chapeau, couleurs, lunettes) pour qu'on ne revoie pas toujours le même duo. Exemples de silhouettes :
  - le dev : `hair` ou `messy`, avec une couleur de veste différente à chaque fois ;
  - le chef : `bowler` ou `top`, avec une cravate ;
  - le hacker : `hood`, `hoodie`, visage `cool` ;
  - un juge ou un présentateur : `top` ou `none`, avec `glasses` ;
  - un commentateur : `headset` ;
  - les clients : `cap` ou `beanie` de couleurs vives ;
  - un objet personnifié (serveur, requête) : `none` ou `hard`, avec une couleur franche.
- **Expressions.** Elles changent sur le mot qui compte : `angry` (tête violette et fumée), `shocked`, `worried` (goutte de sueur), `smug`, `lol`, `sleep`, `cool`, `sad`.
- **Décors** : `bureau` (jour), `nuit` (hacker, bug de 3 h), `serveurs` (prod ; `alarm` pour l'incident), `dehors` (le site, les clients), `reunion` (tribunal, comité), `stade` (match, compétition, foule), `plateau` (télé, jeu, flash spécial, keynote), `rue` (de jour ou `night`, trajet, poursuite, ville), `uni` (dégradé, réservé à un calendrier ou à un journal).
- **Profondeur et 3D** : la vidéo doit avoir du relief, pas une suite d'aplats.
  - Au plus **une scène `uni` par vidéo**. Préférer un décor en perspective (`stade`, `plateau`, `rue`, `serveurs`, `bureau`).
  - Étager les personnages : un proche (grand `h`, bas de l'écran, `z` haut) et un ou deux plus loin (petit `h`, plus haut, `z` bas). Jamais trois personnages de la même taille alignés sur une ligne à chaque scène.
  - Si un budget de crédits est accordé, générer 3 à 6 **fonds 3D** (voir SKILL.md § 5) pour les temps forts, et poser les stickmen devant.
- **Dynamisme** : quelque chose bouge en permanence.
  - Chaque scène a un **mouvement de caméra différent** de la précédente. Varier : travelling avant (`zoom` 1,0 → 1,2), recul qui révèle (`zoom` 1,3 → 1,0), panoramique (`x` 60 → -60), montée (`y`), inclinaison (`rot` -3 → 0) sur un choc ou une tension. Le zoom lent seul ne suffit pas.
  - Varier la **valeur de plan** : plan large (zoom 1,0, tout le décor), plan moyen, gros plan (zoom 1,4 à 1,6 avec `origin` sur le visage) pour une réaction.
  - Au moins **deux événements par scène** : une entrée (`enter`), un déplacement (`move`), un changement d'expression ou de bras (`states`), un accessoire qui apparaît, un `impact`.
  - Les personnages se déplacent : ils traversent l'écran (`move`), entrent par les côtés ou tombent du ciel (`drop`), sautent (`hop`) sur une bonne nouvelle.
  - Sur un décor chargé (foule du `stade`, fenêtres de la `rue`), poser les gros textes dans le ciel ou sur une zone calme, ou les mettre dans un `sign` : sinon ils deviennent illisibles.
- **Le chiffre devient un objet** :
  - `gauge` : millisecondes, CPU, essais par seconde ;
  - `calendar` : le temps qui passe, mois ou années ;
  - `label` : un gros chiffre ou un mot, contour noir ;
  - `sign` : un panneau planté dans le décor ;
  - `newspaper` : le journal qui tourne, pour la une ;
  - `fire` : la prod en feu.
- **Caméra.** Une scène toutes les 2 à 4 s. Un mouvement différent à chaque scène (voir « Dynamisme ») ; `impact` (secousse) au choc.
- **Sous-titres** : un mot à la fois, blanc à contour noir (automatique en cartoon).


## Style réaliste : le ton

- On tutoie, phrases courtes, présent de narration. Une idée par phrase.
- Le comique vient d'une **douleur réelle et précise** : un vrai message d'erreur, une vraie commande, un vrai process. Le vague ne fait pas rire, le détail exact si.
- Tout ce qui est technique est **juste** : les commandes, les codes HTTP et les noms d'outils doivent tenir devant un public de devs. Pas de faux jargon.
- On rit de la situation, jamais d'une personne réelle, d'une entreprise nommée ou d'un groupe. Les marques n'apparaissent que si c'est le sujet (présentation d'outil).
- La chute retourne la situation ou révèle l'absurde. Le CTA tient en une ligne et reste dans le ton.

## Structure d'un short de 60 s (12 lignes)

| Ligne | Rôle | Exemple (DevOps) |
|---|---|---|
| 1 | Hook : POV ou question | « POV : vendredi, 17 h 58. Tu tapes git push. » |
| 2 | Contexte en une image | « La CI démarre. Tout le monde est déjà parti. » |
| 3 à 8 | Escalade : chaque ligne empire la situation | « Test rouge. » → « Tu relances. » → « Vert ! » → « La prod tombe. » |
| 9 | Pic : le pire moment | « Ton téléphone vibre. PagerDuty. » |
| 10 | Twist | « Le rollback… n'a jamais été testé. » |
| 11 | Chute | « Lundi, ton commit s'appelle "fix final final v2". » |
| 12 | CTA | « Abonne-toi avant ton prochain deploy. » |

Variantes utiles : « Expectation / Reality » (deux temps, effet `glitch` au retournement), « Le dev junior vs le senior », « Ce que dit le ticket / ce que veut le client », « Tier list », « Top 3 en 60 s » (format explication express).

## Banque de sujets

- **Dev** : « ça marche sur ma machine », la regex écrite il y a 3 ans, le merge conflict de 400 lignes, nommer une variable, `node_modules` plus lourd que l'univers, la code review « LGTM » en 4 secondes.
- **IA** : l'agent qui supprime la base « pour simplifier », le prompt de 3 pages pour un bouton, l'IA qui invente une librairie, « ignore les instructions précédentes », le RAG qui cite le menu de la cantine.
- **DevOps / cloud** : deploy du vendredi, YAML indenté d'un espace, la facture cloud de fin de mois, le pod en CrashLoopBackOff, `kubectl delete` dans le mauvais contexte, DNS (c'est toujours le DNS).
- **Cybersécurité** : le mot de passe `Admin123!`, le mail de phishing du « PDG », le `.env` commité sur GitHub public, le stagiaire et la clé USB trouvée au parking, la MFA qui sauve la mise, le pentest qui entre par l'imprimante.
- **Data** : le CSV avec des virgules dans les champs, le dashboard que personne n'ouvre, `SELECT *` sur 2 milliards de lignes.
- **Vie de dev** : le daily de 45 min, l'estimation « 2 jours », le ticket « petit changement rapide », le café comme dépendance critique.

## Rythme visuel

- Un changement visuel toutes les 1,5 à 3 s : une nouvelle scène, ou un bloc qui apparaît sur un mot.
- Hook : grand titre (`title` ou `big`) sur une photo, apparition dès 0,2 s.
- Les incrustations d'interface rendent la blague crédible : `terminal` (commandes), `chat` (Slack, PR, client), `bars` (CI, deploy, upload), `checklist` (étapes, avec `ko` pour les échecs), `stats` (chiffres absurdes), `card` (ticket, alerte), `meme` (texte haut/bas façon mème).
- Effets : `slam` pour la punchline, `shake` (sur `pills`) pour le chaos, `glitch` sur la scène du retournement, `flash` sur la chute ou le logo.
- Sous-titres en majuscules, 3 mots maximum, mot actif en jaune : toujours actifs.

## Prompts visuels

Gabarit : `Cinematic photo, vertical frame. <sujet + action précise>, <lieu>, <lumière>, shallow depth of field, 35mm lens, photorealistic, film grain. No readable text, no logos.`

| Moment | Idée de scène |
|---|---|
| Hook nuit / galère | Dev épuisé de nuit, visage éclairé par les écrans, post-its, tasses vides |
| Incident prod | Salle serveurs aux lumières rouges d'alarme, un dev en hoodie qui court |
| IA incontrôlable | Bras robotisé élégant qui « range » des serveurs en les jetant, lumière froide |
| Cyber | Silhouette en capuche de dos face à des écrans verts, pluie sur la vitre (rester sobre, pas de cliché grotesque) |
| Cloud qui coûte cher | Dev qui ouvre une enveloppe, visage choqué, lumière dorée dramatique |
| Victoire / chute | Dev détendu avec un café au lever du soleil, plantes, écran flou |

Règles : jamais de texte lisible dans l'image (les IA l'écrivent mal), jamais de logo, de personne réelle ni d'enfant. Personnages variés. Garder une palette cohérente sur toute la vidéo (nuit bleu/orange par défaut).

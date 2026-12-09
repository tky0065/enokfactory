# Style itfun : écrire et mettre en scène

Deux styles. **Cartoon** (défaut) : une petite histoire illustrée, racontée par un narrateur. **Réaliste** : POV de galère sur photos IA et incrustations d'interface (sections plus bas).

## Style cartoon : l'astuce qui paraît absurde

Modèle : les shorts « d'ingénieur » où un personnage fait exprès quelque chose de bizarre et finit par avoir raison. Exemple hors informatique : des trous laissés dans les rails, qui évitent la déformation l'été. On transpose ce schéma à une vraie astuce informatique.

**Narration** : 3e personne, présent, phrases de 3 à 8 mots. Le narrateur est complice et un peu pince-sans-rire. Il y a toujours un héros (le dev) et un contradicteur (chef, collègue, concurrent) qui fait la version « évidente ».

| Ligne | Rôle | Exemple (sécurité) |
|---|---|---|
| 1 | Le geste absurde, fait exprès | « Ce dev rend la connexion de son site plus lente. Exprès. » |
| 2 | Comment, en termes exacts | « Chaque mot de passe passe dans bcrypt. Un quart de seconde de calcul. » |
| 3 | Le contradicteur s'énerve (réplique en bulle) | « Son chef devient violet : « Tu ralentis mon appli ! » » |
| 4–5 | Il fait la version évidente, et ça marche… d'abord | « Il lance son propre site. Mots de passe en MD5. Instantané. » |
| 6 | Le temps passe, l'événement arrive | « Six mois plus tard, les deux bases fuitent. » |
| 7–8 | Chez le contradicteur : la catastrophe, chiffrée | « Dix milliards d'essais par seconde. 90 % des comptes tombés. » |
| 9–10 | Chez le héros : l'astuce tient, chiffrée | « Quelques milliers par seconde. Il faudrait des siècles. » |
| 11 | La une du journal | « Le lendemain, un seul site fait la une. » |
| 12 | Morale + teaser | « Ce quart de seconde, c'est le prix de la sécurité. Abonne-toi pour la partie deux. » |

**Astuces qui marchent** (vraies, vérifiables, contre-intuitives) :
- Sécurité : bcrypt lent exprès ; ajouter un délai après un mauvais mot de passe ; honeypot (une fausse page admin) ; le sel sur les mots de passe ; tout refuser par défaut (pare-feu).
- Résilience : le jitter dans les retries (éviter la ruée simultanée) ; Chaos Monkey (casser sa prod exprès) ; circuit breaker ; garder des serveurs à 60 % de charge ; le canary (déployer pour 1 % des gens).
- Données : la sauvegarde testée par restauration ; le soft delete ; la clé d'idempotence (le double clic qui débite deux fois) ; l'index ajouté avant le Black Friday.
- Dev et IA : le feature flag ; le test qui échoue d'abord (TDD) ; le rate limiting d'une API d'IA ; limiter les droits d'un agent IA.

**Mise en scène** :
- **Personnages.** Chaque personnage garde son look toute la vidéo :
  - le dev : `hat: hair`, veste verte ;
  - le chef : `bowler`, veste moutarde, cravate rouge ;
  - le hacker : `hood`, `hoodie`, visage `cool` ;
  - les clients : `cap` ou `beanie` de couleurs vives.
- **Expressions.** Elles changent sur le mot qui compte : `angry` (tête violette et fumée), `shocked`, `worried` (goutte de sueur), `smug`, `lol`, `sleep`, `cool`, `sad`.
- **Décors** : `bureau` (jour), `nuit` (hacker, bug de 3 h), `serveurs` (prod ; `alarm` pour l'incident), `dehors` (le site, les clients), `reunion`, `uni` (aplat coloré pour un calendrier ou un journal).
- **Le chiffre devient un objet** :
  - `gauge` : millisecondes, CPU, essais par seconde ;
  - `calendar` : le temps qui passe, mois ou années ;
  - `label` : un gros chiffre ou un mot, contour noir ;
  - `sign` : un panneau planté dans le décor ;
  - `newspaper` : le journal qui tourne, pour la une ;
  - `fire` : la prod en feu.
- **Caméra.** Une scène toutes les 2 à 4 s. `cam.zoom` lent (1,0 → 1,12) pour respirer ; `impact` (secousse) au choc.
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

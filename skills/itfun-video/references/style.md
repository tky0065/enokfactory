# Style itfun : écrire et mettre en scène

## Le ton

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

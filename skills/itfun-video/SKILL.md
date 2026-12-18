---
name: itfun-video
description: >-
  Produit une vidéo verticale drôle (Shorts, Reels, TikTok, 1 min à 1 min 30) sur l'informatique : dev, IA, DevOps, cybersécurité, cloud, data, vie de dev. Trois styles : sketch (défaut : sketch dialogué entre personnages cartoon 2D illustrés, vraies voix qui se répondent, montage hyperframes), cartoon (histoire racontée avec des stickmen du moteur) ou réaliste (scènes photo générées par IA et incrustations d'interface). Voix off, musique et bruitages inclus. À utiliser quand l'utilisateur demande une vidéo, un short, un reel, un TikTok, une vidéo humoristique ou de présentation sur un sujet tech, un outil ou un projet logiciel, ou veut « une vidéo dans ce style » à partir de références de Shorts.
---

# ITFUN-VIDEO — Shorts tech drôles et pros

Une vidéo = un dossier projet hors du dépôt (`$SCRATCH/itfun/<slug>/`). Les scripts sont dans `scripts/` à côté de ce fichier : on les lance par leur interpréteur, avec ce dossier projet en argument. Chaque étape produit un fichier ; on vérifie avant de passer à la suivante.

```
brief → script.txt → voice.mp3 → timeline.json → media/ → video.json → preview → video_silent.mp4 → music.wav → final.mp4
```

Le style **sketch** (défaut) suit son propre pipeline, décrit entièrement dans [references/sketch.md](references/sketch.md) : le lire et le suivre à la place des § 2 à 7 ci-dessous, qui ne concernent que les styles cartoon et réaliste. Le brief (§ 1) et la livraison (§ 8) restent communs.

## 1. Brief

À fixer avant d'écrire, en une seule question groupée seulement si c'est ambigu (sinon prendre le défaut et le dire) :

- **Style** : `sketch` (défaut), `cartoon` ou `réaliste`.
  - Sketch : un sketch dialogué entre 2 à 4 personnages illustrés en cartoon 2D expressif, avec une voix ElevenLabs par personnage, des silences comiques et un gag visuel, monté et rendu en local avec hyperframes. Images et bruitages coûtent des crédits ElevenLabs (environ 9 000 à 11 000 pour 75 s) : annoncer l'estimation et obtenir l'accord avant de générer. Détail : [references/sketch.md](references/sketch.md).
  - Cartoon : une petite histoire, toujours dans un format différent (procès, match commenté, documentaire, flash spécial…), qui fait passer une vraie info technique, avec des stickmen dessinés par le moteur. Ce style ne coûte aucun crédit d'image.
  - Réaliste : POV et galère de dev, sur photos IA et incrustations d'interface.
  - Détail des styles cartoon et réaliste : [references/style.md](references/style.md).
- **Sujet** : une situation drôle que tout le monde reconnaît. **Pas besoin d'une histoire vraie** : l'humour pur est le défaut. Si l'utilisateur veut une histoire vraie, chercher les faits sur le web, les vérifier sur une source fiable et finir sur un carton « Histoire vraie » qui cite la source.
- **Angle.** Sujet fourni : en cartoon, choisir le format qui sert le mieux ce sujet (voir § 2) ; en réaliste, la douleur que tout le monde reconnaît. Sujet absent : en proposer 3 tirés de [references/style.md](references/style.md).
- **But** : humour pur (défaut), humour qui apprend quelque chose, présentation d'un outil ou d'un projet.
- **Durée** : 60 à 90 s (défaut 75). **Langue** : français (défaut). **Format** : 9:16.
- **Budget de crédits**, si des scènes générées sont prévues (voir § 4).

Si l'utilisateur donne des Shorts de référence, les regarder avant d'écrire.
- **Fichier vidéo** : planche d'images avec `ffmpeg -i ref.mp4 -vf "fps=1,scale=160:-1,tile=12x6" -frames:v 1 planche.png`, puis outil Read. Les sous-titres incrustés donnent le récit.
- **Lien seul** : titre et description via l'oEmbed YouTube si le réseau le permet.

En tirer le rythme, le ton et la structure, puis adapter à l'informatique. Ne jamais recopier personnages, décors, marques ni répliques.

## 2. Script → `script.txt`

**Une ligne = une scène = 1 à 3 phrases parlées (3 à 5 s).** 16 à 24 lignes pour 60 à 90 s, soit environ 160 mots par minute. Structure et règles d'écriture : [references/style.md](references/style.md). En bref :

- **Cartoon : chaque histoire est différente.** Il n'y a pas de trame par défaut.
  1. Lire l'historique `~/.config/itfun-video/historique.md`, qui recense les vidéos déjà faites. S'il n'existe pas, le créer depuis le modèle [references/historique.md](references/historique.md).
  2. Qualifier le sujet (annonce, comparaison, astuce, incident, concept, histoire, vie de dev), puis choisir le format qui le sert le mieux dans le tableau « Adapter chaque choix au sujet » de [references/style.md](references/style.md), parmi ceux absents des 5 dernières vidéos.
  3. Déduire du sujet et du format tout le reste : personnages, voix narrative, décors, couleurs, accessoires, voix off, ambiance musicale et type de fin. Rien n'est repris de la vidéo précédente par habitude.
  4. Ne reprendre aucune réplique ni formule de l'historique (« Exprès. », « Son chef devient violet », « le journal titre », « Morale : », « partie deux »…).
  5. Annoncer dans le brief, en une ligne, le format et les choix qui en découlent.
- **Réaliste** :
  1. Hook POV qui fait mal.
  2. Escalade : chaque ligne empire la situation.
  3. Chute, puis CTA d'une ligne.

Les mots du script sont ceux des sous-titres. Écrire les sigles comme on veut les voir (`CI/CD`, `kubectl`) et donner leur prononciation dans `video.json > spoken` et dans le texte envoyé au TTS (« kube control », « CI CD »).

## 3. Voix off → `voice.mp3`

Ordre de préférence. Détails, coûts et pièges : [references/providers.md](references/providers.md).

1. **VoiceStudio auto-hébergé**, si `~/.config/itfun-video/voicestudio.env` existe (`VOICESTUDIO_URL`, `VOICESTUDIO_KEY`). Ce choix ne coûte aucun crédit.
   ```bash
   python3 scripts/voicestudio.py <projet>     # en arrière-plan : lent sur CPU
   ```
   - Une ligne de `script.txt` donne une génération, et chaque réplique est gardée dans `voix/` : une coupure reprend là où elle s'était arrêtée.
   - Le script produit directement `voice.mp3` et `words.json` (mots horodatés).
   - Voix par réplique et texte prononcé : `voices.json` (`{"default": "<voice_id>", "lines": {"3": {"voice": "…", "tts": "…"}}}`).
   - Voix disponibles : `GET /elevenlabs/v1/voices`.
   - Détails : [references/providers.md](references/providers.md).
2. **ElevenLabs** : `creative_list_voices` (langue `fr`, usage `social_media` ou `advertisement`) → une voix punchy → `creative_generate_speech`, modèle `eleven_v4`, `generations_count: 1`. On envoie tout le script en un appel, avec des lignes vides entre les scènes : les pauses servent à l'alignement.
3. **Higgsfield** `generate_audio` (modèle `seed_audio`), si ElevenLabs est indisponible.
4. Sans TTS : vidéo sans voix, sous-titres seuls. Dans ce cas, créer `voice.wav` muet de la durée voulue avec `ffmpeg -f lavfi -i anullsrc`, et fixer les temps à la main dans `words.json`.

Télécharger l'URL signée **exactement** telle que renvoyée (`master_url` complet, paramètres compris). Si l'hôte est bloqué, proposer de l'autoriser dans l'environnement.

## 4. Alignement → `timeline.json`

```bash
python3 scripts/align.py <projet>
```

Vérifier la sortie : chaque scène doit démarrer sur sa première phrase. Pour des sous-titres exacts, écrire `words.json` (`[{"w","s","e"}]`) avant de relancer, à partir du champ `words` que `creative_get_flow_run_status` renvoie avec la voix ElevenLabs (`text`→`w`, `start`→`s`, `end`→`e`), sinon d'une transcription (`creative_transcribe_audio`). Les jetons sans lettre (« : », « ! », « » ») sont ignorés et la ponctuation isolée du script est collée au mot voisin. Un mot du script compte autant de jetons que sa prononciation `spoken` (`.env` → `point env` = 2). Si les comptes diffèrent, `align.py` le signale et repasse sur les pauses.

## 5. Visuels

**Cartoon** : le moteur dessine personnages, décors en perspective et accessoires (`"style": "cartoon"` dans `video.json`), sans crédit. Pour plus de 3D :
- **Fonds 3D générés** (si l'utilisateur accorde un budget) : 3 à 6 images 9:16 pour les temps forts, réutilisées avec des cadrages différents. Prompt : « 3D cartoon render, Pixar-like stylized <lieu du sujet : stade, plateau télé, salle serveurs, tribunal…>, empty scene with no characters, strong perspective and depth, volumetric light, warm vivid colors, vertical frame. No text, no logos. » Les poser en `media` d'une scène **sans `set`**, avec `dim` 0,1 à 0,25, et les stickmen devant. Garder une zone calme en bas du cadre pour les personnages.
- **Sans budget** : décors en perspective du moteur (`stade`, `plateau`, `rue`, `serveurs`, `bureau`), personnages étagés en profondeur, caméra qui bouge à chaque scène. Règles dans [references/style.md](references/style.md) (« Profondeur et 3D », « Dynamisme »).
- Avant de proposer des fonds 3D, vérifier le solde (`balance` Higgsfield, `account_get_usage` ElevenLabs) et annoncer le coût.

**Réaliste** → `media/` : une image photoréaliste 9:16 par moment fort (hook, pic de l'escalade, chute) : 3 à 6 au total, réutilisées avec des cadrages différents. Prompts types et règles (sans texte lisible, sans logo ni personne réelle) : [references/style.md](references/style.md#prompts-visuels).

- **Estimer d'abord, puis annoncer le coût.** Au-delà de ce que l'utilisateur a approuvé, s'arrêter et lui demander.
- Images : Higgsfield `generate_image` (`model: "auto"`, environ 0,75 crédit, plan basic requis) ou ElevenLabs `creative_generate_image` (`bytedance-seedream-5-pro`, quota quotidien en plan gratuit). Si aucun fournisseur ne répond, réutiliser des images déjà générées qui collent au propos, ou s'en passer (fond animé + incrustations).
- Clips animés (optionnels, plus chers) : Higgsfield `generate_video` avec `grok_video_v15_lite`, 4 s, 720p, 9:16, la photo en `start_image`. Un ou deux clips suffisent : le hook et le climax.
- Si une génération échoue (quota), continuer avec ce qu'on a. Une scène sans média garde le fond animé.

## 6. Composition → `video.json`

Un objet par ligne du script, dans le même ordre. Chaque bloc apparaît **sur un mot prononcé** (`"at": "mot"`) : c'est ce qui donne le rythme. Schéma complet et exemples : [references/format.md](references/format.md).

- **Recette cartoon par scène** :
  - un décor (`set`) et un mouvement de caméra (`cam`) ;
  - 1 à 3 personnages (`char`), dont l'expression change sur le mot clé (`states`) ;
  - **un** accessoire qui porte l'info : `bubble`, `label`, `gauge`, `calendar`, `sign`, `newspaper` ou `fire`.
  - Garder les mêmes personnages (chapeau, couleur) d'un bout à l'autre. `impact` ou `alarm` sur le moment où tout casse.
  - Un mouvement de caméra différent d'une scène à l'autre (`zoom`, `x`, `y`, `rot`), au moins deux événements par scène, personnages étagés en profondeur, au plus une scène `uni`.
- **Recette réaliste par scène** :
  - un média en fond (optionnel) ;
  - **un** élément principal : titre, terminal, chat, carte, barres de CI, checklist, stats ou mème ;
  - un accent sur le mot fort.
  - `glitch` ou `flash` sur les retournements.

## 7. Prévisualiser, puis rendre

```bash
node scripts/render.js <projet> --preview 1.5,6,12,20,30,45,58
```

Prendre un instant par scène, peu après le mot clé. Assembler les `preview/t*.png` par 6 en 300×533 avec PIL : la `sheet.png` brute est trop petite pour juger. Regarder les planches (outil Read) et lire les `ERREURS PAGE`.

Corriger avant de rendre :
- tout mot introuvable ;
- tout texte qui déborde ou se chevauche ;
- tout visage caché par les sous-titres (zone y=1290–1460 en cartoon, à partir de y=1480 en réaliste) ;
- tout contraste insuffisant ;
- en cartoon : une suite de scènes plates ou figées (même décor, même cadrage, personnages immobiles alignés), ou plus d'une scène `uni`.

Ensuite seulement :

```bash
node scripts/render.js <projet>                 # environ 15 min pour 75 s (lancer en arrière-plan)
python3 scripts/music.py <projet> --mood tech   # tech | tension | chill
bash scripts/build.sh <projet> <slug>.mp4
```

## 8. Vérifier et livrer

- Extraire 6 à 8 images de la vidéo finale (`ffmpeg -ss`), les assembler côte à côte et les regarder. Contrôler aussi la durée et la présence de la piste audio (`ffprobe`).
- Envoyer le MP4 à l'utilisateur (outil d'envoi de fichier, affichage `render`).
- **Ne pas commiter** de vidéo ni de média dans le dépôt, sauf demande explicite.
- Ajouter une entrée à l'historique `~/.config/itfun-video/historique.md` : date, sujet, type de sujet, format, casting, voix narrative, voix off, couleurs, musique, décors, fin, et les répliques marquantes à ne plus réutiliser.
- Résumer : durée, voix choisie, format d'histoire, crédits dépensés par fournisseur, générations refusées, limites (par exemple « sous-titres alignés sur les pauses »).

## Erreurs fréquentes

| Symptôme | Cause | Correction |
|---|---|---|
| `mot introuvable: scene N` | `at` absent de cette ligne du script | Prendre un mot exact de la ligne N |
| Sous-titres collés ou chevauchés | Mot surligné agrandi | Ne pas ajouter de `transform` sur `.on` |
| Téléchargement 403 | URL signée retouchée | Réutiliser `master_url` à l'identique |
| Clip noir dans la vidéo | H.264 non lu par Chromium | `render.js` convertit en `.webm`, garder ffmpeg |
| Rendu très long | 30 i/s × capture | Lancer en arrière-plan, prévisualiser avant |
| Vidéo plate | Trop de texte, aucun média | Un élément par scène, des photos sur les temps forts |
| Fond noir ou faux en cartoon | Décor inconnu ou `set` mal écrit | Voir `décor inconnu` dans les erreurs ; noms dans format.md |
| Personnage invisible au début | `at` posé sur un mot tardif | Retirer `at` : il est alors là dès le début de la scène |
| Vidéo plate en cartoon | Aplats `uni`, zoom lent partout | Décors `stade` / `plateau` / `rue`, caméra variée, personnages étagés, fonds 3D si budget |
| `Playwright does not support chromium on mac13` | Chromium de Playwright trop récent pour macOS 13 | `render.js` se replie seul sur Google Chrome installé ; si Chrome manque aussi, l'installer |
| `Cannot find module 'playwright'` | Playwright installé sous un autre Node (nvm) | Lancer avec `NODE_PATH=<dossier node_modules qui contient playwright>`, par exemple `NODE_PATH=/usr/local/lib/node_modules node scripts/render.js …` |
| `ffmpeg not found` | ffmpeg absent | Binaires statiques macOS : `https://evermeet.cx/ffmpeg/ffmpeg-<version>.zip` et `ffprobe-<version>.zip` dans `~/.local/bin` |

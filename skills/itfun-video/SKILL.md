---
name: itfun-video
description: >-
  Produit une courte vidéo verticale (Shorts, Reels, TikTok, 30 à 90 s) drôle et rythmée sur l'informatique : dev, IA, DevOps, cybersécurité, cloud, data, vie de dev. Elle comprend une voix off, des sous-titres mot à mot, des scènes photoréalistes générées par IA, des incrustations d'interface (terminal, Slack, PR, alertes), de la musique et des bruitages. À utiliser quand l'utilisateur demande une vidéo, un short, un reel, un TikTok, une vidéo humoristique ou de présentation sur un sujet tech, un outil ou un projet logiciel, ou veut « une vidéo dans ce style » à partir de références de Shorts.
---

# ITFUN-VIDEO — Shorts tech drôles et pros

Une vidéo = un dossier projet hors du dépôt (`$SCRATCH/itfun/<slug>/`). Les scripts sont dans `scripts/` à côté de ce fichier : on les lance par leur interpréteur, avec ce dossier projet en argument. Chaque étape produit un fichier ; on vérifie avant de passer à la suivante.

```
brief → script.txt → voice.mp3 → timeline.json → media/ → video.json → preview → video_silent.mp4 → music.wav → final.mp4
```

## 1. Brief

À fixer avant d'écrire, en une seule question groupée seulement si c'est ambigu (sinon prendre le défaut et le dire) :

- **Sujet et angle drôle.** Sujet fourni : chercher la douleur que tout le monde reconnaît. Sujet absent : en proposer 3 tirés de [references/style.md](references/style.md).
- **But** : humour pur (défaut), présentation d'un outil ou d'un projet, ou explication express.
- **Durée** : 45 à 75 s (défaut 60). **Langue** : français (défaut). **Format** : 9:16.
- **Budget de crédits**, si des scènes générées sont prévues (voir § 4).

Si l'utilisateur donne des Shorts de référence, en tirer le rythme, le ton et la structure (titre et description via l'oEmbed YouTube si le réseau le permet), puis l'adapter à l'informatique. Ne jamais recopier personnages, marques ni répliques.

## 2. Script → `script.txt`

**Une ligne = une scène = 1 à 3 phrases parlées (4 à 7 s).** 9 à 14 lignes pour 60 s, soit environ 150 mots par minute. Structure et règles d'écriture : [references/style.md](references/style.md). En bref :

1. **Hook (0–2 s)** : une situation ou une question qui fait mal (« POV : tu push en prod un vendredi à 17 h 58. »).
2. **Escalade (3 à 6 beats)** : chaque scène empire la situation ou ajoute un twist ; termes techniques exacts.
3. **Chute** : punchline ou retournement, puis 1 ligne de CTA (abonne-toi, lien, commande d'install).

Les mots du script sont ceux des sous-titres. Écrire les sigles comme on veut les voir (`CI/CD`, `kubectl`) et donner leur prononciation dans `video.json > spoken` et dans le texte envoyé au TTS (« kube control », « CI CD »).

## 3. Voix off → `voice.mp3`

Ordre de préférence. Détails, coûts et pièges : [references/providers.md](references/providers.md).

1. **ElevenLabs** : `creative_list_voices` (langue `fr`, usage `social_media` ou `advertisement`) → une voix punchy → `creative_generate_speech`, modèle `eleven_v4`, `generations_count: 1`. On envoie tout le script en un appel, avec des lignes vides entre les scènes : les pauses servent à l'alignement.
2. **Higgsfield** `generate_audio` (modèle `seed_audio`), si ElevenLabs est indisponible.
3. Sans TTS : vidéo sans voix, sous-titres seuls. Dans ce cas, créer `voice.wav` muet de la durée voulue avec `ffmpeg -f lavfi -i anullsrc`, et fixer les temps à la main dans `words.json`.

Télécharger l'URL signée **exactement** telle que renvoyée (`master_url` complet, paramètres compris). Si l'hôte est bloqué, proposer de l'autoriser dans l'environnement.

## 4. Alignement → `timeline.json`

```bash
python3 scripts/align.py <projet>
```

Vérifier la sortie : chaque scène doit démarrer sur sa première phrase. Pour des sous-titres exacts, écrire `words.json` (`[{"w","s","e"}]`) avant de relancer, à partir du champ `words` que `creative_get_flow_run_status` renvoie avec la voix ElevenLabs (`text`→`w`, `start`→`s`, `end`→`e`), sinon d'une transcription (`creative_transcribe_audio`). Les jetons sans lettre (« : », « ! », « » ») sont ignorés et la ponctuation isolée du script est collée au mot voisin. Un mot du script compte autant de jetons que sa prononciation `spoken` (`.env` → `point env` = 2). Si les comptes diffèrent, `align.py` le signale et repasse sur les pauses.

## 5. Scènes réalistes → `media/`

Une image photoréaliste 9:16 par moment fort (hook, pic de l'escalade, chute) : 3 à 6 au total, réutilisées avec des cadrages différents. Prompts types et règles (sans texte lisible, sans logo ni personne réelle) : [references/style.md](references/style.md#prompts-visuels).

- **Estimer d'abord, puis annoncer le coût.** Au-delà de ce que l'utilisateur a approuvé, s'arrêter et lui demander.
- Images : Higgsfield `generate_image` (`model: "auto"`, environ 0,75 crédit, plan basic requis) ou ElevenLabs `creative_generate_image` (`bytedance-seedream-5-pro`, quota quotidien en plan gratuit). Si aucun fournisseur ne répond, réutiliser des images déjà générées qui collent au propos, ou s'en passer (fond animé + incrustations).
- Clips animés (optionnels, plus chers) : Higgsfield `generate_video` avec `grok_video_v15_lite`, 4 s, 720p, 9:16, la photo en `start_image`. Un ou deux clips suffisent : le hook et le climax.
- Si une génération échoue (quota), continuer avec ce qu'on a. Une scène sans média garde le fond animé.

## 6. Composition → `video.json`

Un objet par ligne du script, dans le même ordre. Chaque bloc apparaît **sur un mot prononcé** (`"at": "mot"`) : c'est ce qui donne le rythme. Schéma complet et exemple : [references/format.md](references/format.md).

Recette par scène : un média en fond (optionnel), **un** élément principal (titre, terminal, chat, carte, barres de CI, checklist, stats, mème), un accent sur le mot fort. Mettre `glitch` ou `flash` sur les retournements, et `flash` sur le logo ou la chute.

## 7. Prévisualiser, puis rendre

```bash
node scripts/render.js <projet> --preview 1.5,6,12,20,30,45,58
```

Regarder `preview/sheet.png` (outil Read) et lire les `ERREURS PAGE`. Corriger tout mot introuvable, tout texte qui déborde ou passe sous les sous-titres (zone du bas à partir de y=1480), tout contraste insuffisant. Ensuite seulement :

```bash
node scripts/render.js <projet>                 # environ 15 min pour 75 s (lancer en arrière-plan)
python3 scripts/music.py <projet> --mood tech   # tech | tension | chill
bash scripts/build.sh <projet> <slug>.mp4
```

## 8. Vérifier et livrer

- Extraire 6 à 8 images de la vidéo finale (`ffmpeg -ss`), les assembler côte à côte et les regarder. Contrôler aussi la durée et la présence de la piste audio (`ffprobe`).
- Envoyer le MP4 à l'utilisateur (outil d'envoi de fichier, affichage `render`).
- **Ne pas commiter** de vidéo ni de média dans le dépôt, sauf demande explicite.
- Résumer : durée, voix choisie, crédits dépensés par fournisseur, générations refusées, limites (par exemple « sous-titres alignés sur les pauses »).

## Erreurs fréquentes

| Symptôme | Cause | Correction |
|---|---|---|
| `mot introuvable: scene N` | `at` absent de cette ligne du script | Prendre un mot exact de la ligne N |
| Sous-titres collés ou chevauchés | Mot surligné agrandi | Ne pas ajouter de `transform` sur `.on` |
| Téléchargement 403 | URL signée retouchée | Réutiliser `master_url` à l'identique |
| Clip noir dans la vidéo | H.264 non lu par Chromium | `render.js` convertit en `.webm`, garder ffmpeg |
| Rendu très long | 30 i/s × capture | Lancer en arrière-plan, prévisualiser avant |
| Vidéo plate | Trop de texte, aucun média | Un élément par scène, des photos sur les temps forts |

# Fournisseurs : voix, images, clips

Toujours : **estimer avant de générer** (`estimate_only` / `estimate_*_cost`), annoncer le coût, ne jamais relancer un appel de génération pour « réessayer » (chaque appel est facturé). Les connecteurs disponibles varient selon la session : chercher les outils (`ToolSearch`) avant de déclarer un fournisseur indisponible.

## Voix off

| Fournisseur | Appel | Coût indicatif | Notes |
|---|---|---|---|
| VoiceStudio (auto-hébergé, OmniVoice) | `scripts/voicestudio.py <projet>` → `POST /elevenlabs/v1/text-to-speech/{voice_id}/with-timestamps` (JSON `text`, `language_code: "fr"`, en-tête `Authorization: Bearer <clé>`) | 0 crédit | Config dans `~/.config/itfun-video/voicestudio.env`. Renvoie `audio_base64` et l'alignement par caractère, comme ElevenLabs. Sur un serveur sans GPU, compter environ 2 min par réplique une fois le modèle chargé, soit 20 à 40 min pour 60 s, plus 5 à 30 min si le modèle doit se recharger. Lancer en arrière-plan avec `caffeinate -i` (macOS) : une mise en veille coupe la connexion. Une seule génération à la fois : ne jamais lancer de test en parallèle, car il passe devant. Le serveur abandonne un calcul au-delà d'environ 600 s : garder des répliques courtes. Balises : `[laughter]`, `[sigh]`, `[surprise-oh]`. Voix : `default`, ou un profil cloné (`/profiles`, référence de 20 s au maximum). |
| ElevenLabs | `creative_list_voices` (`languages:["fr"]`, `use_cases:["social_media"]`) puis `creative_generate_speech` (`eleven_v4`, `generations_count: 1`) | ≈ 1 200 crédits / 70 s | Voix « punchy » pour Shorts. Poll `creative_get_flow_run_status`. |
| Higgsfield | `generate_audio` (`model: "seed_audio"`, `voice_type: "preset"`, voix via `list_voices`) | voir `estimate_audio_cost` | Alternative si ElevenLabs absent. |

Le TTS lit le texte tel quel : remplacer dans le texte envoyé les sigles par leur prononciation (`kubectl` → « kube control », `SQL` → « S Q L » ou « sequel », `/enok` → « slash énok »), et garder la forme écrite dans `script.txt`.

## Transcription (sous-titres exacts, optionnel)

La voix VoiceStudio (`voicestudio.py` écrit `words.json`) et la voix ElevenLabs arrivent déjà avec leurs mots horodatés (champ `words` de `creative_get_flow_run_status`) : les recopier dans `words.json` suffit. Sinon, ElevenLabs `creative_transcribe_audio` (`eleven_scribe_v1`, `connect_from` = nœud audio de la même flow) renvoie des mots horodatés → `words.json`. Si le service est saturé, ne pas réessayer en boucle : `align.py` sans `words.json` suffit.

## Images photoréalistes (9:16)

| Fournisseur | Appel | Coût indicatif |
|---|---|---|
| Higgsfield | `generate_image` `{model:"auto", aspect_ratio:"9:16", prompt}` ; plusieurs prompts : `generate_image_batch` puis `jobs_wait` | ≈ 0,75 crédit / image, **plan payant (basic) requis** : en plan gratuit, refus « Requires basic plan or higher » |
| ElevenLabs | `creative_add_flow_node` (`image-generation`, `bytedance-seedream-5-pro`, `{"aspect_ratio":"9:16","resolution":"2K"}`) × N, puis `creative_run_flow_nodes` `generations_count:1` | ≈ 820 crédits / image ; plan gratuit : quota d'images par jour |

## Clips vidéo (image → vidéo)

Higgsfield `generate_video` : `{model:"grok_video_v15_lite", aspect_ratio:"9:16", duration:4, resolution:"720p", prompt:"<mouvement de caméra + action>", medias:[{role:"start_image", value:<job_id de l'image ou media_id>}]}`, environ 4 crédits. Le modèle par défaut (`auto` → Seedance) coûte bien plus cher (≈ 35 crédits / 5 s). Pour un clip, décrire **le mouvement**, pas l'image. Indiquer `media.src` vers le `.mp4` : `render.js` le convertit en `.webm`.

## Télécharger les fichiers

- Utiliser l'URL de téléchargement complète renvoyée (`master_url`, `full_res_url`, `url`) **sans rien modifier** : retirer ou réordonner un paramètre casse la signature (403).
- Hôtes à autoriser si le réseau est restreint : `elevenlabsusercontent.com` (ElevenLabs), le CDN indiqué dans l'URL Higgsfield. Proposer la modification de l'environnement à l'utilisateur ; ne jamais contourner un refus.
- Convertir les PNG lourds : `ffmpeg -i x.png -q:v 3 x.jpg`.

## Plan B sans génération

Aucune image possible : la vidéo reste « pro » avec le fond animé (grille, halos) et les incrustations d'interface. Aucune voix possible : sous-titres seuls, `voice.wav` muet de la bonne durée, temps écrits à la main dans `words.json`.

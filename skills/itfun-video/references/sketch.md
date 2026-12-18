# Style sketch : dialogue illustré (défaut)

Un sketch de bureau ou de la vie tech, joué par 2 à 4 personnages dessinés en cartoon 2D expressif (aplats, contour noir épais), avec de vraies voix qui se répondent. Pas de narrateur. Dure de **60 à 90 s** (défaut 75). C'est le style par défaut : les vidéos stickman ont été jugées pas drôles (humour, visuel, voix, sujet).

Le sujet n'a **pas besoin d'être une histoire vraie** : une situation que tout le monde reconnaît suffit (le ticket « petit changement rapide », le daily qui dure, le client qui veut « un site comme Amazon »). Si le sketch s'inspire d'un fait réel, vérifier chaque fait sur une source fiable et finir sur un carton « Histoire vraie » qui donne la source en une ligne.

Outils : ElevenLabs (voix, images, bruitages) et **hyperframes** en local pour le montage et le rendu. Aucun autre service payant.

```
brief → SCRIPT.md → voix (1 génération par personnage) → voix/lines.json → splice.py → assets/audio/dialogue.mp3 + voix/timing.json
      → planche de personnages → plans 9:16 (référence = planche) → bruitages → sources/gen.py → index.html
      → check → snapshot (planches) → storyboard + preview → accord → render
```

## 1. Écrire le sketch → `SCRIPT.md`

Tableau `# | Qui | Réplique | Notes de jeu`, plus les silences notés `— (silence 1,2 s, Léa boit une gorgée)`.

- **22 à 32 répliques pour 60 à 90 s**, phrases courtes et parlées (« T'as la procédure ? », « Euh. Un peu plus. »). Aucune phrase écrite comme un texte.
- **Ce qui fait rire** (testé et validé) :
  - une situation que tout le spectateur reconnaît, dans un lieu banal ;
  - le contraste : un personnage qui panique face à deux personnages calmes, pince-sans-rire ;
  - la **répétition à l'identique** (« Tout est vert. » / « Tout est vert ? » / « Tout est vert. ») ;
  - les **silences** : une gorgée de café après la bêtise, une pause avant la chute ;
  - une réplique dite **à deux en même temps**, à plat ;
  - un **gag visuel** qui montre la cause (une carte « statut-rouge.png, introuvable » posée sur l'écran) ;
  - une chute courte qui retourne le problème (« …On tweete ? »).
- Pas de narrateur, pas de morale, pas de « abonne-toi ». Un carton final seulement si l'histoire est vraie ou si le format l'appelle.
- Pour 75 s, prévoir 3 ou 4 escalades au lieu d'une : chaque tentative de solution empire la situation.
- Personnages inventés, jamais une personne réelle. Une entreprise réelle n'apparaît que dans une histoire vraie vérifiée.
- **Casting aux origines variées** : pas uniquement des personnages blancs. Mélanger naturellement les origines et couleurs de peau (noir, maghrébin, asiatique, métis, blanc…), sans cliché ni rôle lié à l'origine, et l'écrire explicitement dans chaque prompt d'image (« dark brown skin », « North African », « East Asian »…).
- Les sigles s'écrivent comme on veut les lire et se prononcent dans le texte envoyé au TTS (`S3` → « S trois »).

## 2. Voix → `voix/`

- Une voix par personnage via `creative_list_voices` (français). Exemples qui marchent : Lucien `SFB33nwu9KAKT7Dy3QNg` (sec, pince-sans-rire), Nathalie `vJIkU9VKgBTSARRTRRcn` (rauque, blasée), Aurélie `qaBJ6hBx6hjpiLFDX16U` (vive), Nathan `Ayvd8fDj52DfUWXZeAFe`, Mylène `WQKwBV2Uzw1gSGr69N8I`, Corinne `b9MUGtGAP6nQ8OvTjnzf`. Vérifier qu'elles existent toujours.
- **Une génération par personnage** (`creative_generate_speech`, `eleven_v4`, `generations_count: 1`) avec toutes ses répliques dans l'ordre, **séparées par une ligne vide**. Pas de balises d'émotion : la ponctuation suffit (points, « … », « ? »). Coût : environ 60 à 140 crédits par personnage.
- Télécharger `master_url` tel quel, convertir en WAV mono 44,1 kHz (`ffmpeg -i S.mp3 -ac 1 -ar 44100 S.wav`).
- Écrire `voix/lines.json` à partir du champ `words` du statut : `{"S": [[["Bon.",0,0.56],["La",0.6,0.64],…], …], "L": […]}`, une liste par réplique, dans l'ordre. Coller la ponctuation isolée au mot voisin et écrire les mots comme dans les sous-titres (`S3`, et non `S` `trois`).
- Monter le dialogue :
  ```bash
  python3 scripts/sketch/splice.py <projet> "S,L,S,L,S,N,…,S+L,N,L" "0.6,0.35,0.3,1.6,…"
  ```
  1er argument : l'ordre des répliques (`S+L` = dites ensemble). 2e argument : le silence avant chaque réplique, en secondes. Repères : 0,3 à 0,45 s entre deux répliques, 1 à 1,6 s pour un silence comique, 0,15 s pour une réplique à deux. Sorties : `assets/audio/dialogue.mp3` et `voix/timing.json` (début et fin de chaque réplique, mots horodatés).
- Vérifier le montage en le retranscrivant (faster-whisper, ou `creative_transcribe_audio`) : chaque réplique entière, aucune coupée.

## 3. Images → `assets/img/`

Flux ElevenLabs (`creative_create_flow`), modèle `gemini-3-pro-image` (garde les personnages d'une image à l'autre).

1. **Planche de personnages** en 16:9, 2K (environ 610 crédits) : les personnages en pied, de face, côte à côte, chacun avec 3 expressions. Prompt : « Character model sheet for a 2D hand-drawn cartoon comedy short, flat colors, thick clean black outlines, expressive faces, modern adult-animation style… <description précise de chaque personnage : origine et couleur de peau, coiffure, lunettes, vêtements, accessoire fétiche>. No text, no labels, no logos. » La montrer avant de continuer.
2. **Plans** en 9:16, 2K (environ 915 crédits chacun) : un nœud par plan, la planche branchée en référence (`connect_from` = nœud de la planche). Prompt : « Use the attached character sheet: keep exactly the same characters, outfits, colors and the same 2D hand-drawn cartoon style… Vertical 9:16 frame. <action, cadrage, expressions, lumière>. Faces in the upper half. No readable text, no logos. » Lancer tous les plans dans un seul `creative_run_flow_nodes`.
   - 6 images pour 50 s, **8 à 10 pour 60 à 90 s**. Une même image sert plusieurs plans grâce aux recadrages (gros plan sur chaque visage, plan large).
   - Prévoir : le plan d'ouverture, un gros plan par personnage, le moment où tout bascule (couleur forte), le gag visuel, la chute.
3. Estimer avec `estimate_only` et annoncer le total avant de lancer. Budget type : 6 500 crédits pour 50 s, environ 9 000 à 11 000 pour 75 s.
4. Réduire en JPG 1440 px de large (`ffmpeg -i s1.png -vf scale=1440:-1 -q:v 3 s1.jpg`), ranger les PNG dans `sources/`.

## 3 bis. Personnages qui parlent et bougent (recommandé, moins cher)

Plutôt que des plans figés, on anime des personnages détourés. C'est la version que l'utilisateur a préférée (« un site comme Amazon », décembre 2026). Coût : environ 3 100 crédits pour 85 s.

1. **Planches de poses** (`gemini-3-pro-image`, 3:2, 2K, environ 610 crédits chacune), une par personnage : « Pose sheet… ONE character only, <description : origine et couleur de peau, coiffure, vêtements>. Show him 6 times in a 3 columns x 2 rows grid, waist-up, front facing, all at exactly the same size and scale, each pose well separated… 1) … 6) … IMPORTANT: in every pose his mouth is drawn as a small, short, closed line (no open mouths). Background: perfectly flat pure chroma-key green (#00FF00), no shadows… No green on the character. No text. » Choisir 6 poses qui jouent : écoute polie, sceptique bras croisés, se pince le nez, explique main ouverte, regard vide, mains sur la tête ; pour l'autre : mains jointes, compte sur ses doigts, bras grands ouverts, doigt pointé, perplexe, pouces levés.
2. **Décors** sans personnage (4:3, 1K, environ 610 crédits chacun), un par lieu, zone calme au centre et en bas.
3. **Détourer et découper** en local, gratuit : `uv run --with pillow --with numpy python scripts/sketch/cutout.py sources/poses_x.png assets/chars/x` → `x1.png` … `x6.png`.
4. **Placer les bouches** : repérer le centre de chaque bouche (planche de contrôle quadrillée), puis vérifier avec `scripts/sketch/mouths.py '{"x1":[mx,my,mw,pw],…}' controle.png assets/chars`. Le pansement couleur peau (largeur `pw`) doit couvrir toute la bouche dessinée ; ajuster jusqu'à ce qu'aucun trait ne dépasse. Ranger les valeurs dans `sources/mouths.json`. `mouths.py` imprime la couleur de peau mesurée de chaque pose : la reporter dans `SKIN` de `gen.py` pour que le pansement se fonde dans la peau, quelle qu'elle soit.
5. **Montage** : `cp scripts/sketch/gen_anime_exemple.py <projet>/sources/gen.py` et adapter. Il fournit :
   - un rig par personnage (position, rebond, inclinaison > pop > respiration > 6 poses), aligné sur la bouche ;
   - la bouche : ellipse sombre dont `scaleY` suit le volume de la réplique de ce personnage (20 i/s, lu dans `voix/dialogue.wav`), fermée en trait entre les répliques ;
   - la liste `P` des changements de pose `(temps, perso, pose)`, calée sur `wt(n, "mot")` ;
   - des rebonds sur les mots de 5 lettres et plus ou avec « ! », une inclinaison par réplique et une respiration continue ;
   - un cadre de visio (deux fenêtres, contour vert sur celui qui parle), des gros plans plein écran sur les répliques chocs, un zoom lent pendant les silences comiques, un élément qui s'accumule (bloc-notes), un objet qui traverse (drone) et une chute en surimpression ;
   - des sous-titres en morceaux de 6 mots au plus, jamais plus de deux lignes.
6. Musique douce en boucle (`eleven_text_to_sound_v3`, `loop: true`, 20 s, bouclée avec `ffmpeg -stream_loop`) coupée net sur les silences comiques, avec record scratch, grillon (l'amplifier de +12 dB), buzzer, « dun dun dun » et trombone triste.

## 4. Bruitages → `assets/audio/`

`eleven_text_to_sound_v3` (2 à 50 crédits chacun) : une ambiance calme, une ambiance de chaos, et 3 ou 4 sons ponctuels liés à une action visible (touche Entrée, gorgée, alerte, porte). Pas de musique par défaut : le silence et les ambiances servent le comique. Caler chaque son sur sa première attaque : `npx hyperframes audio <fichier> --json` → `onsets.events[].t` (ffprobe dans le PATH).

## 5. Montage hyperframes

```bash
npx hyperframes init <slug> --skip-skills --skill=hyperframes      # puis lire le skill /hyperframes
cp scripts/sketch/gen_exemple.py <projet>/sources/gen.py              # adapter SHOTS, textes, sons
python3 sources/gen.py && npx hyperframes check
```

`gen_exemple.py` lit `voix/timing.json` et écrit `index.html` en 1080×1920 :
- **Plans** (`SHOTS`) : `(id, image, début, fin, caméra départ, caméra arrivée, ease)`. `cam(fx, fy, échelle)` amène le point (fx, fy) de l'image, en fractions, à y = 560 px, au-dessus des sous-titres. Couper sur les répliques : en général un plan par réplique, un gros plan sur celui qui parle ou sur celui qui réagit.
- **Mouvements** : une poussée lente par plan, un coup de zoom sur le mot fort, un tremblement de 0,7 s et un flash au moment où tout casse.
- **Sous-titres** : une réplique à la fois, nom du locuteur coloré au-dessus, mots qui s'allument au fil de la voix, bloc à y = 1150, marges 130 / 200 px (zone sûre TikTok). Chaque sous-titre disparaît avant le plan suivant (fin de réplique + 0,6 s au plus).
- **Cartes** : repère d'ouverture (lieu, heure), gag visuel, carton final. Style papier : fond #fff8ec, bordure noire de 6 px, ombre pleine décalée de 10 px.
- **Sons** : dialogue à volume 1, ambiances entre 0,15 et 0,22, durée de clip égale à la durée du fichier.

## 6. Vérifier, storyboard, rendu

1. `npx hyperframes check` : zéro erreur. Les avertissements de structure (sous-compositions) sont acceptés. Traiter les sous-titres hors zone sûre, les contrastes et les lignes lues trop vite.
2. `npx hyperframes snapshot --at <un instant par plan> --no-end -o boards/stills`, puis lire les `contact-sheet-*.jpg`. Corriger :
   - un visage ou une bouche sous un sous-titre ou une carte ;
   - un sous-titre qui déborde sur le plan suivant ;
   - un texte coupé ou sur deux lignes sans raison ;
   - deux plans de suite avec le même cadrage.
3. Écrire `boards/storyboard.html` et `STORYBOARD.md`, lancer `npx hyperframes preview --background`, donner le lien et **attendre l'accord**.
4. Rendu : `npx hyperframes render -q delivery -o <dossier>/videos/<slug>.mp4` en arrière-plan (ffmpeg dans le PATH). Vérifier la durée et la piste audio avec `ffprobe`.
5. Historique `~/.config/itfun-video/historique.md` : sujet, casting, voix, gags et répliques à ne plus réutiliser.

# `video.json` : schéma

```jsonc
{
  "brand": "Dev<span class='acc'>Fun</span>",   // HTML en haut à gauche (omis = rien)
  "handle": "#dev #devops",                   // en haut à droite
  "theme": { "acc": "#ff6b1a", "acc2": "#ffc53d" },  // variables CSS : bg acc acc2 cy ok red mut card line
  "lead_in": 0.35,      // s avant le début de la voix
  "tail": 3.2,          // s après la fin de la voix
  "caption_words": 3,   // mots par sous-titre ; "captions": false pour les masquer
  "grid": true,         // grille animée au sol
  "spoken": { "kubectl": "kube control" },    // prononciation, pour estimer les durées
  "style": "cartoon",   // décors + personnages dessinés, sous-titres d'un mot, coupes franches (omis = réaliste)
  "caption_style": "word",  // "word" (1 mot, défaut cartoon) ou "block" (3 mots en majuscules, défaut réaliste)
  "scenes": [ /* une entrée par ligne de script.txt, même ordre */ ]
}
```

## Scène

```jsonc
{
  "media": { "src": "media/hook.jpg", "zoom": [1.02, 1.18], "pan": [0, -3], "blur": 0, "dim": 0.15, "rate": 1 },
  "flash": false, "glitch": false, "impact": false,   // effets à l'entrée de la scène (+ bruitage)
  "justify": "center",                                // ou "flex-start" pour remonter les blocs
  "blocks": [ /* 1 à 3 blocs */ ]
}
```

`media.src` est relatif au dossier projet : image (`.jpg`, `.png`) ou clip (`.mp4`, `.webm`). `dim` va de 0 à 1 et assombrit le média. `blur` en px floute un fond rejoué.

## Blocs

Chaque bloc ou élément accepte `"at"` (un mot de **cette** ligne du script, ou un nombre de secondes depuis le début de la scène) et `"fx"` (`up`, `left`, `right`, `pop`, `slam`, `zoom`, `fade`, `show`, `none`). Le HTML est autorisé dans `html` ; classes de couleur disponibles : `acc acc2 cy ok red mut mono`.

| type | Champs | Défaut fx |
|---|---|---|
| `title` | `html` | up |
| `big` | `html` (énorme, majuscules) | slam |
| `sub` | `html` | up |
| `tag` | `text` (badge) | pop |
| `meme` | `html` (texte façon mème) | slam |
| `emoji` | `text` (attention : police emoji parfois absente, préférer du texte ou du SVG) | pop |
| `pills` | `items:[{text|html, at}]`, `shake_at` | pop |
| `terminal` | `title`, `lines:[{prompt, text, at, color, type:false?, dur}]` (tapé lettre par lettre sauf `type:false`) | up |
| `chat` | `items:[{who, text|html, side:"r"?, at}]` | left/right |
| `card` | `kicker`, `html` | up |
| `checklist` | `items:[{text|html, at, ko?}]` | step |
| `bars` | `items:[{label, at, dur, stop, ko, done, fail}]` (progression de `at` sur `dur` s jusqu'à `stop` %) | left |
| `stats` | `items:[{value, label, color, at}]` | pop |
| `html` | `html` libre | up |

La zone utile va de y=160 à y=1460 ; les sous-titres occupent y=1480 à 1760. Pas plus de 3 blocs par scène.

## Mode cartoon

Champs de scène en plus :

```jsonc
{
  "set": "bureau",                 // bureau | nuit | serveurs | dehors | reunion | stade | plateau | rue | uni ; ou {"name":"serveurs","alarm":true}
                                   // {"name":"stade","color":"#f46623","color2":"#00add8"} (couleurs des panneaux)
                                   // {"name":"plateau","color":"#7b5cff","color2":"#ff3d81"} (écran géant, projecteurs, sol brillant)
                                   // {"name":"rue","night":true} (rue en perspective, de jour ou de nuit)
                                   // {"name":"uni","color":"#ffb347","color2":"#ff4d3d"} (dégradé + halo + sol en perspective)
  "cam": { "zoom": [1.0, 1.12], "x": [0, -40], "y": [0, 0], "rot": [-2, 1], "origin": "50% 60%" },  // mouvement sur toute la scène ; rot = inclinaison en degrés
  "impact": true,                  // secousse à l'entrée + bruitage
  "alarm": true                    // halo rouge qui pulse (incident)
}
```

Tous les décors ont un vignettage (bords assombris) et les personnages ont un volume (reflet, ombre portée sur la tête et la veste, ombre au sol) : c'est automatique.

Tout bloc qui a `x`/`y` est posé dans le décor : `x` est le centre horizontal. `y` est le **bas** pour `char`, `bubble`, `sign` et `fire` (les pieds, la pointe de la bulle), le **centre** pour les autres. Options de placement : `size` (échelle), `rot` (degrés), `z` (ordre d'empilement). Un bloc sans `x`/`y` reste dans la colonne centrale comme en mode réaliste.

| type | Champs | Défaut fx |
|---|---|---|
| `char` | `x`, `y` (pieds, ≈1640), `h` (taille en px, défaut 760), `hat` (`hair` `messy` `bowler` `top` `cap` `beanie` `hard` `headset` `none`), `hat_color`, `hood` (couleur de capuche), `hoodie`, `coat`, `tie`, `skin`, `glasses`, `flip`, `face`, `arms`, `anim`, `enter` (`left` `right` `drop` `pop`), `move` (`{to, at, dur}`), `states` (`[{at, face, arms, anim, shake}]`) | apparaît à `at` |
| `bubble` | `text`/`html`, `tail` (position de la pointe en %, 50 = centre) | pop |
| `label` | `text`/`html`, `color` : gros texte à contour noir | slam |
| `gauge` | `label`, `from`, `to`, `max` (fond de jauge), `unit`, `hot` (seuil rouge), `dur`, `start_at` | pop |
| `calendar` | `months` (liste de libellés, mois ou années), `step` (s par page) | pop |
| `sign` | `text`/`html` : panneau sur poteau | pop |
| `newspaper` | `masthead`, `date`, `html` (la une), `pic_char` (un personnage dessiné en photo) | spin |
| `fire` | — (flammes animées) | pop |

Visages (`face`) : `neutral` `smug` `happy` `angry` (tête violette + fumée) `shocked` `worried` (sueur) `sad` `cool` (lunettes noires) `think` `lol` `sleep` (zzz). Bras (`arms`) : `down` `up` `point` `hips` `cross` `type` `wave` `facepalm`. Attitudes (`anim`) : `bob` (défaut) `talk` `hop` `tremble` `none`. `shake: true` dans un état = secousse de colère.

### Exemple cartoon (1 scène)

Exemple de mécanique seulement : le format, les personnages et les répliques se choisissent pour chaque sujet (voir style.md).

```json
{ "set": { "name": "plateau", "color": "#7b5cff", "color2": "#ff3d81" }, "cam": { "zoom": [1.3, 1.0], "rot": [2, 0], "origin": "50% 62%" },
  "blocks": [
    { "type": "char", "x": 300, "y": 1700, "h": 800, "hat": "headset", "coat": "#2c3e50", "glasses": true, "face": "happy", "z": 3,
      "states": [ { "at": "panne", "face": "shocked", "arms": "up", "anim": "hop" } ] },
    { "type": "char", "x": 820, "y": 1540, "h": 520, "hat": "hard", "hat_color": "#ffb020", "coat": "#4a5568", "face": "worried", "flip": true, "z": 1,
      "enter": "right", "at": "terrain", "move": { "to": 700, "at": "panne", "dur": 0.8 } },
    { "type": "bubble", "x": 700, "y": 1000, "text": "Le DNS ne répond plus !", "tail": 70, "at": "panne" }
  ] }
```

## Exemple (2 scènes)

script.txt :
```
POV : vendredi, 17 h 58. Tu tapes git push.
La CI démarre. Tests… rouges.
```

```json
{
  "brand": "Dev<span class='acc'>Fun</span>",
  "scenes": [
    { "media": { "src": "media/friday.jpg", "zoom": [1.0, 1.15] },
      "blocks": [
        { "type": "tag", "text": "vendredi 17:58", "at": "vendredi," },
        { "type": "terminal", "title": "~/api", "lines": [ { "prompt": "$ ", "text": "git push origin main", "at": "git" } ] }
      ] },
    { "glitch": true,
      "blocks": [
        { "type": "bars", "items": [ { "label": "CI · tests", "at": "démarre.", "dur": 1.6, "stop": 64, "ko": true, "fail": "✕ 3 failed" } ] },
        { "type": "big", "html": "<span class='red'>rouge.</span>", "at": "rouges." }
      ] }
  ]
}
```

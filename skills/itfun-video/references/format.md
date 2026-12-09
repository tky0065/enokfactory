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

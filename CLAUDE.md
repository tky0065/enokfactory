# EnokFactory — conventions du dépôt

Dépôt de skills (format Agent Skills : `skills/<nom>/SKILL.md`). Tout est rédigé en **français**.

## Structure

- `skills/<nom>/SKILL.md` : un skill par dossier, `name` du frontmatter = nom du dossier.
- `skills/<nom>/agents/openai.yaml` : métadonnées Codex (`interface.display_name`, `short_description`).
- `skills/<nom>/references/`, `templates/` : matériel lu par le skill propriétaire uniquement ; aucun skill ne lit les fichiers d'un autre.
- `.claude-plugin/plugin.json` liste chaque skill ; `marketplace.json` publie le plugin. Ajouter un skill = l'ajouter dans `plugin.json`.

## Invocation

- **User-invoked** (`setup-enokfactory`, `enok`) : `disable-model-invocation: true` dans le frontmatter **et** `policy.allow_implicit_invocation: false` dans `agents/openai.yaml`. Description courte, pour un humain.
- **Model-invoked** (tous les autres) : ni l'un ni l'autre ; description riche en déclencheurs (« À utiliser quand… »).
- Un skill en appelle un autre par une instruction explicite : `Appeler l'outil Skill avec "gii".` Un appel par skill. Jamais de lien `../autre-skill/FICHIER.md`.
- Un skill user-invoked n'est jamais appelable par un autre skill : écrire « dire à l'utilisateur de lancer `/setup-enokfactory` ».
- Dépendances externes appelées : `grilling`, `domain-modeling` (mattpocock-skills), `superpowers:*`, `impeccable`. Ne jamais appeler `grill-with-docs`, `to-tickets`, `setup-matt-pocock-skills` : ils sont user-invoked.

## Configuration lue dans les dépôts cibles

`docs/agents/issue-tracker.md`, `triage-labels.md`, `domain.md` (format compatible mattpocock-skills) et `docs/agents/enokfactory.md` (`autonomy`, `frontend`, `parallelism`, `integration`), produits par `setup-enokfactory` à partir de `skills/setup-enokfactory/templates/`.

## Version

Incrémenter `version` dans `.claude-plugin/plugin.json` à chaque publication : les installs par plugin ne se mettent à jour que si elle change.

---
name: gii-frontier
description: Implémente EN PARALLÈLE plusieurs issues GitHub indépendantes, chacune isolée dans son propre git worktree, en respectant le graphe de dépendances « bloqué par », en déléguant chaque issue à `gii`. À utiliser quand l'utilisateur tape /gii-frontier, ou demande d'implémenter plusieurs issues, un epic, « toute la frontière » ou plusieurs tickets prêts en parallèle. Pour une seule issue, utiliser `gii`.
---

# GII-FRONTIER — Implémenter la frontière d'issues en parallèle

Orchestrateur au-dessus de `gii`. Implémente plusieurs issues **indépendantes** en même temps, chacune dans **son propre worktree/branche** (index git isolés), puis **intègre en série**. Jamais deux agents qui écrivent dans le même worktree.

## Cadre et autorisation

- Une invocation explicite de `/gii-frontier` autorise, pour **chaque issue retenue**, le workflow `gii` complet (commit, push, clôture après réussite des contrôles), dans les limites fixées par les instructions du dépôt (`CLAUDE.md`/`AGENTS.md`).
- Respecter **strictement** le graphe « bloqué par » : ne jamais démarrer une issue ayant un bloqueur **ouvert**.
- Ne pas élargir le périmètre : seules les issues du lot demandé ; ne pas créer d'autres tickets ni changer la stack.

## 1. Déterminer le lot et le dépôt

- Dépôt via la demande/contexte (`git remote`). Lot = issues fournies, ou toutes les sous-issues ouvertes d'un epic, ou tout l'ouvert si demandé.
- Degré de parallélisme `N` : valeur `parallelism` de `docs/agents/enokfactory.md`, sinon **3**. Ne le demander que si aucune des deux n'existe et que l'invocation ne vient pas de `enok`.

## 2. Calculer la frontière

Pour chaque issue ouverte du lot, compter les bloqueurs **ouverts** :

```bash
gh api repos/<owner>/<repo>/issues/<n> --jq .issue_dependencies_summary.blocked_by
```

Frontière = issues à **0 bloqueur ouvert**, non assignées, non déjà en cours. Si le dépôt a `docs/agents/issue-tracker.md`, suivre sa logique de frontière.

## 3. Sélectionner le lot parallèle

Prendre jusqu'à `N` issues de la frontière, en privilégiant des **domaines disjoints** (heuristique : labels `area:*`) pour minimiser les chevauchements de fichiers et les conflits d'intégration. Annoncer les issues retenues et la justification. Si la frontière ne contient qu'une issue, déléguer simplement à `gii` (pas de parallélisme à forcer).

## 4. Lancer en parallèle, isolé

**REQUIRED SUB-SKILLS :** `superpowers:using-git-worktrees` (isolation), `superpowers:dispatching-parallel-agents` (fan-out).

Pour chaque issue retenue :
- Assigner l'issue (`gh issue edit <n> --add-assignee @me`) pour éviter le double travail.
- Créer un **worktree dédié** sur une branche propre.
- Dispatcher **un** agent (outil Agent) dont le prompt dit : travailler uniquement dans ce worktree, appeler l'outil Skill avec "gii" pour l'issue `<n>`, appliquer `docs/agents/enokfactory.md`, ne pas fusionner dans la base (l'intégration est faite ici, en série), **ne pas supprimer le worktree ni la branche** (le nettoyage est fait ici après intégration), et rendre le reçu de livraison (branche, SHA, tests, modèle de revue, état de l'issue).

Un seul implémenteur par worktree ; **jamais** deux agents sur le même index git.

## 5. Intégrer en série, puis réamorcer

Même si l'implémentation est parallèle, **sérialiser l'intégration** : intégrer (merge/PR selon les conventions du dépôt) et valider **une branche à la fois**, pour éviter les conflits d'index sur la base.

À chaque intégration réussie : **recalculer la frontière** (étape 2) et dispatcher la/les issue(s) nouvellement débloquée(s), jusqu'à épuisement du lot. En cas de conflit d'intégration : rebaser/reprendre la branche concernée avant de poursuivre ; ne jamais forcer une fusion non résolue.

## 6. Clôture, nettoyage et rapport

Après **chaque** intégration réussie (pas en fin de lot seulement), pour l'issue intégrée :

1. **Issue** : relire son état. Si l'intégration requise est satisfaite et qu'elle est encore ouverte, publier le commentaire de preuve s'il manque, la fermer (`gh issue close <n> --reason completed`) puis vérifier `CLOSED`/`COMPLETED`. PR encore ouverte : garder l'issue ouverte et ne pas nettoyer.
2. **Worktree** : depuis le dépôt principal, `git worktree remove <chemin>` (sans `--force` ; un worktree sale est signalé, pas forcé), puis `git worktree prune`.
3. **Branche locale** : `git branch -d <branche>` (jamais `-D`).
4. **Branche distante** : `git push <remote> --delete <branche>` dès que le SHA livré est atteignable depuis la branche principale distante (fusion `branch`/`merge-main` faite ici, ou PR `MERGED`). Seule la branche principale doit rester. Sans configuration (aucune fusion autorisée), conserver la branche distante : c'est la livraison.

Ne toucher qu'aux worktrees et branches créés pour les issues du lot. En fin de lot, `git worktree list` ne doit plus montrer de worktree d'issue livrée.

Terminer par : issues livrées et fermées (état vérifié), worktrees et branches supprimés ou conservés (et pourquoi), issues restantes et pourquoi (bloqueurs), conflits rencontrés, et la prochaine frontière. Ne jamais annoncer une livraison, une clôture ou un nettoyage non confirmé.

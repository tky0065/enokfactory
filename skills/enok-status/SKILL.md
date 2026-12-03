---
name: enok-status
description: >-
  Fait le point sur l'avancement d'un dépôt EnokFactory : epics, frontière d'issues prêtes (sans bloqueur ouvert), issues en cours, bloquées et par quoi, livrées récemment, travail interrompu à reprendre. À utiliser quand l'utilisateur demande où en est le projet, ce qui reste, quoi faire ensuite, ou l'état des issues.
---

# ENOK-STATUS — Où en est le dépôt ?

Lecture seule : ce skill ne modifie ni issues, ni labels, ni branches.

## 1. Collecter

Lire `docs/agents/issue-tracker.md` et `docs/agents/triage-labels.md` pour les commandes et noms de labels. Sur GitHub (adapter aux autres trackers) :

```bash
gh api --paginate --slurp "repos/{owner}/{repo}/issues?state=all&per_page=100&sort=updated"
```

Exclure les pull requests (champ `pull_request`). Pour chaque issue ouverte, obtenir le nombre de bloqueurs ouverts (`issue_dependencies_summary.blocked_by`, ou lignes `Blocked by:` du corps) et son epic (sous-issue de, ou `Part of #n`).

Côté Git : `git status --short`, `git worktree list`, branches locales et distantes contenant un numéro d'issue, et commits non poussés. Côté PR : `gh pr list --state open`.

## 2. Classer

- **Epics** : titre `[Epic]` ou issues ayant des sous-issues ; avancement = enfants fermés / total.
- **Frontière** : ouvertes, `ready-for-agent`, 0 bloqueur ouvert, non assignées. Triées P0 → P3 puis par nombre d'issues qu'elles débloquent.
- **En cours** : assignées, ou avec une branche / un worktree / une PR ouverte.
- **Interrompu** : branche ou worktree d'issue avec des changements non poussés, ou issue assignée sans activité depuis plus de 24 h. À reprendre en premier.
- **Bloquées** : par quelles issues ouvertes.
- **Attente humaine** : `needs-info`, `ready-for-human`, `needs-triage`.
- **Livrées récemment** : fermées depuis 7 jours, avec le commentaire de preuve de `gii` s'il existe.

## 3. Rapporter

Format compact :

```
Epic #12 Authentification — 3/7 livrées
  Frontière (prêtes) : #15 P0 area:api, #18 P1 frontend
  En cours          : #14 (branche issue-14, PR #22)
  Interrompu        : #16 (worktree ../wt-16, 2 commits non poussés) → reprendre
  Bloquées          : #19 ← #15 ; #20 ← #15, #18
  Attente humaine   : #21 ready-for-human (clé API Stripe)
Hors epic : …
Prochaine action : /enok continue  (lancerait #15 et #18 en parallèle)
```

La **prochaine action** est unique et concrète : reprendre un travail interrompu, lancer la frontière, une décision humaine précise, ou `/enok <idée>` si tout est livré.

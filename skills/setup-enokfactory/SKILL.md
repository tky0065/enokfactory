---
name: setup-enokfactory
description: Configure un dépôt pour EnokFactory (tracker d'issues, labels, docs du domaine, frontend, autonomie, intégration). À lancer une fois par dépôt.
disable-model-invocation: true
---

# Setup EnokFactory

Prépare le dépôt courant pour le pipeline EnokFactory : `enok` → `enok-grill` → `enok-tickets` → `gii-frontier` / `gii` (+ `impeccable` si frontend) → `enok-status`.

Ce skill écrit les mêmes fichiers que `setup-matt-pocock-skills` (`docs/agents/issue-tracker.md`, `triage-labels.md`, `domain.md`), donc les skills de Matt Pocock fonctionnent aussi après ce setup, plus `docs/agents/enokfactory.md`.

C'est un skill piloté par le dialogue : explorer, présenter, une question par section avec la réponse recommandée en premier, puis écrire. Relancé sur un dépôt déjà configuré, il met à jour sans dupliquer.

## 1. Vérifier l'outillage

Contrôler, sans rien installer de soi-même :

- `gh auth status` (ou `glab auth status` si GitLab) : si non connecté, dire à l'utilisateur de lancer `! gh auth login`.
- Les skills dont EnokFactory dépend sont-ils disponibles dans la liste des skills de la session ?
  - `grilling`, `domain-modeling` (plugin **mattpocock-skills**)
  - `superpowers:brainstorming`, `superpowers:writing-plans`, `superpowers:test-driven-development`, `superpowers:using-git-worktrees`, `superpowers:requesting-code-review`, `superpowers:verification-before-completion` (plugin **superpowers**)
  - `impeccable` (seulement nécessaire si le dépôt a un frontend)

Pour chaque dépendance manquante, afficher la commande d'installation de l'agent courant (voir le README d'EnokFactory, section « Dépendances ») et demander à l'utilisateur de la lancer. Continuer le setup : une dépendance manquante n'empêche pas d'écrire la configuration, mais la signaler dans le récapitulatif final.

## 2. Explorer le dépôt

Lire ce qui existe, sans supposer :

- `git remote -v` : GitHub, GitLab, autre, ou pas de dépôt git.
- `CLAUDE.md` / `AGENTS.md` : existent-ils ? Ont-ils déjà une section `## Agent skills` ?
- `docs/agents/*.md` : configuration précédente (EnokFactory ou Matt Pocock) ; la reprendre comme valeurs par défaut.
- `GLOSSARY.md`, `GLOSSARY-MAP.md`, anciens `CONTEXT.md` / `CONTEXT-MAP.md`, `docs/adr/`.
- Signaux monorepo : `pnpm-workspace.yaml`, champ `workspaces` du `package.json`, `packages/*` avec leur `src/`.
- **Signaux frontend** : dépendances `react`, `next`, `vue`, `nuxt`, `svelte`, `@angular/core`, `solid-js`, `astro`, `@remix-run/*`, `tailwindcss` dans un `package.json` ; `pubspec.yaml` avec Flutter ; projets iOS/Android ; templates HTML (`*.html`, `templates/`, `resources/views/`, `*.blade.php`, `*.twig`, `*.jsx/*.tsx/*.vue/*.svelte`). Noter aussi `PRODUCT.md` / `DESIGN.md` (contexte `impeccable`).
- **Domaines** candidats pour les labels `area:*` : dossiers de premier niveau de `src/`, `apps/`, `packages/`, ou modules du cahier des charges s'il n'y a pas encore de code.
- Labels déjà présents sur le tracker (`gh label list --limit 200`).

Résumer en quelques lignes ce qui est présent et ce qui manque.

## 3. Sections (une question, une réponse, puis la suivante)

Sauter une section quand l'exploration l'a déjà tranchée ou que la configuration existante répond déjà ; dans ce cas, l'annoncer en une ligne.

**A. Tracker d'issues.** Recommander GitHub si un remote GitHub existe, GitLab si un remote GitLab existe, sinon GitHub. Options : GitHub, GitLab, Markdown local (`.scratch/<feature>/`), Autre (décrire le flux en un paragraphe). Pour GitHub/GitLab sans remote : obtenir l'URL ou proposer de créer le dépôt (`gh repo create <owner>/<nom> --private`), `git init` si besoin, `git remote add origin <url>`. Terminé quand `gh repo view` / `glab repo view` affiche le projet ; sinon, s'arrêter et dire ce qui manque.

**B. Labels.** Une seule question : « Garder les labels par défaut ? (recommandé : oui) ». Défauts :

- Triage : `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`
- Priorités : `P0`, `P1`, `P2`, `P3`
- Interface : `frontend`
- Domaines : `area:<nom>` pour chaque domaine détecté (montrer la liste proposée)

Si non : recueillir les correspondances avec les labels existants pour ne pas créer de doublons.

**C. Frontend.** Si des signaux frontend existent, recommander `frontend: yes` ; sinon `no`. Si `yes` et que `PRODUCT.md` / `DESIGN.md` manquent, proposer de lancer `impeccable` (sous-commande `init`) à la fin du setup.

**D. Autonomie.** `checkpoints` (recommandé), `manual`, `autopilot`. Une ligne d'explication par option, reprise de `templates/enokfactory.md`.

**E. Intégration.** `branch` (recommandé pour un dépôt solo sans CI : fusion dans la branche principale puis suppression de la branche d'issue), `pr` (recommandé si une CI ou une protection de branche existe). Et le parallélisme de `gii-frontier` (défaut **3**).

**F. Docs du domaine.** Par défaut single-context (`GLOSSARY.md` + `docs/adr/` à la racine), écrit sans demander. Proposer multi-context (`GLOSSARY-MAP.md`) seulement en présence de signaux monorepo. Si un `CONTEXT.md` / `CONTEXT-MAP.md` hérité existe, proposer `git mv` vers `GLOSSARY.md` / `GLOSSARY-MAP.md`.

## 4. Montrer le brouillon puis écrire

Montrer : le bloc `## Agent skills`, et le contenu de `docs/agents/enokfactory.md` (les autres fichiers sont les modèles, résumés en une ligne chacun). Laisser l'utilisateur corriger, puis écrire.

**Fichier d'instructions :** éditer `CLAUDE.md` s'il existe, sinon `AGENTS.md` s'il existe ; si aucun n'existe, demander lequel créer. Ne jamais créer l'un quand l'autre existe. Si `## Agent skills` existe déjà, le remplacer sur place sans toucher au reste.

```markdown
## Agent skills

Pipeline EnokFactory : `/enok` (orchestrateur) → grilling + docs du domaine → tickets → `gii` / `gii-frontier` → bilan.

### Issue tracker

[résumé en une ligne]. See `docs/agents/issue-tracker.md`.

### Triage labels

[résumé en une ligne]. See `docs/agents/triage-labels.md`.

### Domain docs

[single-context ou multi-context]. See `docs/agents/domain.md`.

### EnokFactory

Autonomie `[niveau]`, intégration `[mode]`, frontend `[yes/no]`. See `docs/agents/enokfactory.md`.
```

Si l'intégration est `branch`, ajouter sous `### EnokFactory` la phrase d'autorisation que `gii` lit : « `gii` peut fusionner dans la branche principale après revue par un autre modèle et contrôles verts, sans force-push, puis supprimer la branche de l'issue. »

**Fichiers de `docs/agents/`**, à partir des modèles de ce skill (dossier `templates/`) :

- `issue-tracker.md` ← `issue-tracker-github.md`, `issue-tracker-gitlab.md` ou `issue-tracker-local.md` ; pour « Autre », rédiger depuis la description de l'utilisateur.
- `triage-labels.md` ← `triage-labels.md`, colonne de droite adaptée aux correspondances de la section B.
- `domain.md` ← `domain.md`.
- `enokfactory.md` ← `enokfactory.md`, en remplaçant les `{{…}}` (pour `{{FRONTEND_NOTE}}` : les signaux détectés, ou « Aucun frontend détecté »).

**Labels :** sur GitHub/GitLab, créer chaque label configuré absent (`gh label create <nom> --color <hex> --description <texte>` / `glab label create`). Ne jamais renommer ni supprimer un label existant.

## 5. Fin

Récapituler : fichiers écrits, labels créés, dépendances manquantes éventuelles avec leur commande d'installation. Si `frontend: yes` sans `PRODUCT.md` / `DESIGN.md`, appeler l'outil Skill avec "impeccable" en lui demandant la sous-commande `init`, si l'utilisateur l'a accepté en section C.

Terminer par la suite du parcours : « Lance `/enok <ton idée>` pour démarrer : grilling, docs du domaine, tickets, puis implémentation. » Rappeler que `docs/agents/*.md` se modifient à la main et que relancer ce setup n'est utile que pour changer de tracker ou repartir de zéro.

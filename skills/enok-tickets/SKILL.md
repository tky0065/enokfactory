---
name: enok-tickets
description: Découpe une spec, un plan ou la conversation en issues « tranches verticales » avec un epic parent, des dépendances bloquantes natives et les labels EnokFactory (ready-for-agent, P0-P3, area:*, frontend), puis les publie sur le tracker configuré. À utiliser après un cadrage, ou quand l'utilisateur demande de transformer une spec ou un plan en issues ou tickets.
---

# ENOK-TICKETS — Spec → epic + issues prêtes pour `gii`

Lire `docs/agents/issue-tracker.md` (comment publier), `docs/agents/triage-labels.md` (noms des labels) et `docs/agents/enokfactory.md` (autonomie, frontend). S'ils manquent, dire à l'utilisateur de lancer `/setup-enokfactory` et s'arrêter.

## 1. Contexte

Partir de la spec passée en argument (chemin, issue, URL), sinon de la conversation. Lire `GLOSSARY.md` et les ADRs concernés : titres et descriptions emploient le vocabulaire du glossaire. Explorer le code existant pour repérer un éventuel **préfactoring** (« rendre le changement facile, puis faire le changement facile »).

## 2. Découper en tranches verticales

Chaque issue :

- traverse **toutes les couches** nécessaires (données, API, UI, tests) sur un chemin étroit mais complet ; pas de tranche horizontale « tout le backend » ;
- est **démontrable ou vérifiable seule** ;
- tient dans **un seul contexte d'agent neuf** (si elle est plus grosse, la couper) ;
- déclare ses **bloqueurs** : seulement les issues qui la conditionnent vraiment. Maximiser le parallélisme : deux tranches indépendantes ne se bloquent pas.

Le préfactoring et le socle (initialisation du projet, CI, schéma partagé) viennent en premier et bloquent ce qui en dépend.

**Refactor large** (un changement mécanique qui casse des milliers d'appels) : séquence *expand → migrate par lots → contract*, chaque lot étant une issue bloquée par l'expand, le contract bloqué par tous les lots.

**Labels** de chaque issue :

- `ready-for-agent` (ou son équivalent dans `triage-labels.md`) ; `ready-for-human` pour ce qui exige une action humaine (compte tiers, secret, décision métier, achat).
- une priorité `P0`–`P3` : `P0` pour le socle et ce qui débloque le plus ; sinon selon la valeur pour l'utilisateur.
- un ou plusieurs `area:<domaine>` existants (créer un nouveau label `area:*` seulement s'il manque un domaine réel).
- `frontend` si la tranche crée ou modifie une interface utilisateur. Dans ce cas, la description précise l'écran, le public et le mode de design (`Operate`, `Persuade`, `Read`, `Experience`) tirés de la spec.

## 3. Valider le découpage

Présenter une liste numérotée : **titre**, **labels**, **bloquée par**, **ce qu'elle livre** (comportement de bout en bout). Ajouter la frontière initiale (issues sans bloqueur) et le nombre de vagues.

- `manual` / `checkpoints` : demander si la granularité, les dépendances et les priorités conviennent ; itérer jusqu'à accord.
- `autopilot` : vérifier soi-même ces trois points, corriger, puis publier sans attendre.

## 4. Publier

Suivre `docs/agents/issue-tracker.md`. Sur GitHub :

1. **Epic** : une issue `[Epic] <sujet>` avec objectif, lien vers la spec et les ADRs, et la liste des tranches (mise à jour avec les numéros après création). Labels : `P*` le plus haut des enfants, aucun `ready-for-agent` (l'epic n'est pas implémentée directement).
2. **Sous-issues**, dans l'ordre des dépendances (bloqueurs d'abord), chacune rattachée à l'epic comme sous-issue et reliée à ses bloqueurs par les **dépendances natives** (`--blocked-by` ou API, voir `issue-tracker.md`). À défaut, lignes `Part of #<epic>` et `Blocked by: #n` en tête du corps.

Corps d'une sous-issue (écrire dans un fichier temporaire puis `--body-file`) :

```markdown
## Parent

#<epic>, spec : `docs/specs/<fichier>.md`

## Ce qu'il faut construire

Le comportement de bout en bout, du point de vue de l'utilisateur.

## Critères d'acceptation

- [ ] Critère vérifiable 1
- [ ] Critère vérifiable 2

## Design (si `frontend`)

Écran(s), public, mode, contraintes de la spec. `gii` passera par `impeccable`.

## Vérification

Comment prouver que c'est fait (tests, commande, capture d'écran).
```

Pas de chemins de fichiers ni d'extraits de code, sauf une forme de données ou une machine à états décidée pendant le cadrage.

Tracker Markdown local : un fichier par issue sous `.scratch/<slug>/issues/<NN>-<slug>.md`, numérotés dans l'ordre des dépendances, plus `.scratch/<slug>/EPIC.md`.

Ne modifier ni fermer aucune issue existante, sauf pour rattacher les sous-issues à l'epic.

## 5. Rendre la main

Afficher l'URL de l'epic, la liste des issues créées (numéro, titre, labels, bloqueurs) et la frontière. Si appelé par `enok-grill` ou `enok`, rendre la main sans proposer de menu ; sinon suggérer `/enok continue`.

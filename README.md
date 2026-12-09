# EnokFactory

**De l'idée aux issues livrées, avec n'importe quel agent de code.**

EnokFactory est un ensemble de skills (Agent Skills, format `SKILL.md`) qui enchaîne un workflow d'ingénierie complet :

```
/setup-enokfactory          une fois par dépôt
/enok "mon idée"            et c'est parti :

  enok-grill    grilling + glossaire du domaine + ADRs → spec
       ↓
  enok-tickets  epic + issues en tranches verticales, dépendances « bloquée par », labels
       ↓        [checkpoint]
  gii-frontier  N issues en parallèle, une par worktree
       ↓
  gii           brainstorming → plan → TDD → design impeccable (si frontend)
                → revue par un AUTRE modèle → vérification → commit/push → clôture
       ↓
  enok-status   bilan + prochaine frontière   →  /enok continue
```

Il ne réinvente pas les briques : il orchestre [mattpocock/skills](https://github.com/mattpocock/skills) (grilling, domain-modeling), [superpowers](https://github.com/obra/superpowers) (brainstorming, plans, TDD, worktrees, revue) et [impeccable](https://github.com/pbakaus/impeccable) (design frontend).

## Installation

Choisir **une** méthode par agent : plugin (se met à jour seul) **ou** fichiers (modifiables). Les deux ensemble = chaque skill en double.

### 1. EnokFactory

Pour installer les huit skills avec la CLI de [skills.sh](https://www.skills.sh/docs/cli) (Node.js 22.20 ou supérieur) :

```bash
npx skills@latest add tky0065/enokfactory --skill '*'
```

La CLI propose de choisir les agents et la portée de l’installation.

<details open>
<summary><strong>Claude Code</strong></summary>

```bash
claude plugin marketplace add tky0065/enokfactory
claude plugin install enokfactory@enokfactory
```

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugin marketplace add tky0065/enokfactory
codex plugin add enokfactory@enokfactory
```

</details>

<details>
<summary><strong>GitHub Copilot</strong> (CLI et VS Code)</summary>

```bash
copilot plugin marketplace add tky0065/enokfactory
copilot plugin install enokfactory@enokfactory
```

Dans VS Code : **Chat: Install Plugin From Source** → `https://github.com/tky0065/enokfactory`.

</details>

<details>
<summary><strong>Gemini CLI</strong></summary>

```bash
gemini skills install https://github.com/tky0065/enokfactory.git --path skills
```

</details>

<details>
<summary><strong>Tout autre agent</strong> (Cursor, OpenCode, Windsurf, Amp, Pi…)</summary>

```bash
npx skills@latest add tky0065/enokfactory -a <agent>
```

Mise à jour : `npx skills@latest update`.

</details>

<details>
<summary><strong>Depuis un clone</strong> (développement d'EnokFactory)</summary>

```bash
git clone https://github.com/tky0065/enokfactory && cd enokfactory
./install.sh            # symlinks dans ~/.claude/skills et ~/.agents/skills (git pull = mise à jour)
./install.sh --check    # vérifie les dépendances
./install.sh --uninstall
```

</details>

### 2. Dépendances

| Dépendance | Sert à | Claude Code | Autres agents |
|---|---|---|---|
| **mattpocock-skills** | `grilling`, `domain-modeling` | `claude plugin install mattpocock-skills@claude-plugins-official` | `npx skills@latest add mattpocock/skills` |
| **superpowers** | brainstorming, plans, TDD, worktrees, revue, vérification | `claude plugin marketplace add obra/superpowers-marketplace` puis `claude plugin install superpowers@superpowers-marketplace` | `npx skills@latest add obra/superpowers` |
| **impeccable** *(si frontend)* | design, audit, polish UI | `npx skills@latest add pbakaus/impeccable -a claude-code` | `npx skills@latest add pbakaus/impeccable` |
| **gh** (ou `glab`) | issues, labels, dépendances, PR | [cli.github.com](https://cli.github.com) puis `gh auth login` | idem |

`/setup-enokfactory` vérifie leur présence et affiche ce qui manque.

### 3. Configurer chaque dépôt

```
/setup-enokfactory
```

Il demande (réponse recommandée en premier, une question à la fois) :

- **tracker** : GitHub, GitLab, Markdown local ou autre ; crée le dépôt/remote si besoin ;
- **labels** : triage (`ready-for-agent`…), priorités `P0`–`P3`, `frontend`, `area:*` détectés ;
- **frontend** : détecté automatiquement ; propose `impeccable init` (PRODUCT.md, DESIGN.md) ;
- **autonomie** : `manual`, `checkpoints` (défaut) ou `autopilot` ;
- **intégration** : `branch` (fusion dans la branche principale puis suppression de la branche d'issue) ou `pr` ; parallélisme (défaut 3).

Il écrit `docs/agents/{issue-tracker,triage-labels,domain,enokfactory}.md` et une section `## Agent skills` dans `CLAUDE.md` / `AGENTS.md`. Ces fichiers sont compatibles avec les skills de Matt Pocock (`to-spec`, `triage`, `wayfinder`…).

## Les skills

**Lancés par toi**

| Skill | Rôle |
|---|---|
| `/setup-enokfactory` | Configuration du dépôt (une fois). |
| `/enok [idée \| #epic \| status \| continue]` | Orchestrateur : lit l'état du dépôt et du tracker, lance l'étape suivante, enchaîne selon l'autonomie, reprend un travail interrompu. |

**Appelables par toi ou par l'agent**

| Skill | Rôle |
|---|---|
| `enok-grill` | Entretien rigoureux + glossaire + ADRs → `docs/specs/…md` → appelle `enok-tickets`. |
| `enok-tickets` | Spec → epic + sous-issues en tranches verticales, dépendances natives, labels. |
| `gii` | Implémente **une** issue de bout en bout, design `impeccable` inclus pour le frontend, revue par un modèle différent. |
| `gii-frontier` | Implémente la frontière d'un epic **en parallèle** (un worktree par issue), intègre en série. |
| `enok-status` | Avancement : epics, frontière, en cours, interrompu, bloqué, attente humaine, prochaine action. |

**Bonus**

| Skill | Rôle |
|---|---|
| `itfun-video` | Short vertical drôle sur l'informatique (dev, IA, DevOps, cyber…) : petite histoire en stickman cartoon (ou scènes réalistes IA), voix off, sous-titres mot à mot, musique → MP4 1080×1920. Demande Node + Playwright, Python + numpy, ffmpeg. |

## Niveaux d'autonomie

| | Grilling | Tickets | Implémentation |
|---|---|---|---|
| `manual` | interactif | validation du découpage | une étape à la fois, sur demande |
| `checkpoints` | interactif | validation du découpage | une confirmation, puis enchaînement jusqu'au premier blocage |
| `autopilot` | interactif | publiés directement | tout l'epic, arrêt seulement sur blocage |

Le grilling reste toujours interactif : c'est là que tu décides. Dans tous les modes, rien n'est force-pushé et la branche principale n'est fusionnée qu'en `integration: branch` (après revue et contrôles verts) ; les worktrees et branches d'issue sont ensuite supprimés, seule la branche principale reste.

## Contribuer

Conventions de rédaction des skills : [CLAUDE.md](./CLAUDE.md). Détail du pipeline : [docs/workflow.md](./docs/workflow.md).

## Licence

MIT. Les dépendances gardent leurs licences (mattpocock/skills : MIT, superpowers : MIT, impeccable : Apache 2.0).

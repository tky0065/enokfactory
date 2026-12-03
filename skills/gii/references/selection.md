# Choisir la prochaine issue lorsqu’aucune n’est fournie

Cette étape s’applique à une invocation de `/gii` sans numéro ni URL. Elle choisit **une seule issue**, puis passe au workflow d’implémentation. Modifier le skill n’est pas l’invoquer.

## Retrouver le dépôt et les candidats

Utiliser le dépôt explicitement indiqué, puis le contexte fiable du projet (checkout/remote, documents ou manifeste GitHub). Si plusieurs dépôts sont plausibles, demander lequel ; ne pas deviner un propriétaire ni chercher dans tous les comptes.

Récupérer les issues ouvertes avec `gh` en parcourant toutes les pages et en excluant les pull requests. Exemple de lecture :

```bash
gh api --paginate --slurp \
  "repos/$ISSUE_REPOSITORY/issues?state=open&per_page=100"
```

Lire les conventions de priorité du dépôt, la roadmap et le suivi local. Pour les candidats, consulter description, commentaires pertinents, critères d’acceptation, assignees, labels et dépendances natives ainsi que celles mentionnées dans le corps ou le suivi. Utiliser les états GitHub actuels ; si accès ou pagination échouent, annoncer le blocage sans prétendre choisir sur un inventaire complet.

## Privilégier une issue réalisable maintenant

Écarter de la sélection automatique :

- Issue fermée, annulée, déjà entièrement satisfaite ou déjà en cours de traitement par un autre contributeur ; une attribution à quelqu’un d’autre doit être considérée comme du travail réservé sauf convention de dépôt contraire.
- Dépendance d’implémentation non satisfaite : la fermeture d’une dépendance seule ne prouve pas que ses changements sont disponibles dans la base cible.
- Blocage explicite non levé ou prérequis indispensables absents ; ne pas inventer une résolution ni implémenter silencieusement la dépendance.

Une issue qui nécessite du brainstorming reste sélectionnable si elle a un objectif intelligible ; son besoin de conception ne constitue pas à lui seul un blocage. Les titres seuls sont des signaux à compléter, pas des critères de réussite inventés.

## Classer les issues éligibles

1. Appliquer en premier l’ordre de priorité documenté par le dépôt. Par défaut : **P0 → P1 → P2 → P3 → non classée**. Utiliser la source de priorité faisant autorité dans le dépôt (champ de projet, label ou description) ; si des sources se contredisent sans convention permettant de trancher, signaler cette ambiguïté plutôt que fabriquer une priorité.
2. À priorité égale, privilégier l’issue qui débloque le plus de travail prioritaire, puis l’ordre prévu par la roadmap ; ensuite la plus ancienne, puis le plus petit numéro pour un choix stable. Un petit numéro ne suffit pas à passer devant une priorité supérieure.
3. Choisir la première issue éligible. Une P0 bloquée ne passe pas devant une P1 prête. Ne pas substituer une issue dépendante inaccessible à une issue effectivement réalisable.

Annoncer le numéro, titre, URL, priorité et raison concrète du choix, ainsi que toute issue plus prioritaire écartée et son blocage. Continuer avec récupération complète → brainstorming/spec → plan → réalisation/revue/livraison, sans demander « quelle issue ? » ou une nouvelle permission de sélection.

Si aucune issue ouverte n’est disponible, l’indiquer. Si toutes sont réservées ou bloquées, résumer les blocages et demander la décision qui permet d’avancer ; ne pas créer une issue, en rouvrir une ou prendre une tâche réservée pour remplir le vide. Ne pas passer automatiquement à une seconde issue après clôture : une invocation traite une issue.

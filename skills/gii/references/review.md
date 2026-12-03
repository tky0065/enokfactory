# Revue indépendante par un modèle différent

À lire lorsque l'implémentation intégrée est prête pour la revue finale.

## Choisir le modèle

Consigner `implementation_model` et `review_model`. Le modèle de l'implémenteur principal est celui indiqué dans le prompt système de la session (ne pas le deviner depuis le style des réponses) ; le nom d'un type de sous-agent n'est pas un nom de modèle. Vérifier `review_model != implementation_model`.

Pour la revue, lancer un agent neuf avec l'outil Agent en passant explicitement `model` (`sonnet`, `opus`, `haiku` ou `fable`) sur un modèle différent de l'implémenteur et suffisamment capable pour ce code. N'utiliser **ni** `subagent_type: "fork"` (il hérite du contexte et force le modèle courant) **ni** un agent sans `model` (il hérite du parent) : l'un comme l'autre reviendrait à une auto-revue. Donner les chemins et éléments nécessaires dans le prompt ; ne pas transmettre l'historique de l'implémenteur. Si le modèle voulu est indisponible, c'est une étape bloquée, pas une permission de le remplacer silencieusement.

Si plusieurs modèles ont écrit du code (sous-agents d'implémentation), lister ces contributions. Choisir si possible un modèle de revue qui n'a écrit aucune partie du changement ; il doit au minimum différer de l'implémenteur principal.

Si aucun modèle distinct n'est atteignable, demander à l'utilisateur le modèle ou l'accès manquant plutôt que d'annoncer une revue équivalente.

## Paquet de revue

Utiliser le modèle de rapport de `superpowers:requesting-code-review`. Fournir :

- URL et critères de l'issue, spécification approuvée, plan et instructions du dépôt.
- Répertoire de travail, base et état exact examiné ; plage de commits si elle existe. Inclure modifications non commitées et nouveaux fichiers pertinents, pas seulement `git diff HEAD`.
- Commandes et résultats de tests, couverture manquante, décisions et limitations connues.
- Interfaces entre sous-agents et points d'intégration à contrôler.

Demander une lecture effective du code et des tests avec écarts classés critique/important/mineur, emplacements précis (`fichier:ligne`) et vérifications manquantes. Le relecteur est en lecture seule : il ne modifie rien, ne committe, ne pousse et ne ferme aucune issue.

## Utiliser la revue

L'implémenteur traite les constats ; le relecteur ne devient pas l'auteur du correctif qu'il approuve. Pour chaque correction, conserver le constat, le test de reproduction et le résultat de vérification. Limiter les passes de correction/revue plutôt que boucler sans fin.

Enregistrer l'état revu, le modèle, le verdict, les corrections ultérieures et le commit final vérifié. Un simple « approuvé » n'efface ni un test échoué, ni un critère manquant. Un verdict conditionnel est bloquant tant que ses conditions ne sont pas remplies.

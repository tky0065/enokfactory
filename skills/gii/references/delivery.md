# Livraison et clôture de l’issue sélectionnée

À lire après implémentation, revue distincte et traitement des constats. Les valeurs ci-dessous viennent du dépôt vérifié et de l’issue, pas de noms de branches supposés.

## Conditions préalables

- Critères d’acceptation entièrement satisfaits et dépendances réellement disponibles dans l’état livré.
- Spécification/plan approuvés selon les étapes applicables ; travail limité au périmètre de l’issue.
- Revue par modèle distinct vérifiable ; aucun constat critique/important non résolu. Corrections post-revue documentées et testées.
- Vérifications actuelles sur l’arbre final : suite pertinente complète, build, typage/lint et tests d’intégration exigés par le dépôt ; `git diff --check`. Un contrôle obligatoire ignoré, indisponible ou échoué bloque la livraison.
- Consulter à nouveau l’issue : traiter un changement substantiel de périmètre ou de critères intervenu pendant le développement.
- Confirmer dépôt distant, base et branche de livraison. Respecter protections et règles de PR ; ne pas pousser sur la branche principale ni fusionner sans autorisation pour cette cible. Une autorisation d'intégration vient de `integration: branch` (ou `merge-main`) dans `docs/agents/enokfactory.md`, ou des instructions du dépôt (`AGENTS.md`/`CLAUDE.md`) : l'appliquer alors avec ses conditions (revue et contrôles réussis, pas de force-push, CI requise confirmée), sans l'étendre au-delà.

Si l’utilisateur n’a demandé que le résultat local et pas la livraison, préparer ce résultat puis demander l’autorisation précise manquante. Si le workflow complet était déjà demandé, avancer sans nouvelle confirmation de ces mêmes actions.

## Commit et push

Préparer le suivi de réalisation et le reçu durable **avant la revue finale et le commit livré**. Indiquer honnêtement « implémentation validée, clôture GitHub à confirmer », sans prétendre que l’issue est déjà fermée. Avant que le skill d’exécution supprime son espace temporaire, sauvegarder hors de cet espace les preuves de tests/revue et décisions nécessaires à la reprise ; le SHA de livraison sera vérifiable dans Git et dans le commentaire GitHub.

1. Examiner `git status`, diff et nouveaux fichiers. Sélectionner explicitement les fichiers de l’issue ; exclure secrets, artefacts temporaires et modifications étrangères. Des commits de travail peuvent déjà exister ; créer le commit final seulement s’il reste des changements pertinents, sans commit vide ni amendement non demandé.
2. Mentionner l’issue dans le message, par exemple `feat: add report export (refs owner/repo#42)`. Éviter un mot-clé de clôture automatique avant que la politique d’intégration soit satisfaite.
3. Capturer le SHA final. Si un hook modifie le code ou si l’arbre a changé depuis les contrôles, relancer les vérifications affectées ; ne pas présenter les tests d’un ancien SHA comme preuves du nouveau.
4. Pousser la branche autorisée sans force-push, en désignant explicitement le remote et la branche :

```bash
git push --set-upstream "$ISSUE_REMOTE" "HEAD:refs/heads/$ISSUE_BRANCH"
git rev-parse HEAD
git ls-remote --exit-code "$ISSUE_REMOTE" "refs/heads/$ISSUE_BRANCH"
```

Comparer le SHA distant au SHA final local. Un code retour de push sans cette confirmation ne suffit pas lorsque le résultat réseau est incertain. Si le push est refusé ou son résultat inconnu, rechercher l’état distant avant toute reprise ; ne pas forcer ni fermer l’issue pour « finir ».

**Fusion en mode `branch`** (ou `merge-main`), après le push vérifié de la branche d'issue : depuis le dépôt principal, mettre à jour la branche principale (`git fetch`, `git pull --ff-only`), fusionner la branche d'issue (`git merge --no-ff "$ISSUE_BRANCH"`, ou `--ff-only` si le dépôt préfère un historique linéaire), relancer les vérifications sur le résultat si la base a avancé, puis `git push "$ISSUE_REMOTE" "$BASE_BRANCH"` sans force-push et vérifier que le SHA distant de la base contient le SHA final. En cas de conflit, de contrôle rouge ou de push refusé (protection, CI) : ne pas forcer, garder la branche d'issue, laisser l'issue ouverte et annoncer le blocage. Si un appelant (`gii-frontier`) a indiqué qu'il fait l'intégration, ne pas fusionner ici.

Si une PR/intégration est requise, préparer ou créer la PR seulement dans le périmètre autorisé, attendre les contrôles requis et l’intégration requise. Ne pas contourner une protection de branche ; si cela attend une action extérieure, fournir le lien et conserver l’issue ouverte.

## Preuves dans GitHub puis clôture

Préparer un commentaire court avec résultat, critères satisfaits, commandes/résultats de vérification, modèle de revue et corrections, SHA et lien vers le commit/branche ou la PR, remarques non bloquantes. Décrire exactement la livraison : une branche poussée ne signifie pas « intégrée à main ».

Ajouter un marqueur stable, par exemple `<!-- gii:owner/repo#42:SHA -->`. Lire les commentaires avant publication pour ne pas dupliquer la preuve lors d’une reprise. Écrire le texte dans un fichier temporaire puis employer `--body-file`, pas une interpolation shell de Markdown.

```bash
gh issue comment "$ISSUE_NUMBER" --repo "$ISSUE_REPOSITORY" \
  --body-file "$ISSUE_COMPLETION_FILE"
gh issue close "$ISSUE_NUMBER" --repo "$ISSUE_REPOSITORY" --reason completed
gh issue view "$ISSUE_NUMBER" --repo "$ISSUE_REPOSITORY" \
  --json number,state,stateReason,url
```

Poster le commentaire seulement s’il manque ; fermer seulement après succès du push vérifié et des exigences d’intégration applicables. Si la clôture a déjà eu lieu, vérifier sa raison et ne pas republier mécaniquement le même commentaire. Une réponse réseau incertaine exige une lecture de l’état, pas une répétition aveugle.

Après clôture, vérifier `CLOSED` / `COMPLETED` et rapporter ce qui a effectivement été fait. Ne pas créer automatiquement un commit de suivi après cette vérification : il déplacerait le SHA final au-delà de la livraison prouvée. L’état d’issue fait foi sur GitHub ; le suivi versionné décrit l’état au moment de la livraison. Si une politique du dépôt impose une mise à jour supplémentaire, la traiter comme un changement distinct avec ses propres vérifications et son push confirmé, sans la confondre avec le SHA déjà revu. Si la clôture échoue, conserver le travail poussé et annoncer « livré, clôture en attente ». Une issue fermée par un tiers n’a pas été fermée par l’agent : vérifier la raison et annoncer cette distinction.

## Nettoyage final (worktree, branches, issue)

Dernière étape, **après** confirmation de la livraison (SHA distant = SHA final, issue `CLOSED`/`COMPLETED` ou PR fusionnée selon `integration`) et sauvegarde du reçu durable hors du worktree. Si la livraison n'est pas confirmée, ne rien nettoyer : le travail doit rester récupérable.

Exception : si l'appelant (par exemple `gii-frontier`) a indiqué qu'il se charge de l'intégration et du nettoyage, ne pas supprimer le worktree ni la branche ; rendre leurs chemin et nom dans le reçu.

1. **Issue** : relire l'état. Si l'intégration requise est satisfaite (fusion dans la branche principale poussée en `branch`/`merge-main`, PR fusionnée en `pr`, branche poussée sans configuration) et que l'issue est encore ouverte, la fermer comme ci-dessus (`--reason completed`) puis vérifier. Une PR encore ouverte : laisser l'issue ouverte et ne pas nettoyer la branche.
2. **Worktree** : revenir d'abord dans le dépôt principal (ne jamais supprimer le worktree courant depuis l'intérieur). Vérifier qu'il est propre, puis :

```bash
git -C "$MAIN_REPO" worktree remove "$ISSUE_WORKTREE"
git -C "$MAIN_REPO" worktree prune
```

   Sans `--force` : un worktree avec des changements non commités ou non suivis bloque la suppression ; l'annoncer au lieu de forcer. Ne supprimer que le worktree créé pour cette issue.
3. **Branche locale** : `git branch -d "$ISSUE_BRANCH"` (jamais `-D`). `-d` refuse une branche ni fusionnée ni poussée sur son upstream : dans ce cas, s'arrêter et le signaler.
4. **Branche distante** : la supprimer dès que son contenu est intégré dans la branche principale distante (fusion `branch`/`merge-main` vérifiée, ou PR `MERGED` vérifiée par `gh pr view --json state,mergedAt`). Seule la branche principale doit rester. Exception : sans `docs/agents/enokfactory.md`, rien n'a été fusionné, la branche distante est la livraison : la conserver.

```bash
git merge-base --is-ancestor "$FINAL_SHA" "$ISSUE_REMOTE/$BASE_BRANCH" \
  && git push "$ISSUE_REMOTE" --delete "$ISSUE_BRANCH"
```

   Si GitHub l'a déjà supprimée (suppression automatique après fusion), `git fetch --prune` suffit.
5. Ne jamais supprimer la branche de base, une branche ou un worktree n'appartenant pas à cette issue, ni le dépôt principal.

Rapporter ce qui a été nettoyé, ce qui a été conservé et pourquoi (branche non fusionnée faute de configuration, PR en attente, fusion bloquée, worktree sale).

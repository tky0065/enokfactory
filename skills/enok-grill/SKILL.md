---
name: enok-grill
description: Interroge l'utilisateur sans relâche sur une idée ou un plan, construit en même temps le vocabulaire du domaine (GLOSSARY.md) et les ADRs, rédige une spec courte, puis la transforme en issues. À utiliser quand l'utilisateur veut cadrer une nouvelle fonctionnalité, un projet ou un cahier des charges avant de coder, ou demande de « griller », « cadrer », « spécifier puis créer les issues ».
---

# ENOK-GRILL — Cadrer, documenter, puis créer les issues

Équivalent enchaînable de `grill-with-docs` suivi de `to-tickets` : un entretien rigoureux qui laisse derrière lui un glossaire, des ADRs, une spec, et des issues prêtes pour `gii`.

## 1. Rassembler le sujet

Le sujet vient de l'argument (idée, fonctionnalité, chemin d'un cahier des charges, numéro d'issue) ou de la conversation. Lire intégralement tout document ou issue référencé. Lire `GLOSSARY.md` (ou `GLOSSARY-MAP.md`), les ADRs de `docs/adr/` qui touchent le sujet, et `docs/agents/enokfactory.md` (autonomie, frontend). Explorer le code existant concerné s'il y en a.

## 2. Griller

Appeler l'outil Skill avec "grilling".
Appeler l'outil Skill avec "domain-modeling".

Mener l'entretien selon ces deux skills : une question à la fois, réponse recommandée en premier, jusqu'à ce que les zones floues soient levées. Pendant l'entretien, mettre à jour `GLOSSARY.md` et écrire les ADRs au fil des décisions, comme le demande `domain-modeling`.

Couvrir en plus, quand c'est pertinent :

- **Périmètre** : ce qui est dans la première version et ce qui est explicitement exclu.
- **Interface** : y a-t-il une UI ? Quels écrans, quel public, quel mode (`Operate` application, `Persuade` vitrine, `Read` docs, `Experience`) ? Ces réponses alimenteront `impeccable`.
- **Stack** : réutiliser la stack existante ; une nouvelle stack est une décision à faire valider et à consigner en ADR.
- **Vérification** : comment prouver que chaque partie marche (tests, commande, écran à regarder).

Le grilling reste interactif quel que soit le niveau d'autonomie : c'est le moment où l'humain décide.

## 3. Rédiger la spec

Quand l'utilisateur considère le sujet cadré, écrire `docs/specs/<AAAA-MM-JJ>-<slug>.md` (créer le dossier si besoin) :

- **Objectif** (2-3 phrases) et **utilisateurs**
- **Périmètre** / **hors périmètre**
- **Comportements attendus** (scénarios, dans le vocabulaire du glossaire)
- **Interface** (si UI : écrans, mode, contraintes de design ; sinon « aucune »)
- **Décisions** (liens vers les ADRs) et **questions ouvertes** restantes
- **Vérification** globale

Pas de chemins de fichiers ni de code, sauf une forme de données ou une machine à états décidée pendant l'entretien.

En `manual` et `checkpoints`, montrer la spec et l'ajuster jusqu'à accord. En `autopilot`, la présenter et poursuivre.

## 4. Créer les issues

Appeler l'outil Skill avec "enok-tickets", en lui passant le chemin de la spec. Il découpe, fait valider le découpage selon le niveau d'autonomie, puis publie l'epic et les sous-issues.

## 5. Rendre la main

Résumer : spec (chemin), termes ajoutés au glossaire, ADRs créés, epic et nombre d'issues, frontière initiale. Si ce skill a été appelé par `enok`, rendre la main à `enok` sans proposer d'autre menu ; sinon proposer `/enok continue` pour lancer l'implémentation.

# Documentation du projet

Toute règle, convention, étape, décision et erreur du projet est consignée ici. C'est la seule source de référence : ce qui n'est pas écrit dans `docs/` n'est pas une règle du projet.

## Arborescence

| Dossier | Contenu | Quand écrire |
| --- | --- | --- |
| [`00-cahier-des-charges/`](00-cahier-des-charges/) | Cahier des charges source, versionné, non modifié | À chaque nouvelle version reçue |
| [`00-plan/`](00-plan/) | Découpage du travail en tâches | À chaque changement de plan |
| [`decisions/`](decisions/) | Décisions d'architecture et de méthode (ADR) : option retenue, options écartées, raisons | Dès qu'un choix est fait, ou qu'une option est rejetée |
| [`journal/`](journal/) | Journal d'étape : une entrée par tâche, ce qui a été fait et dans quel ordre | Dans la branche de chaque tâche |
| [`errata/`](errata/) | Erreurs d'analyse, de documentation ou d'exécution, et leur correction | Dès qu'une erreur est constatée |

[`01-analyse/`](01-analyse/) contient l'analyse critique du cahier des charges (T01) ; [`02-arbitrages/`](02-arbitrages/) le registre des arbitrages des points ouverts (T02), qui renvoie aux ADR ; [`modele-de-menace/`](modele-de-menace/) le modèle de menace (T03, NF-15, livrable 7) ; [`architecture/`](architecture/) l'architecture et ses schémas (T04) ; [`modele-de-donnees/`](modele-de-donnees/) le modèle de données du rapport et de ses exports (T11, T16) ; [`catalogue/`](catalogue/README.md) le guide du catalogue de règles et le registre de ses versions (T15) ; [`verification/`](verification/README.md) la matrice de vérification et le mode d'emploi du banc d'évaluation (T17). Le [glossaire du projet](glossaire.md) fixe le vocabulaire (T11).

[`techniques/`](techniques/README.md) contient les fiches techniques, une par module d'analyse (NF-09, livrable 4), depuis T20. [`utilisateur/`](utilisateur/README.md) contient le guide de l'utilisateur et les mentions d'usage et d'avertissement (livrables 3 et 6, T103).

## Distinction entre les trois registres

- **Décision (ADR)** : un choix qui engage la suite. Il reste valable tant qu'un ADR ultérieur ne le remplace pas.
- **Journal** : le récit d'une tâche. Il ne décide rien ; il renvoie aux ADR et aux errata.
- **Erratum** : la trace d'une erreur. On ne réécrit jamais l'histoire en silence : le document fautif est corrigé *et* l'erratum explique quoi, pourquoi et comment.

Les documents vivants (découpage, catalogue, etc.) portent en plus une table « Historique des modifications ».

## Langue

La documentation est rédigée en français (ADR-0004).

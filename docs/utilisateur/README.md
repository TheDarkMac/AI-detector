# Guide de l'utilisateur

> Statut : **v1.0**, proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique (§3).
> Décisions : [ADR-0286](../decisions/ADR-0286-guide-de-l-utilisateur-dans-docs.md) à [ADR-0289](../decisions/ADR-0289-aide-de-la-ligne-de-commande-en-francais.md).

Ce guide s'adresse à qui emploie Voight-Kampff pour vérifier un fichier : journaliste, vérificateur de faits, juriste ou enquêteur ([ADR-0009](../decisions/ADR-0009-public-cible.md)). Il ne suppose aucune connaissance technique ; les mots du rapport sont définis au [glossaire](glossaire.md).

Voight-Kampff relève, dans un fichier, les preuves et les indices d'une génération ou d'une retouche, et dit sur quoi chacun repose. Il ne délivre aucun verdict : ce n'est pas un détecteur d'IA.

## 1. Pages

| Page | Pour |
| --- | --- |
| [Mentions d'usage et d'avertissement](mentions.md) | À lire avant tout emploi : ce que vaut un rapport, ce qui vous revient. Aussi affichées par `vk --mentions`. |
| [Utiliser l'outil](utiliser-l-outil.md) | Installer, analyser un fichier ou un texte, écrire les rapports, refus, codes de sortie, isolation selon le système. |
| [Lire un rapport](lire-un-rapport.md) | Les rubriques du rapport, un constat et ses cinq éléments, les niveaux, la couverture, les analyses non menées. |
| [Ce que l'outil ne peut pas affirmer](ce-que-l-outil-ne-peut-pas-affirmer.md) | Ce qu'un constat n'établit pas, ce qui se fabrique, ce que l'outil ne voit pas, les taux mesurés. |
| [Données et traces](donnees-et-traces.md) | Ce que l'outil garde, le journal de conservation et l'horodatage, vos obligations au regard du RGPD, les traces laissées hors de l'outil et comment les limiter. |
| [Glossaire](glossaire.md) | Les mots du rapport, en langage courant. |

## 2. Autres documents

- Les fiches techniques, une par technique : principe, taux d'erreur mesurés, limites connues ([`docs/techniques/`](../techniques/README.md), ou `vk --fiche MODULE`).
- Le catalogue des règles : `vk --regles`, `vk --regle IDENTIFIANT`, et son [guide](../catalogue/README.md).
- Les [rapports d'évaluation](../verification/evaluations/README.md) et la [page de l'équipe rouge](../verification/equipe-rouge.md), qui mesurent et éprouvent l'outil.
- L'[analyse des traitements au regard du RGPD](../verification/donnees-personnelles.md).

## 3. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T103 |

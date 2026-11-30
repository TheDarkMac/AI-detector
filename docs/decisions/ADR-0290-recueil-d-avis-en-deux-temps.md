# ADR-0290 — Recueil d'avis en deux temps : protocole et trousse d'abord, avis ensuite

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant
- **Tâche** : T105
- **Exigences liées** : §10 du cahier (validation du besoin) ; ADR-0012, ADR-0026

## Contexte

[ADR-0026](ADR-0026-validation-du-besoin.md) prévoit qu'un prototype soit soumis à quelques vérificateurs, leurs avis consignés dans `docs/`, et qu'un changement de périmètre donne un nouvel ADR. Le recueil suppose des personnes réelles, recrutées et rencontrées par TheDarkMac : l'assistant ne peut ni les contacter ni mener une séance. T105 aurait dû suivre T30 ; elle a été sautée jusqu'à la fin de la V1 ([ERR-0018](../errata/ERR-0018-t105-sautee.md)).

## Options envisagées

### Option A — Deux temps (recommandée)

La PR de T105 livre le protocole, l'information et le consentement, le guide de l'animateur, le questionnaire, le gabarit de compte rendu et la trousse de séance. TheDarkMac mène les séances. Un complément de T105 publie les comptes rendus anonymisés, leur synthèse et les ADR de périmètre.

- Avantages : le matériel est relu et mergé avant d'être montré à quiconque ; les séances emploient un état connu de l'outil ; la branche ne reste pas ouverte pendant des semaines.
- Inconvénients : T105 n'est finie qu'au complément ; le périmètre V1 reste provisoire d'ici là.

### Option B — Tout en une PR

- Avantages : une seule entrée au journal.
- Inconvénients : la branche attend des séances dont la date ne dépend pas du projet ; elle diverge de `detector` ; le matériel est employé avant d'être relu.

### Option C — Constater l'abandon du recueil

Un ADR fige le périmètre V1 sans validation externe.

- Avantages : aucun coût ; la V1 est close.
- Inconvénients : revient à l'option C d'ADR-0026, écartée parce que le risque de construire un outil inadapté est réel (A-15).

## Décision

Option A. La PR de T105 livre `docs/verification/recueil-d-avis/` et `python -m banc.recueil`. Le complément de T105 remplit `avis/` et prend les ADR de périmètre. Le §4 du découpage le dit.

## Raisons

- Option A retenue : elle sépare ce que le projet peut faire seul (le matériel) de ce qui dépend de personnes extérieures (les séances), et soumet le matériel à relecture avant qu'il serve.
- Option B écartée : une branche ouverte sans date de fin, et du matériel non relu.
- Option C écartée : pour les raisons d'ADR-0026, que rien n'a changées.

## Conséquences

- Le périmètre V1 reste provisoire (ADR-0012) jusqu'au merge du complément de T105.
- Le journal de T105 décrit la première partie ; le complément a sa propre entrée.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

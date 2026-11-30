# ERR-0016 — Tests du banc en parallèle dépendants du temps : échec sous macOS

- **Date de constat** : 2026-11-29
- **Tâche en cours** : correctif ERR-0015
- **Document ou élément touché** : `tests/test_reprise.py` (T101) : `test_fichier_modifie_arrete_apres_les_resultats_obtenus`, `test_resultats_dans_l_ordre_du_manifeste`, `test_erreurs_d_autres_fichiers_apres_les_resultats`
- **Nature** : exécution

## Ce qui était écrit ou fait

Avec quatre fichiers analysés à la fois et le septième modifié, le test attendait que les deux premiers soient notés au journal avant l'arrêt. Le test d'ordre attendait que deux analyses tournent à la fois, sur la foi de pauses de quelques millisecondes ; un troisième laissait 0,2 seconde à un fichier pour finir avant l'erreur d'un autre.

## Ce qui est juste

À plusieurs fils, un fichier qui précède peut être encore en cours quand l'erreur arrive : seul est garanti qu'aucun fichier n'est noté deux fois, ni le fichier modifié. L'ordre des fichiers notés ne se vérifie qu'avec un seul fil. Deux analyses simultanées se vérifient par un événement, pas par une durée.

## Comment l'erreur a été trouvée

Lancement de push du merge de T101 (`0daeee8`, code 46298533933) : `tests (macos-latest, 3.13)` en échec, `{'f00.txt', 'f01.txt'} <= {'f01.txt', …}` ; vert sur les quinze autres combinaisons et dans la PR #50.

## Cause

Des attentes sur l'ordre d'exécution de fils, écrites pour une machine rapide ; un exécuteur de CI chargé les déjoue.

## Correction appliquée

`tests/test_reprise.py` (commit `cec04b5`) : test de l'arrêt paramétré sur 1 et 4 fils, ordre exact à 1 fil seulement ; test d'ordre synchronisé par un événement posé dès que deux analyses tournent ; marge portée à 1 seconde pour le troisième.

## Prévention

Un test de fils ne s'appuie pas sur une durée pour établir un ordre ; il emploie un événement, une barrière, ou un seul fil.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-29 | Création |

# ERR-0017 — Index des décisions arrêté à ADR-0276

- **Date de constat** : 2026-11-30
- **Tâche en cours** : T102
- **Document ou élément touché** : `docs/decisions/README.md` (index), depuis T101 et le correctif ERR-0015
- **Nature** : documentation

## Ce qui était écrit ou fait

L'index des décisions s'arrêtait à ADR-0276. ADR-0277 à ADR-0280 (T101) et ADR-0281 (correctif ERR-0015) existaient, acceptés, mais n'y figuraient pas.

## Ce qui est juste

Chaque ADR figure à l'index avec son titre, son statut et sa date : ADR-0277 à ADR-0281 y sont ajoutés, avec ADR-0282 à ADR-0285 de T102.

## Comment l'erreur a été trouvée

Relecture de l'index, au moment d'y inscrire les décisions de T102.

## Cause

L'inscription à l'index est une étape manuelle, oubliée dans les deux dernières PR ; rien ne la vérifiait.

## Correction appliquée

`docs/decisions/README.md` : lignes d'ADR-0277 à ADR-0285 ; nouveau test `tests/test_registres.py`.

## Prévention

`tests/test_registres.py` vérifie que chaque ADR, chaque erratum et chaque journal figure dans l'index de son dossier, et que le statut et la date de chaque ADR à l'index sont ceux de son fichier.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

# ADR-0291 — Séance guidée sur des fichiers fournis, puis questionnaire écrit

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; durée, tâches et grille précisées par l'assistant
- **Tâche** : T105
- **Exigences liées** : §10 du cahier (validation du besoin) ; NF-11, NF-14 ; ADR-0009, ADR-0026

## Contexte

Le recueil doit dire si le besoin est réel et si le rapport se lit sans erreur, en particulier sans l'erreur grave d'ADR-0026 (conclure « généré » ou « retouché » sur un fichier authentique). Le public est celui d'[ADR-0009](ADR-0009-public-cible.md) : journalistes, vérificateurs de faits, juristes ou enquêteurs.

## Options envisagées

### Option A — Séance guidée (recommandée)

Environ 45 minutes avec TheDarkMac, en présence ou en visioconférence : tâches données sur un jeu de fichiers fourni, en pensant à voix haute, puis un questionnaire écrit court.

- Avantages : les erreurs de lecture se voient au moment où elles se font ; le même jeu de fichiers rend les séances comparables ; le questionnaire recueille le besoin et le périmètre.
- Inconvénients : demande la présence de l'animateur ; l'animateur, auteur de l'outil, peut orienter le participant.

### Option B — Questionnaire à distance

- Avantages : peu coûteux ; plus de participants possibles.
- Inconvénients : aucune observation : une erreur de lecture n'apparaît que si le participant la dit, et il ne la sait pas.

### Option C — Entretien libre après démonstration

- Avantages : souple, riche en avis sur le besoin.
- Inconvénients : le participant ne lit pas lui-même le rapport ; séances peu comparables.

## Décision

Option A, détaillée dans le [guide de l'animateur](../verification/recueil-d-avis/seance.md) et le [questionnaire](../verification/recueil-d-avis/questionnaire.md) :

- déroulé : accueil (5 min), installation (5 min), huit tâches (25 min), questionnaire (10 min) ;
- huit fichiers, chacun choisi pour une lecture à observer : déclaration non signée dans une photo authentique (`ER-007`), preuve C2PA vérifiée par une liste fournie, filigrane public, déclarations effacées (`ER-001`), double compression et carte ELA, PDF modifié après signature, texte masqué, photo sans constat ;
- consignes lues telles qu'écrites ; l'animateur n'explique aucun constat pendant les tâches ;
- tâches 1, 2, 4 et 8 prioritaires si le temps manque : elles portent la fausse accusation et l'absence prise pour une garantie ;
- le participant peut analyser l'un de ses fichiers ; l'animateur ne voit ni le fichier ni le rapport.

## Raisons

- Option A retenue : la lecture du rapport est le risque principal de l'outil (NF-14, cas d'abus C-02 et C-04 du modèle de menace) ; elle ne s'observe qu'en regardant quelqu'un lire.
- Option B écartée : elle ne verrait pas l'erreur grave.
- Option C écartée : l'avis porterait sur la démonstration, pas sur l'outil.
- Biais de l'animateur : réduit par des consignes écrites et l'interdiction d'expliquer, pas supprimé ; le protocole le dit (§8).

## Conséquences

- La grille du guide et `banc/recueil.py` doivent rester d'accord : `tests/test_recueil.py` vérifie que chaque fichier porte les règles que la grille cite.
- Un changement de catalogue qui retire l'une de ces règles fait échouer le test : la grille est alors à revoir avant une nouvelle série de séances.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

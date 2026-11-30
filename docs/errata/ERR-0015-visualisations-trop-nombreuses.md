# ERR-0015 — Plus de 16 visualisations : arrêt brutal de l'analyse au lieu d'un rapport

- **Date de constat** : 2026-11-26
- **Tâche en cours** : T101
- **Document ou élément touché** : `src/voight_kampff/_orchestration/travail.py` (réception des visualisations, depuis T42) ; application d'ADR-0200 et d'ES-04
- **Nature** : exécution

## Ce qui était écrit ou fait

ADR-0200 limite un rapport à 16 visualisations, contrôlées par le modèle (`verifier_resultats`, `NOMBRE_MAX_VISUALISATIONS`). Le processus principal ajoutait chaque visualisation reçue à son module sans les compter ; la 17e n'était refusée qu'à la construction de l'analyse, par `ValueError` (« visualisations : trop nombreuses »), qui sortait d'`analyser` : un arrêt brutal, sans rapport.

## Ce qui est juste

Une réponse du processus de travail que le rapport ne peut pas porter devient une analyse non menée (ES-04) : au-delà de 16 visualisations pour le fichier, les suivantes sont écartées, et leur module est partiel sur la partie concernée, avec `limite_depassee` ([ADR-0281](../decisions/ADR-0281-visualisations-bornees-a-la-reception.md)).

## Comment l'erreur a été trouvée

Évaluation du corpus de référence (T101) : `authentiques/pdf/pdf-0371.pdf` donne un arrêt brutal (`ValueError`) dans les deux passes ; reproduit hors du banc : deux tableaux des versions du PDF et seize cartes ELA, une par image extraite.

## Cause

- La borne d'ADR-0200 date de T42, quand une analyse ne portait qu'une carte ELA par JPEG. L'extraction des images d'un PDF (T53, ADR-0226), jusqu'à 16 parties, a multiplié les visualisations d'une même analyse sans que la borne soit reprise à la réception.
- Aucun test n'envoyait plus de 16 visualisations par le processus de travail.

## Correction appliquée

- `_orchestration/travail.py` : `_Reception._visualisation` compte les visualisations admises pour le fichier ; au-delà de 16, elle écarte la visualisation et note `NonMenee(limite_depassee, module, partie)` une fois par module et par partie (commit `510c8fb`).
- `tests/travail_factice.py`, `tests/test_orchestration.py` : scénario de 18 visualisations sur deux parties ; 16 gardées, module partiel sur la seconde, une seule `limite_depassee`, rapport valide. Le test échoue sans la correction (vérifié : le rapport est refusé), passe avec elle.
- `pdf-0371.pdf` donne désormais un rapport : 16 visualisations, ELA partiel sur les deux dernières images.
- Nouvelle évaluation du corpus de référence publiée dans `docs/verification/evaluations/reference-1.0.0-catalogue-0.21.0-ERR-0015/` (ADR-0280) : aucun écart.

## Prévention

Le test de réception envoie plus de visualisations que le rapport n'en admet ; toute borne du modèle qui porte sur l'ensemble d'une analyse doit être tenue à la réception, pas seulement à la construction (même règle que les autres limites du protocole, ADR-0036).

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-29 | Création |

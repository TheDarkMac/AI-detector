# ADR-0281 — Visualisations bornées à la réception : 16 pour le fichier, module partiel au-delà

- **Statut** : Accepté
- **Date** : 2026-11-29
- **Décideur** : TheDarkMac, sur proposition de l'assistant non posée en question pendant le correctif d'ERR-0015, validée pendant la revue de sa PR
- **Tâche** : correctif ERR-0015 (après T101)
- **Exigences liées** : ES-04, F-84 ; ADR-0036, ADR-0200, ADR-0212, ADR-0226 ; M-10

## Contexte

ADR-0200 admet au plus 16 visualisations dans un rapport (`NOMBRE_MAX_VISUALISATIONS`), vérifiées par le modèle à la construction de l'analyse. Rien ne bornait leur nombre avant : chaque module en envoie pour sa partie, et un PDF peut porter jusqu'à 16 images extraites (ADR-0226), chacune avec sa carte ELA, en plus des tableaux des versions successives du PDF (ADR-0212). Sur le corpus de référence, `pdf-0371.pdf` en donne 18 (deux tableaux des versions et seize cartes ELA) : le processus principal levait `ValueError` (« visualisations : trop nombreuses ») et l'analyse s'arrêtait brutalement, au lieu de donner un rapport (ERR-0015). Une réponse du processus de travail qui ne tient pas dans le rapport doit devenir une analyse non menée, jamais une exception (ES-04).

## Options envisagées

### Option A — Borne à la réception, dans le processus principal (proposée)

Les 16 premières visualisations reçues, dans l'ordre des messages, sont gardées ; au-delà, chacune est écartée, et son module note, une fois pour la partie concernée, une analyse non menée `limite_depassee`.

- Avantages : la borne est tenue là où le rapport est construit, quel que soit le processus de travail, défaillant ou compromis (M-10) ; l'ordre des messages est déterministe, le rapport reste reproductible ; aucune raison nouvelle : `limite_depassee` dit déjà qu'une limite de l'analyse a été atteinte.
- Inconvénients : les visualisations écartées ont été calculées et transmises pour rien.

### Option B — Borne dans le processus de travail

Un compte partagé entre les contextes des modules, qui refuse la 17e visualisation avant son envoi.

- Avantages : rien d'inutile n'est transmis.
- Inconvénients : le processus principal devrait de toute façon vérifier le nombre reçu (ES-04) ; deux endroits à garder d'accord.

### Option C — Relever la borne

- Avantages : `pdf-0371.pdf` passerait.
- Inconvénients : un autre fichier dépasserait la nouvelle borne de la même façon ; la taille du rapport HTML grandit avec chaque image.

## Décision

Option A : `_Reception._visualisation` (`_orchestration/travail.py`) compte les visualisations admises pour tout le fichier ; au-delà de 16, la visualisation est écartée et le module reçoit `NonMenee(limite_depassee, module, partie)`, une seule fois par module et par partie. Le module est alors partiel sur cette partie s'il a rendu un autre résultat, non mené sinon (ADR-0200).

## Raisons

- Option A retenue : elle tient ES-04 pour toute réponse du processus de travail, et donne un rapport à la place d'un arrêt brutal.
- Option B écartée : elle ne dispense pas de la vérification à la réception.
- Option C écartée : elle déplace le défaut sans le corriger.

## Conséquences

- Le rapport de `pdf-0371.pdf` porte 16 visualisations ; ELA y est partiel sur les deux dernières images, chacune avec `limite_depassee`.
- Une nouvelle évaluation du corpus de référence, avec ce code et le catalogue 0.21.0, est publiée dans `docs/verification/evaluations/reference-1.0.0-catalogue-0.21.0-ERR-0015/` (ADR-0280) : aucun écart ; `pdf-0371.pdf` entre dans la population de ses techniques et de ses règles ; les fiches citent désormais cette évaluation.
- Le catalogue n'est pas réinscrit : l'évaluation de ses indices reste celle de la première passe de T101, et la nouvelle mesure ne contredit aucun niveau ; une réinscription demanderait une version 0.22.0 et une évaluation de plus pour un fichier sur 4 467.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-29 | Création, statut « Proposé » |
| 2026-11-30 | Validé par TheDarkMac pendant la revue de la PR #51 (« Oui, valide ADR-0281 ») : statut « Accepté » |

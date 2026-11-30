# Correctif ERR-0015 — Visualisations bornées à 16 pour tout le fichier

- **Branche** : `correctif/ERR-0015-visualisations-trop-nombreuses`
- **Dates** : 2026-11-29 → 2026-11-30
- **Exigences couvertes** : ES-04 (une réponse du processus de travail que le rapport ne peut pas porter devient une analyse non menée)
- **Décisions** : [ADR-0281](../decisions/ADR-0281-visualisations-bornees-a-la-reception.md), validé pendant la revue de la PR
- **Errata** : [ERR-0015](../errata/ERR-0015-visualisations-trop-nombreuses.md), [ERR-0016](../errata/ERR-0016-tests-du-banc-dependants-du-temps.md)

## Objectif

Corriger le seul écart de l'évaluation de T101 (journal de T101, « Reste à faire ») : l'arrêt brutal de l'analyse de `authentiques/pdf/pdf-0371.pdf`, puis publier une nouvelle évaluation du corpus de référence avec le code corrigé (ADR-0280). Correctif hors tâche, sur sa propre branche (ADR-0005), demandé par TheDarkMac le 2026-11-29 (« Oui, lance le correctif »).

## État initial

- PR [#50](https://github.com/TheDarkMac/AI-detector/pull/50) (T101) : les 16 vérifications vertes sur `8d7a38f` (CodeRabbit ignoré) ; mergée par l'assistant le 2026-11-29 à 19:01:44 UTC après le « Oui, merge si vert » de TheDarkMac, donné alors que GitHub était injoignable depuis le poste, puis « c'est réglé, réessaie » ; commit de merge `0daeee8`.
- Lancements de push sur `0daeee8` : docs 46298533905 vert ; code 46298533933 **en échec**, sur `tests (macos-latest, 3.13)` seulement : un test de T101 dépendant du temps (ERR-0016, traité ici).
- Toujours en attente : voir le « Reste à faire » de T101 et des tâches qui le précèdent.

## Déroulé

1. Cause reproduite pendant T101 : 18 visualisations pour `pdf-0371.pdf` (deux tableaux des versions, seize cartes ELA), refusées à la construction de l'analyse par `ValueError`. Lecture d'ADR-0200, d'ADR-0226, d'ES-04 et de la réception des messages (`_orchestration/travail.py`) : la borne n'est vérifiée qu'à la construction.
2. Branche `correctif/ERR-0015-visualisations-trop-nombreuses` créée depuis `detector` à jour (`0daeee8`).
3. Correction : `_Reception._visualisation` garde les 16 premières visualisations du fichier et note `limite_depassee` une fois par module et par partie au-delà ([ADR-0281](../decisions/ADR-0281-visualisations-bornees-a-la-reception.md), proposé par l'assistant, options écartées comprises). `pdf-0371.pdf` donne un rapport : 16 visualisations, ELA partiel sur les parties 16 et 17.
4. Test : scénario du processus de travail factice, 18 visualisations sur deux parties ; il échoue sans la correction, passe avec elle.
5. Nouvelle évaluation lancée le 2026-11-29, détachée de la session, avec le code corrigé et le catalogue 0.21.0 : partie évaluation, trois fichiers à la fois, journal de reprise.
6. Pendant l'évaluation : le lancement de push du merge de T101 échoue sous macOS 3.13 ; trois tests de `tests/test_reprise.py` rendus indépendants du temps (ERR-0016). ADR-0281, ERR-0015, ERR-0016, renvoi dans l'historique d'ADR-0200.
7. Évaluation finie le 2026-11-30 à 04:20 (heure du poste) : 4 467 fichiers, aucune tentative de réseau, aucun fichier non reproduit, **aucun arrêt brutal, aucun écart** ; 2 analyses interrompues (les deux dérivés de `pdf-0029.pdf`, comme à la seconde passe de T101) ; taux par fichier 8/2 385, 0,3 % [0,2 % ; 0,7 %]. Par rapport à la seconde passe de T101, seul `pdf-0371.pdf` change : analysé, il entre dans la population de ses techniques et de ses règles, et quatre règles s'y déclenchent (R-IMAGE-004 sur une image extraite, R-PAGESPDF-001, R-PAGESPDF-003, R-REVISIONSPDF-002) ; arrêté brutalement, il comptait comme non analysable pour toutes les techniques, il est désormais non applicable pour celles qui ne lisent pas un PDF. Aucun niveau du catalogue ne dépasse sa mesure : catalogue 0.21.0 gardé, non réinscrit (ADR-0281).
8. Rapport publié tel quel dans `docs/verification/evaluations/reference-1.0.0-catalogue-0.21.0-ERR-0015/` ; `python -m banc.fiches --taux` sur lui ; chiffres du texte rédigé de trois fiches mis à jour (pages, versions, double compression) ; page des rapports v1.1 ; matrice ; tests de publication étendus à ce rapport (aucun écart, fiches accordées à lui).
9. Suite complète sous coverage, en 17 minutes 15 : 3 584 tests verts, 4 ignorés (lanceur de l'environnement virtuel, cjpeg de mozjpeg absent), aucun échec ; couverture du paquet et du banc à 100 % ; Ruff, mypy et markdownlint sans erreur ; matrice à jour.
10. PR [#51](https://github.com/TheDarkMac/AI-detector/pull/51) ouverte vers `detector` (commits `510c8fb`, `98614b0`, `cec04b5`, `c101698`, `e2e30bf`).
11. CI de `75d7ee9` : `lint-markdown` en échec sur le seul contrôle des ADR « Proposé » (ADR-0129), comme attendu. ADR-0281 validé par TheDarkMac (« Oui, valide ADR-0281 ») et passé à « Accepté ».

## Problèmes rencontrés

| Problème | Cause | Résolution |
| --- | --- | --- |
| Scénario factice refusé comme message invalide | Un scénario qui envoie sa propre identification doit être déclaré dans `AVEC_IDENTIFICATION`, sinon l'identification est envoyée deux fois | Scénario déclaré |
| GitHub injoignable depuis le poste avant le merge de T101 | Réseau du poste | Attente, merge après le « c'est réglé, réessaie » de TheDarkMac |
| Test du banc en échec sous macOS sur le push du merge de T101 | Attentes sur l'ordre des fils (ERR-0016) | Tests synchronisés par événement, ou à un seul fil |

## Écarts par rapport au découpage

- ERR-0016 est corrigé dans la même PR : un test instable de T101 aurait pu faire échouer la CI de ce correctif.

## Résultat

- `pdf-0371.pdf` donne un rapport ; une réponse du processus de travail qui porte plus de 16 visualisations n'arrête plus l'analyse (ES-04).
- Évaluation du corpus de référence après le correctif : aucun écart ; fiches accordées à elle.
- Vérification locale : 3 584 tests verts, 4 ignorés, couverture 100 % (étape 9).

## Reste à faire

- Relancer le contrôle des lancements de push sur le merge de ce correctif ; celui du merge de T101 (code 46298533933) reste en échec, corrigé ici (ERR-0016).

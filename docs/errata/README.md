# Errata

Toute erreur constatée — d'analyse, de documentation, de décision ou d'exécution — fait l'objet d'un erratum, même si elle est corrigée immédiatement.

## Règles

- Fichier `ERR-NNNN-titre-court.md`, à partir de [`gabarit.md`](gabarit.md), numéro croissant.
- Le document fautif est corrigé, et sa table d'historique (s'il en a une) renvoie à l'erratum.
- L'erratum dit : ce qui était écrit ou fait, ce qui est juste, comment l'erreur a été trouvée, sa cause, et ce qui empêche qu'elle se reproduise.
- Une simple coquille sans incidence sur le sens peut être corrigée sans erratum ; dans le doute, on écrit l'erratum.

## Index

| N° | Titre | Document touché | Tâche | Date |
| --- | --- | --- | --- | --- |
| [ERR-0001](ERR-0001-exigence-f-94-inexistante.md) | Exigence « F-94 » inexistante citée dans le découpage | `00-plan/decoupage-taches.md` | T00 | 2026-10-26 |
| [ERR-0002](ERR-0002-justification-attribuee-sans-source.md) | Justification attribuée à une décision sans qu'elle ait été donnée | `00-plan/decoupage-taches.md` | T00 | 2026-10-26 |
| [ERR-0003](ERR-0003-adresse-du-commit-de-merge.md) | Adresse e-mail du commit de merge non anticipée | `decisions/ADR-0003-identite-des-commits.md` | T01 | 2026-10-26 |
| [ERR-0004](ERR-0004-points-de-tracage-rattaches-a-l-ocr.md) | Points de traçage d'imprimante rattachés à tort à la frontière « OCR » | `00-plan/decoupage-taches.md` | T01 | 2026-10-26 |
| [ERR-0005](ERR-0005-branche-par-defaut-ignoree.md) | Branche par défaut ignorée : Dependabot et l'audit hebdomadaire inactifs | `decisions/ADR-0051-…`, `decisions/ADR-0052-…` | après T10 | 2026-10-26 |
| [ERR-0006](ERR-0006-annulation-des-lancements-de-ci.md) | La CI du code annulait ses propres lancements sur `detector` | `.github/workflows/code.yml` | après T10 | 2026-10-26 |
| [ERR-0007](ERR-0007-merge-de-la-pr-18.md) | PR #18 mergée sans titre fixé ni validation des ADR proposés | commit `4526ccd`, `decisions/ADR-0112-…`, `decisions/ADR-0113-…` | T20 | 2026-10-28 |
| [ERR-0008](ERR-0008-merge-de-la-pr-19.md) | PR #19 mergée sans titre fixé ni validation des ADR proposés : récidive d'ERR-0007 | commit `dfd0216`, `decisions/ADR-0117-…` à `ADR-0122-…` | T21 | 2026-11-12 |
| [ERR-0009](ERR-0009-codecs-charges-apres-les-restrictions.md) | Codecs UTF-16 et Shift_JIS chargés après les restrictions : module `exif` en erreur | `modules/exif/` (0.1.0) | T21 | 2026-11-12 |
| [ERR-0010](ERR-0010-test-de-l-empreinte-du-catalogue.md) | Test de la procédure d'empreinte du catalogue : lignes triées par empreinte, pas par chemin | `tests/test_catalogue.py` | T22 | 2026-11-13 |
| [ERR-0011](ERR-0011-dwtdct-sans-dct.md) | La méthode dwtDct décrite avec une DCT qu'elle n'emploie pas | `catalogue/inventaire-des-marquages.md`, `decisions/ADR-0174-…`, `M-DWTDCT` | T32 | 2026-11-16 |
| [ERR-0012](ERR-0012-encodage-xml-que-expat-ne-lit-pas.md) | Encodage déclaré qu'expat ne lit pas : modules `xmp`, `ooxml` et `odf` en erreur | `modules/_lecture/arbre.py` ; `xmp` (0.7.0), `ooxml` et `odf` (0.3.0) | T52 (complément bureautique) | 2026-11-17 |
| [ERR-0013](ERR-0013-sortie-redirigee-en-cp1252.md) | Sortie de `vk` redirigée sous Windows : écrite en cp1252, arrêtée par la neutralisation | `cli.py`, application d'ADR-0096 | T80 | 2026-11-17 |
| [ERR-0014](ERR-0014-total-des-parties-du-corpus.md) | Description du corpus de référence : total des parties faux | `verification/corpus-de-reference.md` | T101 | 2026-11-26 |
| [ERR-0015](ERR-0015-visualisations-trop-nombreuses.md) | Plus de 16 visualisations : arrêt brutal de l'analyse au lieu d'un rapport | `_orchestration/travail.py`, application d'ADR-0200 | T101 | 2026-11-26 |
| [ERR-0016](ERR-0016-tests-du-banc-dependants-du-temps.md) | Tests du banc en parallèle dépendants du temps : échec sous macOS | `tests/test_reprise.py` | correctif ERR-0015 | 2026-11-29 |
| [ERR-0017](ERR-0017-index-des-decisions-incomplet.md) | Index des décisions arrêté à ADR-0276 | `decisions/README.md` | T102 | 2026-11-30 |
| [ERR-0018](ERR-0018-t105-sautee.md) | T105 sautée dans l'ordre de la V1, puis T103 annoncée comme la dernière tâche | ordre du §4 de `00-plan/decoupage-taches.md` | T105 | 2026-11-30 |

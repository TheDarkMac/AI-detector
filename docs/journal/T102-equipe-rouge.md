# T102 — Équipe rouge : fichiers qui trompent les contrôles

- **Branche** : `tache/T102-equipe-rouge`
- **Dates** : 2026-11-30
- **Exigences couvertes** : §8 du cahier (équipe rouge ; critère « Les fichiers de l'équipe rouge qui passent les contrôles sont documentés dans les limites connues »), NF-09, NF-19 ; ES-07 ; C-01, C-02, RR-03 du modèle de menace
- **Décisions** : ADR-0282 à ADR-0285
- **Errata** : [ERR-0017](../errata/ERR-0017-index-des-decisions-incomplet.md)

## Objectif

Repris du [découpage](../00-plan/decoupage-taches.md) : « Équipe rouge : fichiers qui trompent les contrôles → limites connues », §8 du cahier. Demandé par TheDarkMac le 2026-11-30 (« T102 »).

## État initial

- PR [#51](https://github.com/TheDarkMac/AI-detector/pull/51) (correctif ERR-0015) : les 16 vérifications vertes sur `e940ee2` (CodeRabbit ignoré) ; mergée par l'assistant le 2026-11-30 à 05:08:32 UTC après le « Oui, valide ADR-0281 » (ADR passé à Accepté dans `e940ee2`) et le « Oui, merge si vert » de TheDarkMac ; commit de merge `a36f3a8`.
- Lancements de push sur `a36f3a8` : code 46357609594 et docs 46357609713 verts, vérifiés le 2026-11-30. Le lancement de push du merge de T101 (`0daeee8`, code 46298533933) avait échoué sous macOS 3.13 (ERR-0016, corrigé par le correctif ERR-0015).
- Catalogue 0.21.0 : 151 règles, dont 66 orientées (27 vers l'origine IA, 10 vers la retouche, 22 vers la transformation, 7 vers l'authenticité). Les fiches publient les taux mesurés par T101 ; aucune attaque n'avait été faite.
- Toujours en attente : voir le « Reste à faire » du correctif ERR-0015, de T101 et des tâches qui les précèdent.

## Déroulé

1. Lecture du §8 du cahier, d'ADR-0019 (contournements publiés), d'ADR-0275 (retouches soignées renvoyées à T102), du modèle de menace (C-01, C-02, C-04, RR-03, RR-04, §11 : révision après T102), des conditions et des limites de chaque règle orientée du catalogue, et des rubriques « Limites connues » des fiches.
2. Quatre questions à TheDarkMac, en un lot, toutes retenues sur recommandation : les deux sens, chaque règle orientée visée ([ADR-0282](../decisions/ADR-0282-portee-de-l-equipe-rouge.md)) ; petits fichiers au dépôt, vérifiés par un test ([ADR-0283](../decisions/ADR-0283-fichiers-de-l-equipe-rouge-au-depot.md)) ; contournements publiés, corrigés à part ([ADR-0284](../decisions/ADR-0284-contournements-publies-corriges-a-part.md)) ; retouches soignées par des scripts informés des règles ([ADR-0285](../decisions/ADR-0285-retouches-soignees-par-scripts-informes.md)).
3. Branche `tache/T102-equipe-rouge` créée depuis `detector` à jour (`a36f3a8`).
4. Essais, dans le bloc-notes de la session, de chaque famille d'attaques sur `vk` : déclarations effacées ou écrites autrement (EXIF, XMP, IPTC, PNG) ; cinq formes du XMP (tenues) ; blocs PNG après `IEND` et mots-clés à une autre casse ; tables d'appareil par `cjpeg -qtables` ; filigrane dwtDct après recadrage et recompression ; collage recompressé ; PDF retouché réécrit par Ghostscript et pdftocairo, aplati en images ; fichiers polyglottes JPEG et PDF (tenus).
5. Cause de la disparition de l'indice modéré du cache après `pdftocairo`, cherchée dans le module avant de la classer : l'interprète de `pagespdf` relevé sur le fichier réécrit ne contient plus le texte que le rectangle cachait ; Poppler l'a retiré. C'est une limite (ce que le logiciel de réécriture garde), pas un défaut du module.
6. `tests/donnees/equiperouge/generer_equiperouge.py` : 85 fichiers, 1,7 Mio ; `attaques.toml` : 25 attaques, 71 cas. Chaque affirmation des textes du manifeste vérifiée par une analyse (R-EXIF-009 sur l'accusation d'ER-007, R-C2PA-008 sur ER-022, R-C2PA-009 en plus de R-C2PA-006 sur ER-024, texte affiché d'un nom déguisé non masqué).
7. `tests/test_equipe_rouge.py` : analyses de chaque fichier, quatre à la fois ; un test par cas ; manifeste, fichiers cités, règles orientées toutes visées, publication dans les fiches et la page, totaux de la page ; polyglotte en deux parties ; octets après `IEND` signalés. Les manifestes C2PA sont signés pendant le test (`tests/c2pa_essai.py`).
8. Limites connues de 18 fiches complétées (ER cités, ligne d'historique, module inchangé), copiées dans le paquet par `python -m banc.fiches` ; [page de l'équipe rouge](../verification/equipe-rouge.md) ; modèle de menace v1.6 ; matrice (NF-09, NF-19, ES-19) ; découpage v0.49 ; guide de la vérification v1.6 ; historiques d'ADR-0019 et d'ADR-0275.
9. Index des décisions arrêté à ADR-0276 ([ERR-0017](../errata/ERR-0017-index-des-decisions-incomplet.md)) : ADR-0277 à ADR-0285 ajoutés, `tests/test_registres.py`.
10. Suite complète sous coverage, en 17 minutes : 3 687 tests verts, 4 ignorés (lanceur de l'environnement virtuel, cjpeg de mozjpeg absent), un échec : `test_chaque_regle_orientee_est_visee`, R-XMP-002 et R-XMP-003 (retouche et montage par IA déclarés) n'étaient visées par aucun cas. Deux cas ajoutés à `ER-001`, fichiers régénérés ; tests de l'équipe rouge, des index, de la publication, des taux publiés et de la matrice relancés : 184 verts. Couverture de tout le paquet et du banc à 100 % ; Ruff, mypy et markdownlint sans erreur.
11. PR [#52](https://github.com/TheDarkMac/AI-detector/pull/52) ouverte vers `detector` (commits `69b452a`, `39b42fc`, `2cf7b6a`, `6660e3b`).

## Problèmes rencontrés

| Problème | Cause | Résolution |
| --- | --- | --- |
| Témoin Olympus sans indice d'authenticité | Jeu de tables choisi par la marque, pas par l'empreinte de la règle ; puis troisième table d'Olympus non écrite par `cjpeg` (`-qslots 0,1,1`) | Tables choisies par les empreintes que nomme la règle ; une table par composante |
| Échappements `\u…` du générateur devenus des caractères littéraux (espace sans chasse, lettres cyrilliques, BOM du paquet XMP) | Outil d'écriture de l'assistant (piège connu) | Relevé des caractères non français, échappements rétablis |
| PNG de 138 Kio par cas | Échantillon dwtDct de 256 sur 256 pixels pris comme source des blocs texte | Source de 32 sur 32 pixels : 1,6 Mio pour tout le dossier |
| Contrôle du manifeste en échec | Un cas fabriqué sans témoin (`capture-hors-liste`) exigeait `temoin_porte` | Contrôle limité aux cas qui nomment un témoin |
| Index des décisions incomplet | Inscription manuelle oubliée depuis T101 | ERR-0017, test |
| R-XMP-002 et R-XMP-003 sans attaque | Déclarations de retouche par IA oubliées dans la liste des cas ; trouvé par le test de couverture des règles | Deux cas ajoutés à `ER-001` |

## Écarts par rapport au découpage

- T102 ajoute un test des index (`tests/test_registres.py`), pour l'erratum ERR-0017 trouvé pendant la tâche.
- Les limites des règles du catalogue ne sont pas récrites (ADR-0284) : le catalogue reste 0.21.0.

## Résultat

- 25 attaques : 20 contournent un contrôle, 5 tiennent ; 12 limites montrées étaient publiées, 8 sont nouvelles (`ER-004`, `ER-005`, `ER-009`, `ER-013`, `ER-016`, `ER-017`, `ER-018`, `ER-020`). Fausses accusations fortes : `ER-007`, `ER-014`, `ER-022` ; indice fort d'authenticité sur une image générée : `ER-011`.
- Chaque contournement est cité dans les limites connues des fiches de ses modules et décrit dans `docs/verification/equipe-rouge.md` ; `tests/test_equipe_rouge.py` le vérifie à chaque passage de la CI.

## Reste à faire

- Limites des règles du catalogue à compléter, dans une tâche à part qui changera la version du catalogue (ADR-0284) : R-TEXTEPNG-001 à R-TEXTEPNG-005 (blocs après `IEND`, mots-clés à la casse exacte) ; R-IMAGE-001 à R-IMAGE-007 (un bloc EXIF minimal les éteint) ; R-DWTDCT-003 (4:2:0 en qualité 90) ; R-REVISIONSPDF-002 et R-REVISIONSPDF-003 (réécriture complète) ; R-PAGESPDF-002 (texte reposé sur le cache, réécriture qui retire le texte caché) ; R-PAGESPDF-004 (réécriture qui redécoupe la police).
- Contournements à fermer éventuellement, chacun dans sa tâche, avec une nouvelle évaluation si un constat change (ADR-0280) : lecture des blocs PNG après `IEND` ; mots-clés PNG sans égard à la casse ; noms de générateurs comparés après repli des confusables (UTS #39, déjà employé par `caracteres`) ; comparaison du texte reposé sur un cache au texte caché.
- Documentation utilisateur (T103) : dire qu'un indice de déclaration, même fort, se fabrique (`ER-007`, `ER-014`, `ER-022`), et qu'un indice d'authenticité tiré des tables se recopie (`ER-011`).
- Retouches faites à la main dans un éditeur, fichiers réels de générateurs : attaques possibles dans une nouvelle version du manifeste (ADR-0285).

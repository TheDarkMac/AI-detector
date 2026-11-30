# T105 — Recueil d'avis de vérificateurs : protocole, documents et trousse de séance

- **Branche** : `tache/T105-recueil-d-avis`
- **Dates** : 2026-11-30
- **Exigences couvertes** : §10 du cahier, « Validation du besoin auprès d'utilisateurs réels avant de figer le périmètre » (première partie) ; ADR-0026
- **Décisions** : ADR-0290 à ADR-0293
- **Errata** : ERR-0018

## Objectif

Repris du [découpage](../00-plan/decoupage-taches.md) : « Recueil d'avis de vérificateurs sur un prototype, après T30 (ADR-0026) ». ADR-0026 demande qu'un prototype soit soumis à quelques vérificateurs, que leurs avis soient consignés dans `docs/` et qu'un changement de périmètre donne un nouvel ADR, avec consentement et minimisation des données collectées. Demandé par TheDarkMac le 2026-11-30 (« T105 »).

## État initial

- PR [#53](https://github.com/TheDarkMac/AI-detector/pull/53) (T103) : les 16 vérifications vertes sur `bdd4300` (CodeRabbit ignoré) ; mergée par l'assistant le 2026-11-30 à 10:18:18 UTC après le « Oui, merge si vert » de TheDarkMac ; commit de merge `78c5b63`. Les mentions ont été acceptées avec le merge, sans demande de changement.
- Lancements de push sur `78c5b63` : code 46398738772 et docs 46398738690 verts, vérifiés le 2026-11-30.
- Après le merge, l'assistant avait annoncé T103 comme la dernière tâche de la V1 ; T105, placée après T30 dans l'ordre du §4, n'avait jamais été menée ([ERR-0018](../errata/ERR-0018-t105-sautee.md)).
- Toujours en attente : voir le « Reste à faire » de T103 et des tâches qui le précèdent.

## Déroulé

1. Lecture d'ADR-0026, d'ADR-0009 (public), d'ADR-0012 (périmètre provisoire), du §4 et du §10 du cahier, de l'analyse critique (A-15, A-57), de l'analyse des traitements au regard du RGPD et de la page de l'équipe rouge.
2. Constat de l'écart d'ordre : T105 n'a aucune entrée au journal, alors que le §4 la place juste après T30 ; erratum ERR-0018.
3. Quatre questions à TheDarkMac, en un lot, toutes retenues sur recommandation : recueil en deux temps ([ADR-0290](../decisions/ADR-0290-recueil-d-avis-en-deux-temps.md)) ; séance guidée et questionnaire ([ADR-0291](../decisions/ADR-0291-seance-guidee.md)) ; comptes rendus anonymisés, consentement hors du dépôt ([ADR-0292](../decisions/ADR-0292-donnees-des-participants.md)) ; roue construite localement et trousse ([ADR-0293](../decisions/ADR-0293-prototype-en-roue-et-trousse-de-seance.md)).
4. Branche `tache/T105-recueil-d-avis` créée depuis `detector` à jour (`78c5b63`).
5. Choix des huit fichiers de la trousse : chaque candidat de `tests/donnees/` analysé par la bibliothèque, règles relevées ; retenus ceux qui portent une lecture à observer (déclaration non signée dans une photo authentique, `ER-007` ; preuve C2PA ; filigrane dwtDct de SDXL, que la bibliothèque publique pose sur n'importe quelle image, `ER-014` ; déclarations effacées, `ER-001` ; double compression et carte ELA ; PDF modifié après signature ; texte masqué ; photo sans constat). `metadonnees/photo.jpg`, d'abord envisagée comme photo authentique, écartée : elle porte un indice fort vers l'origine IA (R-XMP-001).
6. Manifeste C2PA d'essai : avec la liste livrée, le signataire d'essai n'est pas reconnu (R-C2PA-004, R-C2PA-008) ; avec la liste d'essai, preuve R-C2PA-001 et R-C2PA-007. La trousse porte donc sa liste, et la notice la fait employer pour tous les fichiers. Image signée : `ela/simple_92.jpg`, pour ne pas montrer trois fois la même photo.
7. `tests/c2pa_essai.py` déplacé dans `banc/c2pa_essai.py`, chemin des échantillons ajusté ; `test_c2pa.py`, `test_confiance.py`, `test_equipe_rouge.py` l'importent depuis `banc`. `banc/recueil.py` : `python -m banc.recueil DOSSIER [--roue FICHIER.whl]` construit la trousse dans un dossier absent ou vide, puis analyse chaque fichier et échoue sur un écart à la grille.
8. Essai complet du parcours du participant : roue construite par `uv build --wheel` (uv 0.13.5 installé dans un environnement de l'espace de travail de la session), trousse construite et vérifiée en 16 secondes, `sha256sum -c EMPREINTES.txt` sans erreur, roue installée par pip dans un environnement neuf sous Python 3.13.5 (dépendances téléchargées depuis PyPI), `vk --confiance confiance --rapport rapports fichiers/f02.jpg` : preuve vers l'origine IA, avertissement de la liste fournie par l'utilisateur, rapports écrits.
9. Documents dans `docs/verification/recueil-d-avis/` : protocole (`README.md`), information et consentement, guide de l'animateur avec la grille des fichiers, questionnaire, gabarit de compte rendu, sommaire vide des comptes rendus (`avis/README.md`).
10. `tests/test_recueil.py` : trousse construite par `main`, contenu, noms neutres, empreintes, notice (date limite, commande, aucun mot qui trahirait un fichier), dossier non vide refusé, roue introuvable, écarts signalés (contenus échangés, fichier vide refusé), code de sortie sur écart ; documents liés ; grille qui cite chaque fichier, sa source et ses règles ; profils du gabarit ; comptes rendus publiés sans adresse électronique ni numéro de téléphone, au profil d'ADR-0009, inscrits au sommaire.
11. Documents tenus à jour : découpage v0.51, registre des arbitrages v1.17, `docs/verification/README.md` v1.7, analyse des traitements v1.2 (recueil hors périmètre de l'outil), historique d'ADR-0026, index des décisions, des errata et du journal.
12. Suite complète sous coverage, en 24 minutes 55 : 3 750 tests verts, 4 ignorés (lanceur de l'environnement virtuel, cjpeg de mozjpeg absent) ; une ligne non couverte, `sys.exit(main())` de `banc/recueil.py`. Test ajouté qui lance `python -m banc.recueil` dans un sous-processus : `banc/recueil.py` couvert à 100 % ; tout le paquet et le banc à 100 %. Ruff, mypy et markdownlint sans erreur.

13. PR [#54](https://github.com/TheDarkMac/AI-detector/pull/54) ouverte vers `detector` (commits `2b175fb`, `be00b98`, `cfda384`, `73f0fa2`, `58321f7`, `cced354`).

## Problèmes rencontrés

| Problème | Cause | Résolution |
| --- | --- | --- |
| `metadonnees/photo.jpg` porte R-XMP-001 | Échantillon écrit pour les tests de métadonnées, qui déclare une création par IA | Photo authentique de la trousse prise dans l'équipe rouge (`er007-temoin.jpg`) |
| Script d'essai : `No module named 'banc'` | Script lancé hors de la racine du dépôt sur le chemin d'import | `PYTHONPATH=.` pour l'essai ; `python -m banc.recueil` depuis la racine dans le protocole |
| Ruff : imports à trier, ligne trop longue, assertion composée | `banc.c2pa_essai` est un import du dépôt, rangé avec `voight_kampff` ; docstring allongée par le nouveau chemin | `ruff check --fix`, docstring repliée, assertion scindée |
| Liens écrits de mémoire vers ADR-0170 et ADR-0048 | Noms de fichiers supposés (« manifestes C2PA d'essai », publication) | Liens vérifiés sur le dossier des décisions et corrigés (ADR-0170 règles du module c2pa ; ADR-0041, ADR-0069 pour la publication) avant tout commit |
| `sys.exit(main())` de `banc/recueil.py` non couvert | Commande jamais lancée par `python -m` dans les tests | Test en sous-processus, comme pour `banc.inscription` |
| Phrase « relire le texte révélé » dans la grille | Le texte d'un document est masqué par défaut au rapport (catégorie « contenu du fichier ») | Récrite : afficher le texte masqué dans un traitement de texte |

## Écarts par rapport au découpage

- T105 est menée après T103 au lieu de suivre T30 (ERR-0018).
- T105 est coupée en deux (ADR-0290) : cette PR livre le matériel ; les avis et les décisions de périmètre viennent au complément de T105.
- `banc/c2pa_essai.py` remplace `tests/c2pa_essai.py` ; l'outil, le catalogue, les schémas et les modules ne changent pas.

## Résultat

- Protocole et documents du recueil dans `docs/verification/recueil-d-avis/`.
- Trousse de séance par `python -m banc.recueil`, vérifiée à chaque construction et par `tests/test_recueil.py`.

## Reste à faire

- Relecture par TheDarkMac, dans la PR, du protocole, de l'information et du consentement, du guide et du questionnaire : ce sont des textes qu'il remettra lui-même à des personnes.
- Recrutement, séances, comptes rendus relus, synthèse et ADR de périmètre : complément de T105, mené par TheDarkMac pour les séances.
- Le périmètre V1 reste provisoire jusqu'au merge du complément de T105 (ADR-0012, ADR-0290).
- Toujours ouverts : voir le « Reste à faire » de T103.

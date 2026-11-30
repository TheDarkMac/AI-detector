# Registre des décisions (ADR)

Un ADR (*Architecture Decision Record*) consigne une décision, son contexte, **les options écartées et pourquoi**, et ses conséquences.

## Règles

- Un fichier par décision : `ADR-NNNN-titre-court.md`, numéro croissant, jamais réutilisé.
- Copier [`gabarit.md`](gabarit.md).
- Un ADR accepté n'est plus modifié sur le fond. Pour changer d'avis, on écrit un nouvel ADR qui le **remplace**, et on passe l'ancien au statut « Remplacé par ADR-NNNN ». Les corrections de forme (coquille, lien) sont admises et notées en bas du fichier.
- Statuts possibles : `Proposé`, `Accepté`, `Remplacé par ADR-NNNN`, `Abandonné`.
- Une décision rejetée mérite aussi un ADR (statut `Abandonné`) si l'option a été sérieusement envisagée.
- « Décideur » indique qui a tranché : TheDarkMac, ou une proposition de l'assistant validée par TheDarkMac.

## Index

| N° | Titre | Statut | Date |
| --- | --- | --- | --- |
| [ADR-0001](ADR-0001-flux-de-travail-git.md) | Flux de travail git : branches, PR et protections | Accepté | 2026-10-26 |
| [ADR-0002](ADR-0002-exclusion-fichiers-assistant.md) | Exclusion locale de `CLAUDE.md` et `.claude/` | Accepté | 2026-10-26 |
| [ADR-0003](ADR-0003-identite-des-commits.md) | Identité des commits et absence de co-auteur | Accepté | 2026-10-26 |
| [ADR-0004](ADR-0004-conventions-de-documentation.md) | Conventions de documentation | Accepté | 2026-10-26 |
| [ADR-0005](ADR-0005-nommage-branches-et-commits.md) | Nommage des branches et messages de commit | Accepté | 2026-10-26 |
| [ADR-0006](ADR-0006-ci-documentaire.md) | Intégration continue documentaire | Accepté | 2026-10-26 |
| [ADR-0007](ADR-0007-adresse-des-commits-de-merge.md) | Adresse e-mail des commits de merge créés par GitHub | Accepté | 2026-10-26 |
| [ADR-0008](ADR-0008-objectif-principal.md) | Objectif principal : provenance et intégrité, accent sur l'origine IA | Accepté | 2026-10-26 |
| [ADR-0009](ADR-0009-public-cible.md) | Public cible prioritaire : journalistes et vérificateurs de faits | Accepté | 2026-10-26 |
| [ADR-0010](ADR-0010-distribution-et-traitement-local.md) | Distribution en ligne de commande et bibliothèque, traitement local hors ligne | Accepté | 2026-10-26 |
| [ADR-0011](ADR-0011-licence-apache-2.md) | Logiciel libre et gratuit sous licence Apache-2.0 | Accepté | 2026-10-26 |
| [ADR-0012](ADR-0012-perimetre-v1.md) | Périmètre de la première version | Accepté | 2026-10-26 |
| [ADR-0013](ADR-0013-module-texte.md) | Module texte réduit aux contrôles déterministes | Accepté | 2026-10-26 |
| [ADR-0014](ADR-0014-controle-avant-publication.md) | Contrôle avant publication limité aux métadonnées en V1 | Accepté | 2026-10-26 |
| [ADR-0015](ADR-0015-lots-flux-et-anteriorite.md) | Analyse par lots, flux, analyse groupée et recherche d'antériorité | Accepté | 2026-10-26 |
| [ADR-0016](ADR-0016-frontiere-sans-ia.md) | Frontière du « sans IA » : seuils calibrés admis, apprentissage exclu | Accepté | 2026-10-26 |
| [ADR-0017](ADR-0017-services-tiers-et-ocr.md) | Services tiers à base d'IA optionnels, lecture des documents numérisés exclue | Accepté | 2026-10-26 |
| [ADR-0018](ADR-0018-synthese-et-graduation.md) | Synthèse sans verdict et graduation fixe des indices | Accepté | 2026-10-26 |
| [ADR-0019](ADR-0019-publicite-des-regles.md) | Règles, seuils et limites entièrement publics | Accepté | 2026-10-26 |
| [ADR-0020](ADR-0020-langue-et-cadre-legal.md) | Français en V1, cadre légal de l'Union européenne | Accepté | 2026-10-26 |
| [ADR-0021](ADR-0021-definition-de-la-preuve.md) | Définition de la preuve | Accepté | 2026-10-26 |
| [ADR-0022](ADR-0022-hypotheses-distinguees.md) | Hypothèses distinguées : rubrique obligatoire de chaque fiche technique | Accepté | 2026-10-26 |
| [ADR-0023](ADR-0023-reproductibilite.md) | Reproductibilité à entrées égales et analyse non interrompue | Accepté | 2026-10-26 |
| [ADR-0024](ADR-0024-methode-de-verification.md) | Une méthode de vérification par exigence | Accepté | 2026-10-26 |
| [ADR-0025](ADR-0025-exports-et-accessibilite.md) | Exports HTML et JSON, accessibilité WCAG 2.2 AA | Accepté | 2026-10-26 |
| [ADR-0026](ADR-0026-validation-du-besoin.md) | Validation du besoin sur prototype, étude d'usage hors V1 | Accepté | 2026-10-26 |
| [ADR-0027](ADR-0027-methode-du-modele-de-menace.md) | Méthode du modèle de menace : STRIDE et cas d'abus | Accepté | 2026-10-26 |
| [ADR-0028](ADR-0028-niveau-d-isolation.md) | Niveau d'isolation : un processus restreint par fichier | Accepté | 2026-10-26 |
| [ADR-0029](ADR-0029-integrite-du-catalogue.md) | Intégrité du catalogue et de la liste de confiance : livrés avec l'outil | Accepté | 2026-10-26 |
| [ADR-0030](ADR-0030-portee-de-nf-17-en-local.md) | Portée de NF-17 en local : journal et horodatage optionnels, aucune trace par défaut | Accepté | 2026-10-26 |
| [ADR-0031](ADR-0031-empreinte-donnee-identifiante.md) | L'empreinte du fichier est une donnée identifiante | Accepté | 2026-10-26 |
| [ADR-0032](ADR-0032-double-usage.md) | Fonctions à double usage admises en V2 avec garde-fous | Accepté | 2026-10-26 |
| [ADR-0033](ADR-0033-politique-des-requetes-sortantes.md) | Politique des requêtes sortantes : aucune URL du fichier résolue sans confirmation | Accepté | 2026-10-26 |
| [ADR-0034](ADR-0034-langage-python.md) | Langage : Python 3.12 ou ultérieur | Accepté | 2026-10-26 |
| [ADR-0035](ADR-0035-systemes-et-mecanismes-d-isolation.md) | Systèmes de la V1 et mécanismes d'isolation : Linux en référence, macOS et Windows | Accepté | 2026-10-26 |
| [ADR-0036](ADR-0036-processus-de-travail-et-protocole.md) | Processus de travail : un interpréteur neuf par fichier, échange en JSON | Accepté | 2026-10-26 |
| [ADR-0037](ADR-0037-gestion-des-dependances.md) | Gestion des dépendances : uv et verrou à empreintes | Accepté | 2026-10-26 |
| [ADR-0038](ADR-0038-format-du-catalogue.md) | Format du catalogue : TOML validé par JSON Schema | Accepté | 2026-10-26 |
| [ADR-0039](ADR-0039-expressions-regulieres-re2.md) | Expressions régulières du catalogue : RE2 | Accepté | 2026-10-26 |
| [ADR-0040](ADR-0040-empreinte-sha-256.md) | Empreinte cryptographique : SHA-256 | Accepté | 2026-10-26 |
| [ADR-0041](ADR-0041-canal-de-distribution.md) | Canal de distribution : PyPI avec attestations de provenance | Accepté | 2026-10-26 |
| [ADR-0042](ADR-0042-modules-et-extension.md) | Modules d'analyse : découverte interne, manifeste déclaratif | Accepté | 2026-10-26 |
| [ADR-0043](ADR-0043-politique-des-bibliotheques.md) | Politique des bibliothèques : Python pur d'abord | Accepté | 2026-10-26 |
| [ADR-0044](ADR-0044-titre-des-commits-de-merge.md) | Titre des commits de merge : toujours fixé à la main | Accepté | 2026-10-26 |
| [ADR-0045](ADR-0045-nom-du-projet.md) | Nom du projet : Voight-Kampff | Accepté | 2026-10-26 |
| [ADR-0046](ADR-0046-visibilite-du-depot.md) | Visibilité du dépôt : public | Accepté | 2026-10-26 |
| [ADR-0047](ADR-0047-formatage-et-analyse-statique.md) | Formatage et analyse statique : Ruff et mypy strict | Accepté | 2026-10-26 |
| [ADR-0048](ADR-0048-cadre-de-tests.md) | Tests : pytest et coverage.py | Accepté | 2026-10-26 |
| [ADR-0049](ADR-0049-construction-du-paquet.md) | Construction du paquet : uv_build, épinglé avec empreintes | Accepté | 2026-10-26 |
| [ADR-0050](ADR-0050-numero-de-version.md) | Numéro de version écrit dans `pyproject.toml` | Accepté | 2026-10-26 |
| [ADR-0051](ADR-0051-integration-continue-du-code.md) | Intégration continue du code : trois systèmes, Python 3.12 à 3.14 | Accepté | 2026-10-26 |
| [ADR-0052](ADR-0052-surveillance-des-failles.md) | Surveillance des failles : pip-audit et Dependabot | Accepté | 2026-10-26 |
| [ADR-0053](ADR-0053-branche-par-defaut.md) | Branche par défaut : `detector` | Accepté | 2026-10-26 |
| [ADR-0054](ADR-0054-representation-du-modele.md) | Représentation du modèle : dataclasses figées et JSON Schema écrits à la main | Accepté | 2026-10-26 |
| [ADR-0055](ADR-0055-cinq-directions.md) | Cinq directions de constat : « transformation » ajoutée à F-81 | Accepté | 2026-10-26 |
| [ADR-0056](ADR-0056-raisons-des-analyses-non-menees.md) | Raisons des analyses non menées : liste fermée, phrase par gabarit | Accepté | 2026-10-26 |
| [ADR-0057](ADR-0057-marquage-des-donnees-identifiantes.md) | Données identifiantes marquées par l'observation, au module qui la produit | Accepté | 2026-10-26 |
| [ADR-0058](ADR-0058-observation-et-constat.md) | Structure de l'observation et du constat | Accepté | 2026-10-26 |
| [ADR-0059](ADR-0059-rapport-et-couverture.md) | Structure du rapport et de la couverture | Accepté | 2026-10-26 |
| [ADR-0060](ADR-0060-resultats-d-un-module-en-erreur.md) | Résultats d'un module en erreur : écartés | Accepté | 2026-10-26 |
| [ADR-0061](ADR-0061-interface-d-un-module.md) | Interface d'un module : une fonction et un contexte | Accepté | 2026-10-26 |
| [ADR-0062](ADR-0062-message-de-fin-de-module.md) | Message « module » : fin de chaque module dans le protocole | Accepté | 2026-10-26 |
| [ADR-0063](ADR-0063-desactivation-et-liste-des-modules.md) | Désactivation des modules et liste en ligne de commande | Accepté | 2026-10-26 |
| [ADR-0064](ADR-0064-manifeste-des-modules.md) | Manifeste des modules : contenu, validation, ordre d'exécution | Accepté | 2026-10-26 |
| [ADR-0065](ADR-0065-lancement-et-reception.md) | Lancement du processus de travail et réception de ses messages | Accepté | 2026-10-26 |
| [ADR-0066](ADR-0066-licence-mit-abandonnee.md) | Passage à la licence MIT | Abandonné | 2026-10-26 |
| [ADR-0067](ADR-0067-fichier-licence-et-declaration.md) | Fichier LICENSE et déclaration de licence du paquet | Accepté | 2026-10-27 |
| [ADR-0068](ADR-0068-numerotation-des-versions.md) | Numérotation des versions publiées | Accepté | 2026-10-27 |
| [ADR-0069](ADR-0069-controles-de-la-publication.md) | Contrôles de la publication : étiquette sur `detector`, pré-version marquée | Accepté | 2026-10-27 |
| [ADR-0070](ADR-0070-identification-du-format.md) | Identification du format par le contenu : vocabulaire, signatures, fin logique | Accepté | 2026-10-27 |
| [ADR-0071](ADR-0071-fichiers-polyglottes.md) | Fichiers polyglottes : chaque format reconnu est analysé | Accepté | 2026-10-27 |
| [ADR-0072](ADR-0072-signalements-de-l-identification.md) | Signalements de l'identification : dans la rubrique Identification | Accepté | 2026-10-27 |
| [ADR-0073](ADR-0073-resultat-et-resume-avant-le-rapport.md) | Avant le rapport : résultat d'analyse et résumé sans donnée identifiante | Accepté | 2026-10-27 |
| [ADR-0074](ADR-0074-texte-colle-reporte.md) | Texte collé : reporté à T80 | Accepté | 2026-10-27 |
| [ADR-0075](ADR-0075-soumission-et-refus.md) | Soumission : ouverture, empreinte vérifiée en fin d'analyse, refus, codes de sortie | Accepté | 2026-10-27 |
| [ADR-0076](ADR-0076-limites-comptees-et-limites-du-systeme.md) | Limites comptées et limites du système : un budget mixte | Accepté | 2026-10-27 |
| [ADR-0077](ADR-0077-valeurs-des-limites.md) | Valeurs des limites : modérées, fixes en V1, refus « hors limites » | Accepté | 2026-10-27 |
| [ADR-0078](ADR-0078-budget-d-un-module-et-raisons.md) | Budget d'un module et raisons des dépassements | Accepté | 2026-10-27 |
| [ADR-0079](ADR-0079-restrictions-sous-linux.md) | Restrictions sous Linux : Landlock sans règle, liste de refus seccomp | Accepté | 2026-10-27 |
| [ADR-0080](ADR-0080-restrictions-sous-macos.md) | Restrictions sous macOS : profil Seatbelt, mémoire surveillée par le principal | Accepté | 2026-10-27 |
| [ADR-0081](ADR-0081-restrictions-sous-windows.md) | Restrictions sous Windows : Job Object posé par le travail, intégrité basse | Accepté | 2026-10-27 |
| [ADR-0082](ADR-0082-fuzzing-par-hypothesis.md) | Fuzzing des analyseurs par Hypothesis | Accepté | 2026-10-27 |
| [ADR-0083](ADR-0083-verification-de-l-isolation.md) | Vérification de l'isolation : depuis un module, et code restreint hors de la couverture | Accepté | 2026-10-27 |
| [ADR-0084](ADR-0084-langage-des-regles.md) | Langage des règles : conditions fermées, toutes requises ; règles appliquées par un module | Accepté | 2026-10-27 |
| [ADR-0085](ADR-0085-version-date-et-registre-du-catalogue.md) | Version, date et registre du catalogue | Accepté | 2026-10-27 |
| [ADR-0086](ADR-0086-catalogue-fourni-par-l-utilisateur.md) | Catalogue fourni par l'utilisateur : il remplace le catalogue livré | Accepté | 2026-10-27 |
| [ADR-0087](ADR-0087-techniques-hors-v1.md) | Techniques hors V1 : une liste de l'outil, à côté des modules | Accepté | 2026-10-27 |
| [ADR-0088](ADR-0088-fichiers-et-empreinte-du-catalogue.md) | Fichiers, empreinte et limites du catalogue | Accepté | 2026-10-27 |
| [ADR-0089](ADR-0089-motifs-re2-et-evaluation.md) | Motifs RE2 admis et évaluation des conditions | Accepté | 2026-10-27 |
| [ADR-0090](ADR-0090-constat-d-une-regle.md) | Constat d'une règle : cité par son identifiant, contrôlé par le processus principal | Accepté | 2026-10-27 |
| [ADR-0091](ADR-0091-texte-des-phrases-dans-la-regle.md) | Texte des phrases de constat dans la règle du catalogue | Accepté | 2026-10-28 |
| [ADR-0092](ADR-0092-ecriture-des-rapports.md) | Écriture des rapports par la commande : `--rapport DOSSIER`, nommés par le rang | Accepté | 2026-10-28 |
| [ADR-0093](ADR-0093-levee-du-masquage.md) | Levée du masquage : `--reveler CATEGORIE`, une catégorie à la fois | Accepté | 2026-10-28 |
| [ADR-0094](ADR-0094-html-par-la-bibliotheque-standard.md) | Rapport HTML écrit par la bibliothèque standard, sans script, sous politique stricte | Accepté | 2026-10-28 |
| [ADR-0095](ADR-0095-export-json-masque.md) | Export JSON : schéma du rapport 0.2.0, données masquées absentes, `masquage` en tête | Accepté | 2026-10-28 |
| [ADR-0096](ADR-0096-neutralisation-des-caracteres-invisibles.md) | Neutralisation des caractères de contrôle et bidirectionnels, à l'écriture de chaque sortie | Accepté | 2026-10-28 |
| [ADR-0097](ADR-0097-regles-citees-et-interface-d-export.md) | L'analyse porte les règles qu'elle cite ; interface publique d'export | Accepté | 2026-10-28 |
| [ADR-0098](ADR-0098-contenu-ordre-et-textes-du-rapport.md) | Contenu, ordre et textes du rapport et du résumé du terminal | Accepté | 2026-10-28 |
| [ADR-0099](ADR-0099-banc-outil-du-depot.md) | Banc d'évaluation : outil du dépôt, hors du paquet publié | Accepté | 2026-10-28 |
| [ADR-0100](ADR-0100-evaluation-sans-reseau.md) | Évaluation sans réseau : espace de noms réseau vide et crochet d'audit | Accepté | 2026-10-28 |
| [ADR-0101](ADR-0101-bornes-des-niveaux-et-cible.md) | Bornes des niveaux d'indice et cible du taux par fichier : 1 % et 5 %, borne de Wilson | Accepté | 2026-10-28 |
| [ADR-0102](ADR-0102-matrice-de-verification.md) | Matrice de vérification : marqueurs dans les tests, fichier TOML, rendu vérifié | Accepté | 2026-10-28 |
| [ADR-0103](ADR-0103-manifeste-du-corpus.md) | Manifeste du corpus : catégories, parties par groupe, origine et provenance | Accepté | 2026-10-28 |
| [ADR-0104](ADR-0104-definition-des-mesures.md) | Définition des mesures : par technique et catégorie, par règle, par fichier | Accepté | 2026-10-28 |
| [ADR-0105](ADR-0105-rapport-d-evaluation-et-corpus-d-essai.md) | Rapport d'évaluation, codes de sortie et corpus d'essai | Accepté | 2026-10-28 |
| [ADR-0106](ADR-0106-contenu-et-controles-de-la-matrice.md) | Contenu et contrôles de la matrice : principes numérotés, cas d'usage, états | Accepté | 2026-10-28 |
| [ADR-0107](ADR-0107-effectif-et-borne-dans-l-evaluation.md) | Évaluation d'une règle : effectif et borne supérieure au catalogue, niveau contrôlé | Accepté | 2026-10-28 |
| [ADR-0108](ADR-0108-resultats-identiques.md) | Résultats identiques : le rapport entier, à la date et au nom du fichier près | Accepté | 2026-10-28 |
| [ADR-0109](ADR-0109-forme-du-test-de-reproductibilite.md) | Forme du test de reproductibilité : tests, banc et commande `vk --comparer` | Accepté | 2026-10-28 |
| [ADR-0110](ADR-0110-variations-locales-et-entre-systemes.md) | Conditions variées : sur un poste, et entre systèmes et versions de Python en CI | Accepté | 2026-10-28 |
| [ADR-0111](ADR-0111-interpreteur-dans-les-versions.md) | Interpréteur Python dans la rubrique Versions ; schéma du rapport 0.3.0 | Accepté | 2026-10-28 |
| [ADR-0112](ADR-0112-comparaison-de-deux-rapports.md) | Comparaison de deux rapports : natures des écarts, garantie, sortie et codes | Accepté | 2026-10-28 |
| [ADR-0113](ADR-0113-deux-analyses-par-fichier-au-banc.md) | Banc : deux analyses par fichier, un défaut de reproductibilité est un écart | Accepté | 2026-10-28 |
| [ADR-0114](ADR-0114-un-module-par-famille-de-metadonnees.md) | Un module par famille de métadonnées, lecteurs de structure communs | Accepté | 2026-10-28 |
| [ADR-0115](ADR-0115-formats-et-emplacements-lus.md) | Formats couverts et emplacements lus : JPEG, PNG, WebP et HEIC | Accepté | 2026-10-28 |
| [ADR-0116](ADR-0116-xml-par-expat-sans-dtd.md) | XML de XMP lu par expat, DTD refusée ; `defusedxml` écarté | Accepté | 2026-10-28 |
| [ADR-0117](ADR-0117-vocabulaire-des-observations.md) | Vocabulaire des observations de métadonnées | Accepté | 2026-10-28 |
| [ADR-0118](ADR-0118-valeurs-tirees-du-fichier.md) | Valeurs tirées du fichier : types, textes et listes coupés, données binaires | Accepté | 2026-10-28 |
| [ADR-0119](ADR-0119-donnees-identifiantes-des-metadonnees.md) | Données identifiantes des métadonnées : champs marqués par chaque module | Accepté | 2026-10-28 |
| [ADR-0120](ADR-0120-bibliotheques-au-manifeste.md) | Bibliothèques au manifeste, versions lues avant le verrouillage | Accepté | 2026-10-28 |
| [ADR-0121](ADR-0121-cout-de-la-validation.md) | Coût de la validation : références résolues, branche choisie par nature, résultats bornés | Accepté | 2026-10-28 |
| [ADR-0122](ADR-0122-oracle-exiftool.md) | Oracle exiftool : échantillons générés, sortie enregistrée, comparaison dans les deux sens | Accepté | 2026-10-28 |
| [ADR-0123](ADR-0123-decoupage-de-t21.md) | Découpage de T21 : le PDF d'abord, l'audio, la vidéo et la bureautique en compléments | Accepté | 2026-11-12 |
| [ADR-0124](ADR-0124-lecteur-pdf-du-projet.md) | Lecteur PDF écrit par le projet ; `pypdf` reporté à T51 et au-delà | Accepté | 2026-11-12 |
| [ADR-0125](ADR-0125-lecture-stricte-du-pdf.md) | Lecture stricte du PDF : rien n'est reconstruit, tolérances écrites | Accepté | 2026-11-12 |
| [ADR-0126](ADR-0126-pdf-chiffre.md) | PDF chiffré : reconnu et dit au rapport, jamais déchiffré | Accepté | 2026-11-12 |
| [ADR-0127](ADR-0127-metadonnees-pdf-lues.md) | Métadonnées PDF lues : dictionnaire Info du dernier trailer, XMP du catalogue | Accepté | 2026-11-12 |
| [ADR-0128](ADR-0128-observations-du-dictionnaire-info.md) | Observations du dictionnaire Info : noms, dates telles qu'écrites, formes des valeurs | Accepté | 2026-11-12 |
| [ADR-0129](ADR-0129-controle-des-adr-et-du-titre-de-merge.md) | La CI refuse un ADR « Proposé » et vérifie le titre du commit de merge | Accepté | 2026-11-12 |
| [ADR-0130](ADR-0130-complement-audio-et-video-de-t21.md) | Complément audio et vidéo de T21 : les neuf formats en une branche | Accepté | 2026-11-13 |
| [ADR-0131](ADR-0131-un-module-par-famille-de-balises.md) | Un module par famille de balises ; lecteurs de structure écrits par le projet | Accepté | 2026-11-13 |
| [ADR-0132](ADR-0132-emplacements-lus-dans-les-conteneurs-audio-et-video.md) | Emplacements lus dans les conteneurs audio et vidéo | Accepté | 2026-11-13 |
| [ADR-0133](ADR-0133-noms-et-valeurs-des-balises-audio-et-video.md) | Noms et valeurs des balises audio et vidéo | Accepté | 2026-11-13 |
| [ADR-0134](ADR-0134-xmp-des-fichiers-audio-et-video.md) | XMP des fichiers audio et vidéo lu par `xmp` | Accepté | 2026-11-13 |
| [ADR-0135](ADR-0135-oracle-des-balises-par-ffmpeg.md) | Oracle des balises audio et vidéo : échantillons écrits par ffmpeg | Accepté | 2026-11-13 |
| [ADR-0136](ADR-0136-un-module-par-famille-de-proprietes-bureautiques.md) | Un module par famille de propriétés bureautiques : `ooxml` et `odf` | Accepté | 2026-11-13 |
| [ADR-0137](ADR-0137-lecteur-zip-du-projet.md) | Lecteur ZIP écrit par le projet ; `zipfile` écarté | Accepté | 2026-11-13 |
| [ADR-0138](ADR-0138-relations-et-references-non-suivies.md) | Relations et références des documents bureautiques ni lues ni suivies | Accepté | 2026-11-13 |
| [ADR-0139](ADR-0139-parties-lues-dans-docx-et-odt.md) | Parties lues dans un DOCX et dans un ODT | Accepté | 2026-11-13 |
| [ADR-0140](ADR-0140-noms-et-valeurs-des-proprietes-bureautiques.md) | Noms et valeurs des propriétés de DOCX et d'ODT | Accepté | 2026-11-13 |
| [ADR-0141](ADR-0141-oracle-bureautique-par-libreoffice.md) | Oracle des propriétés bureautiques : échantillons écrits par LibreOffice | Accepté | 2026-11-13 |
| [ADR-0142](ADR-0142-constats-d-une-declaration-du-fichier.md) | Constats tirés d'une déclaration du fichier : indices faibles, dirigés par ce que le champ déclare | Accepté | 2026-11-13 |
| [ADR-0143](ADR-0143-valeurs-iptc-de-la-source-numerique.md) | Valeurs IPTC de la source numérique : trois valeurs, une direction chacune, comparaison tolérante | Accepté | 2026-11-13 |
| [ADR-0144](ADR-0144-noms-de-generateurs-dans-les-champs-logiciels.md) | Noms de générateurs : une liste de noms distinctifs, appliquée à chaque champ logiciel | Accepté | 2026-11-13 |
| [ADR-0145](ADR-0145-signatures-de-parametres-de-generation.md) | Signatures de paramètres de génération : celles que montre le code public d'un outil | Accepté | 2026-11-13 |
| [ADR-0146](ADR-0146-versions-des-modules-et-du-catalogue-de-t22.md) | Versions des modules et du catalogue de T22 ; forme des règles | Accepté | 2026-11-13 |
| [ADR-0147](ADR-0147-comparaison-de-deux-observations.md) | Comparaison de deux observations : test du catalogue, format 2 | Accepté | 2026-11-13 |
| [ADR-0148](ADR-0148-lecture-des-dates.md) | Lecture des dates : quatre écritures, intervalles d'instants, ordre certain | Accepté | 2026-11-13 |
| [ADR-0149](ADR-0149-constat-d-une-incoherence.md) | Constat d'une incohérence interne : information neutre | Accepté | 2026-11-13 |
| [ADR-0150](ADR-0150-incoherences-retenues.md) | Incohérences retenues : dates, appareil et générateur, dimensions d'un générateur | Accepté | 2026-11-13 |
| [ADR-0151](ADR-0151-absence-de-metadonnees.md) | Absence de métadonnées : une règle par module, information neutre | Accepté | 2026-11-13 |
| [ADR-0152](ADR-0152-versions-de-t23.md) | Versions de T23 : catalogue 0.3.0 au format 2, modules inchangés | Accepté | 2026-11-13 |
| [ADR-0153](ADR-0153-indices-de-transfert-retenus.md) | Indices de transfert retenus : signatures, captures d'écran, dimensions, tables de libjpeg | Accepté | 2026-11-14 |
| [ADR-0154](ADR-0154-module-image.md) | Module `image` et forme des règles de transfert | Accepté | 2026-11-14 |
| [ADR-0155](ADR-0155-nature-d-un-indice-de-transfert.md) | Nature d'un indice de transfert : indice faible vers la transformation | Accepté | 2026-11-14 |
| [ADR-0156](ADR-0156-recommandation-d-obtenir-l-original.md) | Recommandation d'obtenir l'original : une phrase du résumé | Accepté | 2026-11-14 |
| [ADR-0157](ADR-0157-versions-de-t24.md) | Versions de T24 : catalogue 0.4.0, module `image` 0.1.0, quatre modules à une nouvelle version | Accepté | 2026-11-14 |
| [ADR-0158](ADR-0158-forme-du-controle-avant-publication.md) | Contrôle avant publication : rubrique du rapport dérivée des catégories identifiantes | Accepté | 2026-11-14 |
| [ADR-0159](ADR-0159-lieux-nommes-et-textes-libres.md) | Lieux nommés et textes libres : deux catégories identifiantes, masquées par défaut | Accepté | 2026-11-14 |
| [ADR-0160](ADR-0160-champs-lieux-et-textes-libres.md) | Champs marqués « lieu » et « texte libre », par module | Accepté | 2026-11-14 |
| [ADR-0161](ADR-0161-valeur-fbmd.md) | Valeur FBMD de SpecialInstructions : numéro de série | Accepté | 2026-11-14 |
| [ADR-0162](ADR-0162-liste-de-garde-non-ajoutee.md) | Liste de garde par nom d'observation dans P1 : non ajoutée | Accepté | 2026-11-14 |
| [ADR-0163](ADR-0163-versions-de-t25.md) | Versions de T25 : schéma 0.4.0, douze modules à une nouvelle version, catalogue inchangé | Accepté | 2026-11-14 |
| [ADR-0164](ADR-0164-bibliotheque-c2pa.md) | Bibliothèque C2PA : c2pa-python 0.39.0 dans le processus de travail, sans réseau | Accepté | 2026-11-14 |
| [ADR-0165](ADR-0165-liste-de-confiance-livree.md) | Liste de confiance livrée : C2PA Trust List et C2PA TSA Trust List | Accepté | 2026-11-14 |
| [ADR-0166](ADR-0166-requetes-en-ligne-hors-de-t30.md) | Requêtes en ligne d'ADR-0033 : hors de T30, dans un complément | Accepté | 2026-11-14 |
| [ADR-0167](ADR-0167-manifeste-invalide.md) | Manifeste invalide par un écart d'empreinte : indice faible vers la transformation | Accepté | 2026-11-14 |
| [ADR-0168](ADR-0168-capture-declaree-signataire-reconnu.md) | Capture déclarée sous un signataire reconnu : preuve, direction authenticité | Accepté | 2026-11-14 |
| [ADR-0169](ADR-0169-etats-et-observations-c2pa.md) | États de la vérification et vocabulaire des observations du module c2pa | Accepté | 2026-11-14 |
| [ADR-0170](ADR-0170-regles-du-module-c2pa.md) | Règles du module c2pa : une phrase d'état par manifeste, preuve ou indice pour une source déclarée | Accepté | 2026-11-14 |
| [ADR-0171](ADR-0171-liste-de-confiance-au-rapport.md) | Liste de confiance : chargement par P1, configuration de P2, rubrique Versions, liste fournie | Accepté | 2026-11-14 |
| [ADR-0172](ADR-0172-versions-de-t30.md) | Versions de T30 : schéma 0.5.0, catalogue 0.5.0, module c2pa 0.1.0 | Accepté | 2026-11-14 |
| [ADR-0173](ADR-0173-adresse-d-un-manifeste-distant.md) | Adresse d'un manifeste C2PA distant dans le XMP : masquée comme un numéro de série | Accepté | 2026-11-14 |
| [ADR-0174](ADR-0174-inventaire-et-lecteur-dwtdct.md) | Inventaire des filigranes ; lecteur dwtDct dans une tâche à part (T32) | Accepté | 2026-11-14 |
| [ADR-0175](ADR-0175-marquages-au-catalogue.md) | Marquages au catalogue : fichier `marquages.toml`, format 3 | Accepté | 2026-11-14 |
| [ADR-0176](ADR-0176-marquages-de-provenance.md) | Marquages recherchés : les marquages de provenance, pas les signatures de générateurs | Accepté | 2026-11-14 |
| [ADR-0177](ADR-0177-marquages-non-recherches-au-rapport.md) | Marquages connus non recherchés : au rapport, avec leur raison | Accepté | 2026-11-14 |
| [ADR-0178](ADR-0178-couverture-des-marquages.md) | Couverture des marquages : marquages qui pourraient se trouver dans le fichier, calculée par P1 | Accepté | 2026-11-14 |
| [ADR-0179](ADR-0179-versions-de-t31.md) | Versions de T31 : schéma 0.6.0, catalogue 0.6.0 au format 3, modules inchangés | Accepté | 2026-11-14 |
| [ADR-0180](ADR-0180-tables-connues-de-t40.md) | Tables connues de T40 : mozjpeg, ffmpeg, libjpeg à deux qualités ; Photoshop et appareils dans un complément | Accepté | 2026-11-14 |
| [ADR-0181](ADR-0181-empreinte-des-tables.md) | Empreinte des tables de quantification : point d'extension du catalogue | Accepté | 2026-11-14 |
| [ADR-0182](ADR-0182-regles-des-tables-connues.md) | Règles des tables connues : sur le modèle de R-IMAGE-004 | Accepté | 2026-11-14 |
| [ADR-0183](ADR-0183-observations-des-tables-connues.md) | Observations des tables connues : une paire par famille, premier encodeur reconnu | Accepté | 2026-11-14 |
| [ADR-0184](ADR-0184-versions-de-t40.md) | Versions de T40 : module `image` 0.2.0, catalogue 0.7.0, R-IMAGE-004 en version 2 | Accepté | 2026-11-14 |
| [ADR-0185](ADR-0185-lecture-des-coefficients-dct.md) | Lecture des coefficients DCT : décodage entropique écrit par le projet, numpy pour le calcul | Accepté | 2026-11-15 |
| [ADR-0186](ADR-0186-methode-de-detection.md) | Méthode de détection : premier pas de quantification estimé par calibrage | Accepté | 2026-11-15 |
| [ADR-0187](ADR-0187-jpeg-lus.md) | JPEG lus : séquentiels et progressifs, codage de Huffman, huit bits | Accepté | 2026-11-15 |
| [ADR-0188](ADR-0188-constat-de-double-compression.md) | Constat de double compression : indice faible vers la transformation | Accepté | 2026-11-15 |
| [ADR-0189](ADR-0189-calcul-en-entiers-et-region.md) | Estimation : calcul en entiers, région du haut de l'image, paramètres et forme de la règle | Accepté | 2026-11-15 |
| [ADR-0190](ADR-0190-module-et-versions-de-t41.md) | Module `doublejpeg`, un fil pour OpenBLAS, contrôle avant publication, versions de T41 | Accepté | 2026-11-15 |
| [ADR-0191](ADR-0191-constats-des-tables-relevees.md) | Constats des tables relevées : Photoshop vers la transformation, appareil vers l'authenticité | Accepté | 2026-11-15 |
| [ADR-0192](ADR-0192-metadonnees-non-exigees.md) | Tables relevées : l'absence de métadonnées n'est pas exigée | Accepté | 2026-11-15 |
| [ADR-0193](ADR-0193-releve-des-tables.md) | Relevé des tables : originaux de Wikimedia Commons, au moins 3 fichiers de 2 comptes, données au dépôt | Accepté | 2026-11-16 |
| [ADR-0194](ADR-0194-tables-d-appareils.md) | Tables d'appareils : une seule marque, jamais sur Photoshop, appareils adaptatifs exclus, une règle par marque | Accepté | 2026-11-16 |
| [ADR-0195](ADR-0195-tables-de-photoshop.md) | Tables de Photoshop : tous les jeux d'un niveau, une règle par niveau | Accepté | 2026-11-16 |
| [ADR-0196](ADR-0196-versions-du-complement-de-t40.md) | Versions du complément de T40 : module `image` 0.3.0, catalogue 0.9.0, règles R-IMAGE-008 à R-IMAGE-022 | Accepté | 2026-11-16 |
| [ADR-0197](ADR-0197-t42-en-v1.md) | T42 (ELA) avancée en V1, après le complément de T40 | Accepté | 2026-11-15 |
| [ADR-0198](ADR-0198-carte-sans-constat.md) | ELA : une carte et son avertissement, sans règle ni constat | Accepté | 2026-11-15 |
| [ADR-0199](ADR-0199-methode-et-etendue-de-l-ela.md) | ELA : une valeur par bloc, qualité 95 en entiers, gain fixe, 65 536 blocs puis le haut de l'image | Accepté | 2026-11-15 |
| [ADR-0200](ADR-0200-visualisations-au-rapport.md) | Visualisations au rapport : rubrique, image `data:`, avertissement au-dessus, catégorie identifiante « contenu » | Accepté | 2026-11-15 |
| [ADR-0201](ADR-0201-module-et-versions-de-t42.md) | Module `ela`, DCT commune avec T41, contrôle avant publication, versions de T42 | Accepté | 2026-11-15 |
| [ADR-0202](ADR-0202-decodage-des-pixels.md) | Décodage des pixels : JPEG et PNG par le projet, chrominance répétée, WebP et HEIC non menés | Accepté | 2026-11-16 |
| [ADR-0203](ADR-0203-methode-de-lecture.md) | Lecture du dwtDct : chaque message dans son domaine, bits décidés par rang, SDXL dans les deux ordres des couleurs | Accepté | 2026-11-16 |
| [ADR-0204](ADR-0204-seuils-et-releve.md) | Seuils du dwtDct : loi hypergéométrique à 10^-6, vérifiés sur un relevé de Wikimedia Commons | Accepté | 2026-11-16 |
| [ADR-0205](ADR-0205-etendue-de-la-lecture.md) | Étendue de la lecture du dwtDct : 4 Mpx, puis le haut de l'image ; 65 536 pixels au moins | Accepté | 2026-11-16 |
| [ADR-0206](ADR-0206-constat-et-versions-de-t32.md) | Constat du dwtDct : trois règles du catalogue, indice faible vers l'origine IA ; module `dwtdct` et versions de T32 | Accepté | 2026-11-16 |
| [ADR-0207](ADR-0207-versions-d-un-pdf.md) | Versions d'un PDF : sections de la chaîne regroupées, fin par la marque `%%EOF`, reconstitution par la plage | Accepté | 2026-11-16 |
| [ADR-0208](ADR-0208-nature-d-une-version.md) | Nature d'une version : objets changés comparés entrée par entrée, rangés par leur type et ce qui les désigne | Accepté | 2026-11-16 |
| [ADR-0209](ADR-0209-signatures-pdf-par-leur-structure.md) | Signatures d'un PDF : lues par leur structure, sans vérification cryptographique | Accepté | 2026-11-16 |
| [ADR-0210](ADR-0210-versions-d-un-pdf-chiffre.md) | Versions d'un PDF chiffré : rien n'est déchiffré | Accepté | 2026-11-16 |
| [ADR-0211](ADR-0211-constats-et-versions-de-t50.md) | Constats des versions d'un PDF : une information neutre et deux indices faibles vers la retouche ; module `revisionspdf` et versions de T50 | Accepté | 2026-11-16 |
| [ADR-0212](ADR-0212-chronologie-en-tableau.md) | Chronologie des versions d'un PDF : visualisation en tableau, non masquée ; schéma 0.8.0 | Accepté | 2026-11-16 |
| [ADR-0213](ADR-0213-contenus-de-pages-par-le-lecteur-du-projet.md) | Contenus de pages et polices d'un PDF : lus par le lecteur du projet ; arrêt avant le budget | Accepté | 2026-11-17 |
| [ADR-0214](ADR-0214-textes-superposes-et-caches.md) | Textes superposés et caches : texte sur un texte différent, rectangle opaque sur un texte, apparences des annotations comprises | Accepté | 2026-11-17 |
| [ADR-0215](ADR-0215-mesure-des-textes.md) | Mesure des textes d'une page : largeurs déclarées, montée et descente de la police ; 14 polices standard par les fichiers AFM d'Adobe | Accepté | 2026-11-17 |
| [ADR-0216](ADR-0216-polices-incoherentes.md) | Polices incohérentes : même police en plusieurs incorporations sur une page, codes hors de la plage déclarée | Accepté | 2026-11-17 |
| [ADR-0217](ADR-0217-objets-changes-un-par-un.md) | Objets changés par les versions d'un PDF : un par un, en tableau ; `revisionspdf` 0.2.0, schéma 0.9.0 | Accepté | 2026-11-17 |
| [ADR-0218](ADR-0218-constats-et-versions-de-t51.md) | Constats des pages d'un PDF : quatre indices faibles vers la retouche ; module `pagespdf` et versions de T51 | Accepté | 2026-11-17 |
| [ADR-0219](ADR-0219-perimetre-de-t52.md) | Périmètre de T52 : éléments actifs du PDF ; bureautique renvoyée à un complément | Accepté | 2026-11-17 |
| [ADR-0220](ADR-0220-nature-et-declencheur.md) | Éléments actifs d'un PDF décrits par leur nature et leur déclencheur, sans adresse, nom ni code | Accepté | 2026-11-17 |
| [ADR-0221](ADR-0221-elements-actifs-depuis-le-catalogue.md) | Éléments actifs d'un PDF cherchés depuis le catalogue de la dernière version ; document chiffré lu par sa structure | Accepté | 2026-11-17 |
| [ADR-0222](ADR-0222-constats-et-versions-de-t52.md) | Constats des éléments actifs d'un PDF : cinq informations neutres par famille ; module `actifspdf` et versions de T52 | Accepté | 2026-11-17 |
| [ADR-0223](ADR-0223-perimetre-de-t53.md) | Périmètre de T53 : images d'un PDF et leur acheminement ; couche texte renvoyée à un complément après T80 | Accepté | 2026-11-17 |
| [ADR-0224](ADR-0224-parties-extraites.md) | Contenu extrait d'un fichier : une partie extraite, analysée comme une partie, numérotée à la suite | Accepté | 2026-11-17 |
| [ADR-0225](ADR-0225-images-jpeg-intactes.md) | Images d'un PDF acheminées : les JPEG écrits tels quels ; les autres comptées par filtre | Accepté | 2026-11-17 |
| [ADR-0226](ADR-0226-borne-des-images-extraites.md) | Borne des images extraites d'un fichier : seize au plus, dans l'ordre des pages, jusqu'à 2 Mio | Accepté | 2026-11-17 |
| [ADR-0227](ADR-0227-constats-et-versions-de-t53.md) | Constats des images d'un PDF : quatre informations neutres ; module `imagespdf` et versions de T53 | Accepté | 2026-11-17 |
| [ADR-0228](ADR-0228-module-actifsbureau.md) | Éléments actifs des documents bureautiques : un module `actifsbureau` pour DOCX et ODT | Accepté | 2026-11-17 |
| [ADR-0229](ADR-0229-elements-actifs-cherches-dans-un-docx-et-un-odt.md) | Éléments actifs cherchés dans un DOCX et un ODT : macros, événements, objets, références hors de l'archive | Accepté | 2026-11-17 |
| [ADR-0230](ADR-0230-nature-et-declencheur-des-elements-bureautiques.md) | Éléments actifs d'un DOCX ou d'un ODT décrits par leur nature et leur déclencheur, sans adresse, nom ni code | Accepté | 2026-11-17 |
| [ADR-0231](ADR-0231-constats-et-versions-du-complement-bureautique-de-t52.md) | Constats des éléments actifs bureautiques : quatre informations neutres par famille ; module `actifsbureau` et versions du complément | Accepté | 2026-11-17 |
| [ADR-0232](ADR-0232-perimetre-de-t80.md) | Périmètre de T80 : texte brut et texte collé, module `caracteres` ; corps des DOCX et ODT renvoyé à un complément | Accepté | 2026-11-17 |
| [ADR-0233](ADR-0233-saisie-du-texte-colle.md) | Saisie du texte collé : entrée standard, transmis au processus de travail après la configuration ; ni nom ni extension, empreinte des octets | Accepté | 2026-11-17 |
| [ADR-0234](ADR-0234-caracteres-invisibles.md) | Caractères invisibles : table Unicode 18.0 du projet, sept familles, emplois ordinaires reconnus à leurs voisins ; texte des étiquettes masqué par défaut | Accepté | 2026-11-17 |
| [ADR-0235](ADR-0235-homoglyphes.md) | Homoglyphes : mots mêlés d'écritures confusables, d'après UTS #39 ; lettres de compatibilité à part ; information neutre | Accepté | 2026-11-17 |
| [ADR-0236](ADR-0236-manifeste-c2pa-dans-un-texte.md) | Manifeste C2PA écrit dans un texte : enveloppe trouvée et décrite, jamais vérifiée ; `M-C2PA-TEXTE` recherché par `caracteres` | Accepté | 2026-11-17 |
| [ADR-0237](ADR-0237-constats-et-versions-de-t80.md) | Constats des caractères invisibles ou substitués : douze informations neutres ; module `caracteres` et versions de T80 | Accepté | 2026-11-17 |
| [ADR-0238](ADR-0238-sortie-redirigee-en-utf8.md) | Sortie de `vk` redirigée vers un fichier ou un tube : écrite en UTF-8, quel que soit l'encodage local | Accepté | 2026-11-18 |
| [ADR-0239](ADR-0239-parties-lues-d-un-docx-et-d-un-odt.md) | Texte d'un DOCX ou d'un ODT : corps, notes, en-têtes et pieds de page, commentaires | Accepté | 2026-11-18 |
| [ADR-0240](ADR-0240-texte-supprime-d-une-modification-suivie.md) | Texte supprimé d'une modification suivie : analysé, ses positions le disent | Accepté | 2026-11-18 |
| [ADR-0241](ADR-0241-texte-bureautique-dans-le-module-caracteres.md) | Texte d'un DOCX ou d'un ODT analysé par le module `caracteres` ; positions par partie, paragraphe et caractère | Accepté | 2026-11-18 |
| [ADR-0242](ADR-0242-texte-masque-et-versions-du-complement-de-t80.md) | Texte masqué par la mise en forme : analysé, compté, une information neutre ; versions du complément de T80 | Accepté | 2026-11-18 |
| [ADR-0243](ADR-0243-couche-texte-d-un-pdf-dans-le-module-caracteres.md) | Couche texte native d'un PDF analysée par le module `caracteres` ; positions par page, ligne et caractère | Accepté | 2026-11-19 |
| [ADR-0244](ADR-0244-texte-lu-d-un-pdf.md) | Texte lu d'un PDF : ce qu'un lecteur affiche, et le commentaire des annotations | Accepté | 2026-11-19 |
| [ADR-0245](ADR-0245-texte-invisible-d-un-pdf.md) | Texte invisible d'un PDF (modes de rendu 3 et 7) : analysé, compté, une information neutre | Accepté | 2026-11-19 |
| [ADR-0246](ADR-0246-decodage-du-texte-d-un-pdf.md) | Texte des codes d'un PDF : `/ToUnicode`, puis Adobe Glyph List ; lignes dans l'ordre du flux | Accepté | 2026-11-19 |
| [ADR-0247](ADR-0247-page-sans-couche-texte-et-versions-du-complement-de-t53.md) | Page sans couche texte native : raison `document_numerise` ; versions du complément de T53 | Accepté | 2026-11-19 |
| [ADR-0248](ADR-0248-module-historique-et-perimetre-de-t81.md) | Module `historique` pour T81 ; images d'un DOCX ou d'un ODT renvoyées à un complément | Accepté | 2026-11-23 |
| [ADR-0249](ADR-0249-historique-lu-dans-un-docx-et-un-odt.md) | Historique lu dans un DOCX et dans un ODT : temps, enregistrements, sessions, modifications, commentaires | Accepté | 2026-11-23 |
| [ADR-0250](ADR-0250-auteurs-comptes-et-dates-sans-fuseau.md) | Auteurs des modifications et des commentaires comptés, non lus ; leurs dates lues sans fuseau | Accepté | 2026-11-23 |
| [ADR-0251](ADR-0251-constats-et-versions-de-t81.md) | Constats de T81 : huit informations neutres, dont deux incohérences de dates ; versions | Accepté | 2026-11-23 |
| [ADR-0252](ADR-0252-module-imagesbureau.md) | Module `imagesbureau` pour les images d'un DOCX ou d'un ODT ; F-63 étendue par A-24 | Accepté | 2026-11-23 |
| [ADR-0253](ADR-0253-images-cherchees-dans-un-docx-et-un-odt.md) | Images cherchées dans un DOCX ou un ODT : toutes les entrées déclarées, vignette à part ; format déclaré, vérifié par l'identification | Accepté | 2026-11-23 |
| [ADR-0254](ADR-0254-parties-extraites-decompressees.md) | Partie extraite décompressée : une image compressée dans l'archive, analysée en mémoire | Accepté | 2026-11-23 |
| [ADR-0255](ADR-0255-constats-et-versions-du-complement-de-t81.md) | Constats des images d'un DOCX ou d'un ODT : cinq informations neutres ; versions du complément de T81 | Accepté | 2026-11-23 |
| [ADR-0256](ADR-0256-verification-de-wcag-2-2-aa.md) | Vérification de WCAG 2.2 AA : grille des critères et passage d'axe-core, hors de la CI | Accepté | 2026-11-25 |
| [ADR-0257](ADR-0257-nom-des-techniques.md) | Nom de chaque technique en langage courant, dans les textes du rapport | Accepté | 2026-11-25 |
| [ADR-0258](ADR-0258-resume-du-terminal-et-accords.md) | Résumé du terminal : techniques par partie et par état ; textes accordés au nombre | Accepté | 2026-11-25 |
| [ADR-0259](ADR-0259-sommaire-et-ecrans-etroits.md) | Sommaire du rapport HTML et lecture sur un écran étroit | Accepté | 2026-11-25 |
| [ADR-0260](ADR-0260-activation-du-journal-de-conservation.md) | Journal de conservation : activé à chaque commande par `--journal FICHIER`, annoncé à chaque emploi | Accepté | 2026-11-25 |
| [ADR-0261](ADR-0261-contenu-et-chaine-du-journal.md) | Contenu du journal : soumissions, refus, exports et rapports lus ; une ligne JSON chaînée par SHA-256 | Accepté | 2026-11-25 |
| [ADR-0262](ADR-0262-horodatage-de-chaque-fichier-de-rapport.md) | Horodatage RFC 3161 : `--horodater URL`, un jeton par fichier de rapport écrit | Accepté | 2026-11-25 |
| [ADR-0263](ADR-0263-reponse-de-l-autorite-et-date-non-certifiee.md) | Réponse de l'autorité vérifiée sur son contenu, non sur sa signature ; date de l'analyse marquée non certifiée | Accepté | 2026-11-25 |
| [ADR-0264](ADR-0264-affichage-de-la-conservation-au-terminal.md) | Conservation des données au terminal : un bloc à la fin de chaque analyse ou comparaison, et `vk --conservation` | Accepté | 2026-11-25 |
| [ADR-0265](ADR-0265-rubrique-conservation-du-rapport.md) | Rubrique « Conservation des données » au rapport HTML, sans chemin ; rapport JSON et schéma inchangés | Accepté | 2026-11-25 |
| [ADR-0266](ADR-0266-ce-qui-echappe-a-l-outil.md) | L'énoncé de la conservation nomme ce qui échappe à l'outil, sans rien promettre | Accepté | 2026-11-25 |
| [ADR-0267](ADR-0267-analyse-des-traitements-rgpd.md) | NF-13 : analyse des traitements au regard du RGPD dans `docs/verification/`, exigence partielle jusqu'à T103 | Accepté | 2026-11-25 |
| [ADR-0268](ADR-0268-fiches-livrees-dans-le-paquet.md) | Fiches techniques livrées dans le paquet, lisibles par `vk --fiche MODULE` | Accepté | 2026-11-25 |
| [ADR-0269](ADR-0269-detail-d-une-regle-par-vk-regle.md) | Détail d'une règle par `vk --regle IDENTIFIANT`, dans la forme des fichiers du catalogue | Accepté | 2026-11-25 |
| [ADR-0270](ADR-0270-fiche-citee-par-la-couverture.md) | La couverture du rapport HTML cite la commande de la fiche de chaque technique livrée | Accepté | 2026-11-25 |
| [ADR-0271](ADR-0271-publication-par-le-paquet-et-versions-de-t95.md) | Publication par le paquet, sans changement de la release ; versions de T95 | Accepté | 2026-11-25 |
| [ADR-0272](ADR-0272-corpus-reel-de-sources-libres.md) | Corpus de référence réel, tiré de sources libres (Commons, data.gouv.fr, Wikipédia), fichiers hors du dépôt | Accepté | 2026-11-25 |
| [ADR-0273](ADR-0273-verite-des-originaux.md) | Vérité des originaux : authentiques datés d'avant le 2022-08-22, générés déclarés et textes de l'assistant | Accepté | 2026-11-25 |
| [ADR-0274](ADR-0274-effectifs-et-parties.md) | Effectifs : 400 authentiques en évaluation par famille, un original sur trois en calibrage | Accepté | 2026-11-25 |
| [ADR-0275](ADR-0275-derives-fabriques-par-scripts.md) | Transformés, retouchés et malformés fabriqués sur le poste par des scripts versionnés | Accepté | 2026-11-25 |
| [ADR-0276](ADR-0276-manifeste-et-description-du-corpus.md) | Manifeste au dépôt, version 1.0.0, description publiée ; pas de sous-catégorie « références » | Accepté | 2026-11-25 |
| [ADR-0277](ADR-0277-banc-en-parallele-avec-reprise.md) | Banc : plusieurs fichiers analysés à la fois, journal de reprise | Accepté | 2026-11-26 |
| [ADR-0278](ADR-0278-evaluation-et-niveau-des-indices-au-catalogue.md) | Évaluation et niveau permis inscrits au catalogue, puis seconde passe | Accepté | 2026-11-26 |
| [ADR-0279](ADR-0279-taux-ecrits-dans-les-fiches.md) | Taux de chaque fiche écrits par le banc, entre deux marqueurs | Accepté | 2026-11-26 |
| [ADR-0280](ADR-0280-publication-des-rapports-et-ecarts.md) | Rapports publiés tels que mesurés, écarts corrigés ensuite | Accepté | 2026-11-26 |
| [ADR-0281](ADR-0281-visualisations-bornees-a-la-reception.md) | Visualisations bornées à la réception : 16 pour le fichier, module partiel au-delà | Accepté | 2026-11-29 |
| [ADR-0282](ADR-0282-portee-de-l-equipe-rouge.md) | Équipe rouge dans les deux sens, chaque règle orientée visée | Accepté | 2026-11-30 |
| [ADR-0283](ADR-0283-fichiers-de-l-equipe-rouge-au-depot.md) | Fichiers de l'équipe rouge petits, au dépôt, vérifiés par un test | Accepté | 2026-11-30 |
| [ADR-0284](ADR-0284-contournements-publies-corriges-a-part.md) | Contournements publiés tels quels, corrigés à part | Accepté | 2026-11-30 |
| [ADR-0285](ADR-0285-retouches-soignees-par-scripts-informes.md) | Retouches soignées faites par des scripts qui connaissent les règles | Accepté | 2026-11-30 |
| [ADR-0286](ADR-0286-guide-de-l-utilisateur-dans-docs.md) | Guide de l'utilisateur en pages Markdown dans `docs/utilisateur/`, tenu d'accord avec l'outil par un test | Accepté | 2026-11-30 |
| [ADR-0287](ADR-0287-mentions-au-rapport-et-par-vk-mentions.md) | Mentions d'avertissement résumées au rapport, entières par `vk --mentions` | Accepté | 2026-11-30 |
| [ADR-0288](ADR-0288-responsabilite-par-la-licence.md) | Responsabilité en cas de faux positif : un constat factuel tiré de la licence, aucune clause propre au projet | Accepté | 2026-11-30 |
| [ADR-0289](ADR-0289-aide-de-la-ligne-de-commande-en-francais.md) | Aide de la ligne de commande en français, codes de sortie compris ; erreurs de syntaxe d'argparse en anglais | Accepté | 2026-11-30 |
| [ADR-0290](ADR-0290-recueil-d-avis-en-deux-temps.md) | Recueil d'avis en deux temps : protocole et trousse d'abord, avis ensuite | Accepté | 2026-11-30 |
| [ADR-0291](ADR-0291-seance-guidee.md) | Séance guidée sur des fichiers fournis, puis questionnaire écrit | Accepté | 2026-11-30 |
| [ADR-0292](ADR-0292-donnees-des-participants.md) | Données des participants : comptes rendus anonymisés au dépôt, consentement gardé hors du dépôt | Accepté | 2026-11-30 |
| [ADR-0293](ADR-0293-prototype-en-roue-et-trousse-de-seance.md) | Prototype remis en roue construite localement, avec une trousse de fichiers vérifiée | Accepté | 2026-11-30 |

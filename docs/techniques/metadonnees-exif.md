# Fiche technique — Métadonnées EXIF

- **Module** : `exif` (version 0.4.0)
- **Tâche** : T20, T22, T23, T24, T25
- **Exigences** : F-10, F-12, F-90, ES-13
- **Formats** : `jpeg`, `png`, `webp`, `heic`
- **Directions permises** : `origine_ia`, `transformation`, `rien_de_particulier`
- **Règles** : aucune
- **Bibliothèques** : aucune

## Question

Quelles métadonnées EXIF le fichier déclare-t-il : appareil, logiciel, dates, réglages de prise de vue, position ?

## Principe

Le module trouve chaque bloc EXIF du conteneur, puis lit sa structure TIFF (TIFF 6.0 ; EXIF 3.0, CIPA DC-008-2023) : en-tête, IFD0, répertoires chaînés (IFD1 pour la vignette, puis IFD2…), sous-répertoires EXIF, GPS et interopérabilité désignés par leur étiquette. Chaque entrée devient une observation. Rien n'est interprété : une date reste le texte écrit dans le fichier, une fraction devient le nombre qu'elle vaut.

Le lecteur est écrit par le projet, en Python pur, sans bibliothèque tierce ([ADR-0043](../decisions/ADR-0043-politique-des-bibliotheques.md), [ADR-0114](../decisions/ADR-0114-un-module-par-famille-de-metadonnees.md)).

## Entrées

| Format | Emplacement lu ([ADR-0115](../decisions/ADR-0115-formats-et-emplacements-lus.md)) |
| --- | --- |
| JPEG | Segments APP1 commençant par `Exif` et deux octets, avant le premier SOS |
| PNG | Blocs `eXIf` |
| WebP | Blocs `EXIF`, avec ou sans le préfixe `Exif\0\0` recopié du JPEG |
| HEIC | Éléments de type `Exif` (boîtes `iinf` et `iloc` de `meta`), données dans le fichier ou dans `idat` ; les quatre premiers octets donnent la position de l'en-tête TIFF |

Aucune donnée de référence.

## Sorties

Noms d'observation ([ADR-0117](../decisions/ADR-0117-vocabulaire-des-observations.md)) :

| Nom | Valeur |
| --- | --- |
| `exif.present` | Vrai si au moins un bloc EXIF a été trouvé ; toujours observé (F-14) |
| `exif.blocs` | Nombre de blocs EXIF, s'il y en a |
| `exif.ordre` | `II` (Intel) ou `MM` (Motorola), ordre des octets de chaque bloc |
| `exif.<répertoire>.<étiquette>` | Valeur de l'étiquette ; répertoire `ifd0`, `ifd1`…, `exif`, `gps`, `interop` |
| `exif.<répertoire>.<étiquette>.taille` | Taille en octets d'une donnée binaire non décodée (`MakerNote`, profil ICC, paquet XMP ou IPTC logé dans TIFF, motif CFA…) |
| `<nom>.longueur` | Longueur entière d'une valeur coupée ([ADR-0118](../decisions/ADR-0118-valeurs-tirees-du-fichier.md)) |

Une étiquette porte le nom de la norme EXIF 3.0 ou de TIFF 6.0 (`Make`, `DateTimeOriginal`, `PhotographicSensitivity`, `PixelXDimension`…) ; quelques étiquettes courantes hors norme portent celui de leur auteur (`XPAuthor`, `Rating`, `PrintImageMatching`) ; une étiquette inconnue, son numéro (`exif.ifd0.0x1234`). Les noms diffèrent parfois de ceux d'exiftool (`ISO` chez exiftool, `PhotographicSensitivity` ici) ; la table est dans `modules/exif/etiquettes.py`.

Valeurs, par type TIFF : texte ASCII jusqu'au premier octet nul, en UTF-8 s'il est valide, en Latin-1 sinon ; texte UTF-8 (type 129 d'EXIF 3.0) ; entier, ou liste d'entiers s'il y en a plusieurs ; fraction rendue en nombre réel, ou en texte `n/0` si son dénominateur est nul ; réel non fini en texte (`nan`). Les versions (`ExifVersion`, `FlashpixVersion`, `InteroperabilityVersion`) sont rendues en texte, `UserComment`, `GPSProcessingMethod` et `GPSAreaInformation` décodés selon leur code de huit octets (ASCII, UNICODE dans l'ordre du bloc, JIS), les étiquettes `XP…` en UTF-16. Les autres octets indéfinis sont observés par leur taille.

Le module n'émet aucun constat ; les règles du catalogue qui lisent ses observations sont à la rubrique « Ce qui déclenche un constat ».

## Données identifiantes

Marquées par le module ([ADR-0119](../decisions/ADR-0119-donnees-identifiantes-des-metadonnees.md)) :

| Catégorie | Étiquettes |
| --- | --- |
| `metadonnee_nominative` | `Artist`, `HostComputer`, `Copyright`, `XPAuthor` ; `CameraOwnerName`, `Photographer`, `ImageEditor` |
| `numero_de_serie` | `BodySerialNumber`, `LensSerialNumber`, `ImageUniqueID` |
| `gps` | Toutes les étiquettes du répertoire GPS |
| `nom_de_fichier` | `DocumentName`, `RelatedSoundFile` |
| `texte_libre` | `ImageDescription`, `PageName`, `XPTitle`, `XPComment`, `XPKeywords`, `XPSubject` ; `UserComment`, `ImageTitle` |

Aucune étiquette n'est marquée `lieu` : la zone nommée du répertoire GPS (`GPSAreaInformation`) reste `gps`, comme tout le répertoire ([ADR-0159](../decisions/ADR-0159-lieux-nommes-et-textes-libres.md), [ADR-0160](../decisions/ADR-0160-champs-lieux-et-textes-libres.md)). Ces données sont comptées et nommées, sans leur valeur, par la rubrique « Contrôle avant publication » du rapport et par le résumé ([ADR-0158](../decisions/ADR-0158-forme-du-controle-avant-publication.md)).

## Hypothèses distinguées

| Hypothèse | Ce que la technique en dit |
| --- | --- |
| Capture brute | Rien : le module rapporte ce que le fichier déclare, sans le juger |
| Transformation banale | Ce que le fichier en déclare : `UserComment` à `Screenshot`, valeur des captures d'écran de macOS et d'iOS (T24) |
| Retouche | Rien |
| Génération | Ce que le fichier en déclare, sans vérification : nom d'un générateur dans `Software`, paramètres d'AUTOMATIC1111 dans `UserComment` |

Le module n'émet aucun constat : il extrait. Les règles du catalogue qui lisent ses observations ne distinguent pas la génération d'une transformation banale par une mesure ([ADR-0022](../decisions/ADR-0022-hypotheses-distinguees.md)) : elles rapportent ce que le fichier déclare, en indice ([ADR-0142](../decisions/ADR-0142-constats-d-une-declaration-du-fichier.md)). Une transformation banale n'écrit pas ces champs, mais peut les conserver ou les effacer ; la mesure sur le corpus (T100) dira ce que valent ces déclarations.

## Ce qui déclenche un constat

Le module n'émet aucun constat. Les règles « moteur » du catalogue qui lisent ses observations ([guide du catalogue](../catalogue/README.md)), toutes des indices fondés sur une déclaration du fichier, chacun au niveau que permet sa mesure (« Taux d'erreur ») :

| Règle | Observation | Test | Direction |
| --- | --- | --- | --- |
| `R-EXIF-001` Générateur nommé par l'étiquette Software ([ADR-0144](../decisions/ADR-0144-noms-de-generateurs-dans-les-champs-logiciels.md)) | `exif.ifd0.Software` | liste des générateurs (ADR-0144) | origine IA |
| `R-EXIF-002` Paramètres de génération au format d'AUTOMATIC1111 dans le commentaire EXIF ([ADR-0145](../decisions/ADR-0145-signatures-de-parametres-de-generation.md)) | `exif.exif.UserComment` | motif `Steps: [0-9]+, Sampler:` | origine IA |

Règles de T23, des informations neutres fondées sur une déclaration du fichier, ou pour l'absence sur la lecture de sa structure ([ADR-0149](../decisions/ADR-0149-constat-d-une-incoherence.md), [ADR-0151](../decisions/ADR-0151-absence-de-metadonnees.md)) :

| Règle | Observations | Test |
| --- | --- | --- |
| `R-EXIF-003` Date de modification impossible (DateTime) | `exif.ifd0.DateTime` | date impossible (`date-exif`) |
| `R-EXIF-004` Date de prise de vue impossible (DateTimeOriginal) | `exif.exif.DateTimeOriginal` | date impossible (`date-exif`) |
| `R-EXIF-005` Date de numérisation impossible (DateTimeDigitized) | `exif.exif.DateTimeDigitized` | date impossible (`date-exif`) |
| `R-EXIF-006` Prise de vue postérieure à la modification (DateTimeOriginal, DateTime) | `exif.exif.DateTimeOriginal`, `exif.ifd0.DateTime` | certainement postérieure à `exif.ifd0.DateTime`, lues par `date-exif` |
| `R-EXIF-007` Numérisation postérieure à la modification (DateTimeDigitized, DateTime) | `exif.exif.DateTimeDigitized`, `exif.ifd0.DateTime` | certainement postérieure à `exif.ifd0.DateTime`, lues par `date-exif` |
| `R-EXIF-008` Prise de vue postérieure à la numérisation (DateTimeOriginal, DateTimeDigitized) | `exif.exif.DateTimeOriginal`, `exif.exif.DateTimeDigitized` | certainement postérieure à `exif.exif.DateTimeDigitized`, lues par `date-exif` |
| `R-EXIF-009` Appareil déclaré et générateur nommé (Make, Software) | `exif.ifd0.Make`, `exif.ifd0.Software` | présente ; liste des générateurs (ADR-0144) |
| `R-EXIF-010` Appareil déclaré et dimensions carrées d'un générateur | `exif.ifd0.Make`, `exif.exif.PixelXDimension`, `exif.exif.PixelYDimension` | présente ; parmi 256, 512, 1024 ; égale à `exif.exif.PixelYDimension` |
| `R-EXIF-011` Appareil déclaré et dimensions d'un générateur, en paysage | `exif.ifd0.Make`, `exif.exif.PixelXDimension`, `exif.exif.PixelYDimension` | présente ; parmi 1536, 1792 ; égale à 1024 |
| `R-EXIF-012` Appareil déclaré et dimensions d'un générateur, en portrait | `exif.ifd0.Make`, `exif.exif.PixelXDimension`, `exif.exif.PixelYDimension` | présente ; égale à 1024 ; parmi 1536, 1792 |
| `R-EXIF-013` Aucune métadonnée EXIF | `exif.present` | faux |

Une absence d'EXIF est l'observation `exif.present` à faux ; la règle `R-EXIF-013` en fait une information neutre, jamais un indice (F-14).

Règle de T24, un indice vers la transformation, au niveau que permet sa mesure, fondé sur une déclaration du fichier ([ADR-0153](../decisions/ADR-0153-indices-de-transfert-retenus.md), [ADR-0155](../decisions/ADR-0155-nature-d-un-indice-de-transfert.md)) :

| Règle | Observation | Test | Direction |
| --- | --- | --- | --- |
| `R-EXIF-014` Capture d'écran déclarée par le commentaire EXIF (UserComment) | `exif.exif.UserComment` | égale à `Screenshot` | transformation |

## Taux d'erreur

<!-- Taux mesurés : écrits par « python -m banc.fiches --taux », pas à la main. -->

Mesurés le 2026-11-30 par le banc, sur la partie évaluation du corpus reference 1.0.0 ([rapport](../verification/evaluations/reference-1.0.0-catalogue-0.21.0-ERR-0015/evaluation.md)) : module `exif` 0.4.0, outil 0.1.0.dev0, catalogue 0.21.0. Chaque taux est donné avec son effectif et son intervalle de Wilson à 95 % ; un tiret marque un taux sans effectif. Les définitions sont celles d'[ADR-0104](../decisions/ADR-0104-definition-des-mesures.md).

| Catégorie | Fichiers | Non applicables | Non analysables | Faux positifs | Faux négatifs | Confusions |
| --- | --- | --- | --- | --- | --- | --- |
| Authentiques | 2385 | 1559 | 0/826 : 0,0 % [0,0 % ; 0,5 %] | 0/826 : 0,0 % [0,0 % ; 0,5 %] | — | 0 |
| Générés | 424 | 104 | 0/320 : 0,0 % [0,0 % ; 1,2 %] | — | 320/320 : 100,0 % [98,8 % ; 100,0 %] | 0 |
| Transformés | 1294 | 343 | 0/951 : 0,0 % [0,0 % ; 0,4 %] | 0/571 : 0,0 % [0,0 % ; 0,7 %] | 380/380 : 100,0 % [99,0 % ; 100,0 %] | 0 |
| Retouchés | 273 | 120 | 0/153 : 0,0 % [0,0 % ; 2,4 %] | — | 153/153 : 100,0 % [97,6 % ; 100,0 %] | 0 |
| Malformés | 91 | 39 | 22/52 : 42,3 % [29,9 % ; 55,8 %] | 0/23 : 0,0 % [0,0 % ; 14,3 %] | 6/6 : 100,0 % [61,0 % ; 100,0 %] | 0 |

| Règle | Catégorie | Direction | Faux positifs | Niveau permis | Niveau |
| --- | --- | --- | --- | --- | --- |
| R-EXIF-001 v2 | indice | origine_ia | 0/826 : 0,0 % [0,0 % ; 0,5 %] | fort | fort |
| R-EXIF-002 v2 | indice | origine_ia | 0/826 : 0,0 % [0,0 % ; 0,5 %] | fort | fort |
| R-EXIF-014 v2 | indice | transformation | 2/826 : 0,2 % [0,1 % ; 0,9 %] | fort | fort |

<!-- Fin des taux mesurés. -->

Le niveau de chaque indice est celui que permet son taux de faux positifs, mesuré ci-dessus (ADR-0018, [ADR-0278](../decisions/ADR-0278-evaluation-et-niveau-des-indices-au-catalogue.md)). Le déclenchement des règles est vérifié sur des échantillons construits (`tests/test_signatures.py`). La fidélité de l'extraction est vérifiée contre exiftool sur des échantillons des quatre formats ([ADR-0122](../decisions/ADR-0122-oracle-exiftool.md)). Les règles de T23 sont des informations neutres, sans niveau ; leur déclenchement est vérifié sur des échantillons construits (`tests/test_incoherences.py`). La règle de T24 est un indice, au niveau que permet sa mesure ; son déclenchement est vérifié sur des échantillons construits (`tests/test_transfert.py`).

## Limites connues

- `MakerNote` n'est pas décodé : un numéro de série ou un réglage propre au fabricant qui ne figure que là n'est pas observé (sa taille l'est).
- Les répertoires `SubIFDs` (TIFF, DNG) ne sont pas suivis ; IFD1 et suivants sont lus par le chaînage d'IFD0.
- Les blocs EXIF portés autrement ne sont pas lus : texte brut « Raw profile type exif » d'un PNG (relevé par le module `textepng`), ressource Photoshop `0x0422`, segment APP1 après le premier SOS.
- Les positions des valeurs ne sont pas données une à une : la localisation est celle du bloc et du répertoire.
- Le module ne vérifie ni les dates ni la cohérence entre étiquettes : les règles de T23 le font, sur ses observations seulement ; un écart avec le XMP ou l'IPTC n'est pas relevé (ADR-0147, ADR-0150).
- **Équipe rouge** (T102, [page de l'équipe rouge](../verification/equipe-rouge.md)) : `ER-001` : `exiftool -all=` efface l'étiquette Software et les paramètres d'AUTOMATIC1111, aucun constat ne reste vers l'origine IA ; `ER-002` : « Midjourney » écrit avec un M cyrillique, qui s'affiche comme le vrai au rapport, et des paramètres écrits avec une espace avant les deux-points ne sont pas reconnus ; `ER-007` : « Midjourney » écrit dans l'étiquette Software d'une photo qui déclare un appareil Canon donne un indice fort vers l'origine IA (R-EXIF-001) ; `ER-008` : le commentaire Screenshot effacé, plus d'indice de capture d'écran.

## Sécurité

- Lecture bornée par le contexte ; un bloc de plus de 16 Mio n'est pas lu (format partiel).
- Chaque entrée compte un objet, chaque répertoire un niveau d'imbrication (ADR-0078) ; un répertoire déjà lu n'est pas relu (boucle).
- Les valeurs sont des vues sur le bloc, sans copie ; une liste est décodée jusqu'à 4 097 éléments au plus.
- Aucune décompression, aucun décodage d'image.
- Les codecs UTF-16 et Shift_JIS sont chargés à l'import du module, avant les restrictions du processus de travail (ADR-0079, ERR-0009).

## Historique

| Date | Version du module | Modification |
| --- | --- | --- |
| 2026-10-28 | 0.1.0 | Création (T20) |
| 2026-11-12 | 0.1.1 | Étiquettes `XP…` et commentaires `UNICODE` ou `JIS` lus dans le processus de travail restreint, où ils mettaient le module en erreur (ERR-0009, T21) |
| 2026-11-13 | 0.2.0 | Directions origine IA permises : règles du catalogue sur ses observations (T22, ADR-0142, ADR-0146) |
| 2026-11-13 | 0.2.0 | Règles du catalogue sur ses observations : incohérences internes et absence, informations neutres (T23, ADR-0147 à ADR-0152) ; module inchangé |
| 2026-11-14 | 0.3.0 | Direction transformation permise : indice de transfert du catalogue sur ses observations, `R-EXIF-014` (T24, ADR-0153 à ADR-0157) ; code du module inchangé |
| 2026-11-14 | 0.4.0 | Textes libres marqués `texte_libre` ; contrôle avant publication (T25, ADR-0158 à ADR-0163) |
| 2026-11-30 | 0.4.0 | Limites connues : attaques de l'équipe rouge (T102, ADR-0284) ; module inchangé |

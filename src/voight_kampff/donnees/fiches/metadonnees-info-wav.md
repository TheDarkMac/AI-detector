# Fiche technique — Liste INFO et bloc bext d'un WAV

- **Module** : `infowav` (version 0.3.0)
- **Tâche** : T21, T22, T23, T25
- **Exigences** : F-10, F-12, F-90, ES-13
- **Formats** : `wav`
- **Directions permises** : `origine_ia`, `rien_de_particulier`
- **Règles** : aucune
- **Bibliothèques** : aucune

## Question

Que déclarent la liste `INFO` d'un WAV (titre, logiciel `ISFT`, date `ICRD`, commentaire) et, pour un WAV de diffusion, son bloc `bext` (description, auteur, date, historique de codage) ?

## Principe

Le module parcourt les blocs RIFF du WAV (Microsoft, « Multimedia Programming Interface and Data Specifications », 1991) par le lecteur du projet ([ADR-0131](../decisions/ADR-0131-un-module-par-famille-de-balises.md)), sans lire les données audio. D'une liste `LIST` de type `INFO`, il lit chaque sous-bloc : identifiant de quatre lettres, longueur, texte terminé par un nul. Du bloc `bext` (EBU Tech 3285), il lit les champs de taille fixe, la référence temporelle, la version, l'UMID et l'historique de codage.

## Entrées

| Format | Emplacement lu ([ADR-0132](../decisions/ADR-0132-emplacements-lus-dans-les-conteneurs-audio-et-video.md)) |
| --- | --- |
| WAV | Chaque `LIST` de type `INFO` ; chaque bloc `bext` |

Aucune donnée de référence. Ne sont pas lus : `iXML`, `cart`, `LIST` d'autres types (`adtl`), données audio. Le bloc `id3` est lu par `id3`, le bloc `_PMX` par `xmp`.

## Sorties

Noms d'observation ([ADR-0133](../decisions/ADR-0133-noms-et-valeurs-des-balises-audio-et-video.md)) :

| Nom | Valeur |
| --- | --- |
| `infowav.present` | Vrai si une liste `INFO` ou un bloc `bext` a été trouvé ; toujours observé (F-14) |
| `infowav.blocs` | Nombre de listes `INFO` et de blocs `bext` |
| `infowav.<identifiant>` | Texte d'un sous-bloc `INFO` : `INAM` titre, `IART` artiste, `ICMT` commentaire, `ICRD` date de création, `ISFT` logiciel, `ICOP` droits, `IENG` ingénieur… |
| `infowav.bext.Description`, `.Originator`, `.OriginatorReference`, `.OriginationDate`, `.OriginationTime`, `.CodingHistory` | Textes du bloc `bext`, sans les nuls de remplissage |
| `infowav.bext.TimeReference` | Premier échantillon depuis minuit, unité « échantillons » |
| `infowav.bext.Version` | Version du bloc |
| `infowav.bext.UMID` | UMID en hexadécimal, sans les nuls de fin (version 1 et suivantes, s'il n'est pas nul) |

- Textes : UTF-8 s'ils sont valides, Latin-1 sinon, la spécification ne fixant pas l'encodage ([ADR-0118](../decisions/ADR-0118-valeurs-tirees-du-fichier.md)). Texte vide : rien n'est observé.
- Dates telles qu'écrites (`ICRD`, `OriginationDate` `AAAA-MM-JJ`, `OriginationTime` `HH:MM:SS`) ; T23 ne les compare pas, faute de paire de dates que fixe la norme ([ADR-0150](../decisions/ADR-0150-incoherences-retenues.md)).

Le module n'émet aucun constat ; les règles du catalogue qui lisent ses observations sont à la rubrique « Ce qui déclenche un constat ».

## Données identifiantes

| Catégorie | Champs |
| --- | --- |
| `metadonnee_nominative` | `IART`, `ICMS`, `ICOP`, `IENG`, `ITCH`, `IMUS`, `IPRO`, `ISTR`, `IWRI`, `IEDT` ; `bext` `Originator` |
| `numero_de_serie` | `bext` `OriginatorReference` et `UMID`, dont la forme normalisée porte le numéro de série de l'enregistreur (EBU R 99, SMPTE 330M) |
| `lieu` | `IARL` (lieu d'archivage) |
| `texte_libre` | `INAM`, `ICMT`, `ISBJ`, `IKEY`, `IPRD` ; `bext` `Description` |

Voir [ADR-0159](../decisions/ADR-0159-lieux-nommes-et-textes-libres.md) et [ADR-0160](../decisions/ADR-0160-champs-lieux-et-textes-libres.md). Ces données sont comptées et nommées, sans leur valeur, par la rubrique « Contrôle avant publication » du rapport et par le résumé ([ADR-0158](../decisions/ADR-0158-forme-du-controle-avant-publication.md)).

## Hypothèses distinguées

| Hypothèse | Ce que la technique en dit |
| --- | --- |
| Capture brute | Rien |
| Transformation banale | Rien |
| Retouche | Rien |
| Génération | Ce que le fichier en déclare, sans vérification : nom d'un générateur dans `ISFT` |

Le module n'émet aucun constat : il extrait. Les règles du catalogue qui lisent ses observations ne distinguent pas la génération d'une transformation banale par une mesure ([ADR-0022](../decisions/ADR-0022-hypotheses-distinguees.md)) : elles rapportent ce que le fichier déclare, en indice ([ADR-0142](../decisions/ADR-0142-constats-d-une-declaration-du-fichier.md)). Une transformation banale n'écrit pas ces champs, mais peut les conserver ou les effacer ; la mesure sur le corpus (T100) dira ce que valent ces déclarations. Un `ISFT` ou un historique de codage sont des déclarations que quiconque peut écrire (cas d'abus C-02).

## Ce qui déclenche un constat

Le module n'émet aucun constat. Les règles « moteur » du catalogue qui lisent ses observations ([guide du catalogue](../catalogue/README.md)), toutes des indices fondés sur une déclaration du fichier, chacun au niveau que permet sa mesure (« Taux d'erreur ») :

| Règle | Observation | Test | Direction |
| --- | --- | --- | --- |
| `R-INFOWAV-001` Générateur nommé par le logiciel d'un WAV ([ADR-0144](../decisions/ADR-0144-noms-de-generateurs-dans-les-champs-logiciels.md)) | `infowav.ISFT` | liste des générateurs (ADR-0144) | origine IA |

Règles de T23, des informations neutres fondées sur une déclaration du fichier, ou pour l'absence sur la lecture de sa structure ([ADR-0149](../decisions/ADR-0149-constat-d-une-incoherence.md), [ADR-0151](../decisions/ADR-0151-absence-de-metadonnees.md)) :

| Règle | Observations | Test |
| --- | --- | --- |
| `R-INFOWAV-002` Aucune métadonnée RIFF (INFO, bext) | `infowav.present` | faux |

Une absence de liste et de bloc est l'observation `infowav.present` à faux ; la règle `R-INFOWAV-002` en fait une information neutre, jamais un indice (F-14).

## Taux d'erreur

<!-- Taux mesurés : écrits par « python -m banc.fiches --taux », pas à la main. -->

Mesurés le 2026-11-30 par le banc, sur la partie évaluation du corpus reference 1.0.0 ([rapport](../verification/evaluations/reference-1.0.0-catalogue-0.21.0-ERR-0015/evaluation.md)) : module `infowav` 0.3.0, outil 0.1.0.dev0, catalogue 0.21.0. Chaque taux est donné avec son effectif et son intervalle de Wilson à 95 % ; un tiret marque un taux sans effectif. Les définitions sont celles d'[ADR-0104](../decisions/ADR-0104-definition-des-mesures.md).

| Catégorie | Fichiers | Non applicables | Non analysables | Faux positifs | Faux négatifs | Confusions |
| --- | --- | --- | --- | --- | --- | --- |
| Authentiques | 2385 | 2252 | 0/133 : 0,0 % [0,0 % ; 2,8 %] | 0/133 : 0,0 % [0,0 % ; 2,8 %] | — | 0 |
| Générés | 424 | 424 | — | — | — | 0 |
| Transformés | 1294 | 1280 | 1/14 : 7,1 % [1,3 % ; 31,5 %] | 0/13 : 0,0 % [0,0 % ; 22,8 %] | — | 0 |
| Retouchés | 273 | 259 | 1/14 : 7,1 % [1,3 % ; 31,5 %] | — | 13/13 : 100,0 % [77,2 % ; 100,0 %] | 0 |
| Malformés | 91 | 66 | 22/25 : 88,0 % [70,0 % ; 95,8 %] | 0/3 : 0,0 % [0,0 % ; 56,1 %] | — | 0 |

| Règle | Catégorie | Direction | Faux positifs | Niveau permis | Niveau |
| --- | --- | --- | --- | --- | --- |
| R-INFOWAV-001 v2 | indice | origine_ia | 0/133 : 0,0 % [0,0 % ; 2,8 %] | modere | modere |

<!-- Fin des taux mesurés. -->

Le niveau de chaque indice est celui que permet son taux de faux positifs, mesuré ci-dessus (ADR-0018, [ADR-0278](../decisions/ADR-0278-evaluation-et-niveau-des-indices-au-catalogue.md)). Le déclenchement des règles est vérifié sur des échantillons construits (`tests/test_signatures.py`). Fidélité de l'extraction vérifiée contre exiftool sur un WAV écrit par ffmpeg, liste `INFO` et bloc `bext` ([ADR-0135](../decisions/ADR-0135-oracle-des-balises-par-ffmpeg.md)). Écarts connus : exiftool lit les textes `INFO` en Latin-1 (« Titre accentuÃ© » pour un titre écrit en UTF-8 par ffmpeg), et joint `OriginationDate` et `OriginationTime` en une seule date. Les règles de T23 sont des informations neutres, sans niveau ; leur déclenchement est vérifié sur des échantillons construits (`tests/test_incoherences.py`).

## Limites connues

- Les champs d'intensité sonore de la version 2 du bloc `bext` ne sont pas observés.
- Un sous-bloc `INFO` qui déborde de sa liste arrête la lecture de la liste (non menée) ; les sous-blocs lus avant restent observés.
- Un WAV RF64 (taille sur 64 bits) n'est pas reconnu comme WAV par l'identification.
- Un même identifiant répété donne deux observations du même nom.
- **Équipe rouge** (T102, [page de l'équipe rouge](../verification/equipe-rouge.md)) : `ER-006` : le nom du générateur dans ISFT, écrit avec une lettre cyrillique qui s'affiche comme la latine, n'est pas reconnu.

## Sécurité

- Lecture bornée par le contexte : un bloc de plus de 16 Mio n'est pas lu (format partiel) ; les données audio sont sautées sans être lues.
- Chaque bloc RIFF et chaque sous-bloc `INFO` comptent un objet (ADR-0078).

## Historique

| Date | Version du module | Modification |
| --- | --- | --- |
| 2026-11-13 | 0.1.0 | Création (T21, complément audio et vidéo) |
| 2026-11-13 | 0.2.0 | Directions origine IA permises : règles du catalogue sur ses observations (T22, ADR-0142, ADR-0146) |
| 2026-11-13 | 0.2.0 | Règles du catalogue sur ses observations : incohérences internes et absence, informations neutres (T23, ADR-0147 à ADR-0152) ; module inchangé |
| 2026-11-14 | 0.3.0 | Lieu d'archivage et textes libres marqués ; contrôle avant publication (T25, ADR-0158 à ADR-0163) |
| 2026-11-30 | 0.3.0 | Limites connues : attaques de l'équipe rouge (T102, ADR-0284) ; module inchangé |

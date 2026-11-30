# Fiche technique — Commentaires Vorbis

- **Module** : `vorbis` (version 0.3.0)
- **Tâche** : T21, T22, T23, T25
- **Exigences** : F-10, F-12, F-90, ES-13
- **Formats** : `flac`, `ogg`
- **Directions permises** : `origine_ia`, `rien_de_particulier`
- **Règles** : aucune
- **Bibliothèques** : aucune

## Question

Que déclarent les commentaires Vorbis d'un FLAC ou d'un Ogg : bibliothèque d'encodage (chaîne du fournisseur), titre, interprètes, encodeur, date, champs libres ?

## Principe

Les commentaires Vorbis (Vorbis I, §5) sont une chaîne du fournisseur suivie de champs `NOM=valeur` en UTF-8, chacun précédé de sa longueur. Le module les trouve par le lecteur du projet ([ADR-0131](../decisions/ADR-0131-un-module-par-famille-de-balises.md)) : dans un FLAC, le bloc de métadonnées `VORBIS_COMMENT` (RFC 9639) ; dans un Ogg (RFC 3533), le paquet de commentaires de chaque flux, réassemblé page après page. Aucun son n'est décodé.

## Entrées

| Format | Emplacement lu ([ADR-0132](../decisions/ADR-0132-emplacements-lus-dans-les-conteneurs-audio-et-video.md)) |
| --- | --- |
| FLAC | Chaque bloc `VORBIS_COMMENT`, après d'éventuelles balises ID3v2 |
| Ogg | Second paquet de chaque flux Vorbis (`\x03vorbis`), Opus (`OpusTags`), Theora (`\x81theora`), Speex, FLAC (bloc `VORBIS_COMMENT`) du premier maillon |

Aucune donnée de référence. Ne sont pas lus : bloc `PICTURE` d'un FLAC, flux d'un autre codec (Skeleton…), maillons Ogg après le premier.

## Sorties

Noms d'observation ([ADR-0133](../decisions/ADR-0133-noms-et-valeurs-des-balises-audio-et-video.md)) :

| Nom | Valeur |
| --- | --- |
| `vorbis.present` | Vrai si un bloc ou paquet de commentaires a été trouvé ; toujours observé (F-14) |
| `vorbis.blocs` | Nombre de blocs ou paquets de commentaires |
| `vorbis.vendor` | Chaîne du fournisseur : `reference libvorbis…`, `Lavf61.7.100`… |
| `vorbis.<NOM>` | Valeur d'un champ, le nom en majuscules ; liste si le champ est répété |
| `vorbis.METADATA-BLOCK-PICTURE.taille`, `vorbis.COVERART.taille` | Taille, en octets, d'une image codée en base 64 |

- Champs usuels : `TITLE`, `ARTIST`, `ALBUM`, `DATE`, `ENCODER` (ffmpeg y écrit `Lavc…` et le nom du codec), `COMMENT`, `DESCRIPTION`. Le nom passe par la règle des composants d'ADR-0117 (`METADATA_BLOCK_PICTURE` devient `METADATA-BLOCK-PICTURE`).
- Valeurs en UTF-8, caractère de remplacement pour un octet invalide ; date telle qu'écrite.
- Chaque flux d'un Ogg donne ses propres observations ; leur localisation (« flux 0000abcd / commentaires ») les distingue.

Le module n'émet aucun constat ; les règles du catalogue qui lisent ses observations sont à la rubrique « Ce qui déclenche un constat ».

## Données identifiantes

| Catégorie | Champs |
| --- | --- |
| `metadonnee_nominative` | `ARTIST`, `ALBUMARTIST`, `ALBUM ARTIST`, `PERFORMER`, `COMPOSER`, `LYRICIST`, `CONDUCTOR`, `ARRANGER`, `REMIXER`, `PRODUCER`, `AUTHOR`, `WRITER`, `PUBLISHER`, `COPYRIGHT`, `CONTACT`, `ENCODED-BY`, `ENCODEDBY` |
| `lieu` | `LOCATION` |
| `texte_libre` | `TITLE`, `SUBTITLE`, `ALBUM`, `DESCRIPTION`, `COMMENT`, `LYRICS`, `UNSYNCEDLYRICS` |

Un champ hors de ces listes n'est pas marqué ; `ORGANIZATION`, qui nomme un organisme, ne l'est pas non plus ([ADR-0159](../decisions/ADR-0159-lieux-nommes-et-textes-libres.md), [ADR-0160](../decisions/ADR-0160-champs-lieux-et-textes-libres.md)). Ces données sont comptées et nommées, sans leur valeur, par la rubrique « Contrôle avant publication » du rapport et par le résumé ([ADR-0158](../decisions/ADR-0158-forme-du-controle-avant-publication.md)).

## Hypothèses distinguées

| Hypothèse | Ce que la technique en dit |
| --- | --- |
| Capture brute | Rien |
| Transformation banale | Rien |
| Retouche | Rien |
| Génération | Ce que le fichier en déclare, sans vérification : nom d'un générateur dans `ENCODER` |

Le module n'émet aucun constat : il extrait. Les règles du catalogue qui lisent ses observations ne distinguent pas la génération d'une transformation banale par une mesure ([ADR-0022](../decisions/ADR-0022-hypotheses-distinguees.md)) : elles rapportent ce que le fichier déclare, en indice ([ADR-0142](../decisions/ADR-0142-constats-d-une-declaration-du-fichier.md)). Une transformation banale n'écrit pas ces champs, mais peut les conserver ou les effacer ; la mesure sur le corpus (T100) dira ce que valent ces déclarations. La chaîne du fournisseur est écrite par la bibliothèque d'encodage, mais peut être réécrite (cas d'abus C-02).

## Ce qui déclenche un constat

Le module n'émet aucun constat. Les règles « moteur » du catalogue qui lisent ses observations ([guide du catalogue](../catalogue/README.md)), toutes des indices fondés sur une déclaration du fichier, chacun au niveau que permet sa mesure (« Taux d'erreur ») :

| Règle | Observation | Test | Direction |
| --- | --- | --- | --- |
| `R-VORBIS-001` Générateur nommé par le champ Vorbis de l'encodeur ([ADR-0144](../decisions/ADR-0144-noms-de-generateurs-dans-les-champs-logiciels.md)) | `vorbis.ENCODER` | liste des générateurs (ADR-0144) | origine IA |

Règles de T23, des informations neutres fondées sur une déclaration du fichier, ou pour l'absence sur la lecture de sa structure ([ADR-0149](../decisions/ADR-0149-constat-d-une-incoherence.md), [ADR-0151](../decisions/ADR-0151-absence-de-metadonnees.md)) :

| Règle | Observations | Test |
| --- | --- | --- |
| `R-VORBIS-002` Aucun commentaire Vorbis | `vorbis.present` | faux |

Une absence de commentaires est l'observation `vorbis.present` à faux ; la règle `R-VORBIS-002` en fait une information neutre, jamais un indice (F-14).

## Taux d'erreur

<!-- Taux mesurés : écrits par « python -m banc.fiches --taux », pas à la main. -->

Mesurés le 2026-11-30 par le banc, sur la partie évaluation du corpus reference 1.0.0 ([rapport](../verification/evaluations/reference-1.0.0-catalogue-0.21.0-ERR-0015/evaluation.md)) : module `vorbis` 0.3.0, outil 0.1.0.dev0, catalogue 0.21.0. Chaque taux est donné avec son effectif et son intervalle de Wilson à 95 % ; un tiret marque un taux sans effectif. Les définitions sont celles d'[ADR-0104](../decisions/ADR-0104-definition-des-mesures.md).

| Catégorie | Fichiers | Non applicables | Non analysables | Faux positifs | Faux négatifs | Confusions |
| --- | --- | --- | --- | --- | --- | --- |
| Authentiques | 2385 | 2225 | 0/160 : 0,0 % [0,0 % ; 2,3 %] | 0/160 : 0,0 % [0,0 % ; 2,3 %] | — | 0 |
| Générés | 424 | 424 | — | — | — | 0 |
| Transformés | 1294 | 1278 | 1/16 : 6,2 % [1,1 % ; 28,3 %] | 0/15 : 0,0 % [0,0 % ; 20,4 %] | — | 0 |
| Retouchés | 273 | 261 | 1/12 : 8,3 % [1,5 % ; 35,4 %] | — | 11/11 : 100,0 % [74,1 % ; 100,0 %] | 0 |
| Malformés | 91 | 64 | 22/27 : 81,5 % [63,3 % ; 91,8 %] | 0/5 : 0,0 % [0,0 % ; 43,4 %] | — | 0 |

| Règle | Catégorie | Direction | Faux positifs | Niveau permis | Niveau |
| --- | --- | --- | --- | --- | --- |
| R-VORBIS-001 v2 | indice | origine_ia | 0/160 : 0,0 % [0,0 % ; 2,3 %] | modere | modere |

<!-- Fin des taux mesurés. -->

Le niveau de chaque indice est celui que permet son taux de faux positifs, mesuré ci-dessus (ADR-0018, [ADR-0278](../decisions/ADR-0278-evaluation-et-niveau-des-indices-au-catalogue.md)). Le déclenchement des règles est vérifié sur des échantillons construits (`tests/test_signatures.py`). Fidélité de l'extraction vérifiée contre exiftool sur un FLAC, un Ogg Vorbis et un Ogg Opus écrits par ffmpeg ([ADR-0135](../decisions/ADR-0135-oracle-des-balises-par-ffmpeg.md)). Les règles de T23 sont des informations neutres, sans niveau ; leur déclenchement est vérifié sur des échantillons construits (`tests/test_incoherences.py`).

## Limites connues

- Un champ sans `=` ou sans nom n'est pas observé ; une longueur qui déborde arrête la lecture du bloc. Le bloc est alors non mené, une fois ; les champs lus avant restent observés.
- Le CRC des pages Ogg n'est pas vérifié.
- Un paquet de commentaires de plus de 16 Mio n'est pas lu (format partiel).
- Deux flux d'un même Ogg qui portent le même champ donnent deux observations du même nom.
- **Équipe rouge** (T102, [page de l'équipe rouge](../verification/equipe-rouge.md)) : `ER-006` : le nom du générateur dans ENCODER, écrit avec une lettre cyrillique qui s'affiche comme la latine, n'est pas reconnu.

## Sécurité

- Lecture bornée par le contexte ; les pages audio ne sont parcourues que jusqu'au dernier paquet de commentaires attendu.
- Chaque page Ogg, chaque bloc FLAC et chaque champ comptent un objet (ADR-0078).

## Historique

| Date | Version du module | Modification |
| --- | --- | --- |
| 2026-11-13 | 0.1.0 | Création (T21, complément audio et vidéo) |
| 2026-11-13 | 0.2.0 | Directions origine IA permises : règles du catalogue sur ses observations (T22, ADR-0142, ADR-0146) |
| 2026-11-13 | 0.2.0 | Règles du catalogue sur ses observations : incohérences internes et absence, informations neutres (T23, ADR-0147 à ADR-0152) ; module inchangé |
| 2026-11-14 | 0.3.0 | Lieu et textes libres marqués ; contrôle avant publication (T25, ADR-0158 à ADR-0163) |
| 2026-11-30 | 0.3.0 | Limites connues : attaques de l'équipe rouge (T102, ADR-0284) ; module inchangé |

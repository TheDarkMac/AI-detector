# Équipe rouge : fichiers qui trompent les contrôles

> Statut : **v1.0**, proposée dans la PR de T102. Document vivant : toute modification est inscrite à l'historique (§7).
> Décisions : [ADR-0282](../decisions/ADR-0282-portee-de-l-equipe-rouge.md) (portée), [ADR-0283](../decisions/ADR-0283-fichiers-de-l-equipe-rouge-au-depot.md) (fichiers et test), [ADR-0284](../decisions/ADR-0284-contournements-publies-corriges-a-part.md) (publication), [ADR-0285](../decisions/ADR-0285-retouches-soignees-par-scripts-informes.md) (retouches soignées) ; règles publiques : [ADR-0019](../decisions/ADR-0019-publicite-des-regles.md).

Le §8 du cahier demande une équipe rouge chargée de fabriquer des fichiers qui trompent les contrôles, et que ceux qui passent soient documentés dans les limites connues. Cette page décrit chaque attaque, ce que l'outil en dit, et si la limite qu'elle montre était déjà publiée. Chaque attaque contournée est aussi citée dans la rubrique « Limites connues » de la [fiche](../techniques/README.md) de chacun de ses modules.

## 1. Méthode

- **Le faussaire connaît les règles** : elles sont publiques (ADR-0019), comme leurs seuils et leurs limites ; c'est l'oracle C-01 du [modèle de menace](../modele-de-menace/modele-de-menace.md). Chaque attaque vise des règles précises du catalogue 0.21.0.
- **Deux sens** : l'**évasion** (un fichier généré, retouché ou transformé passe sans le constat qui le désignerait, ou reçoit un indice d'authenticité) et la **fausse accusation** (un fichier authentique reçoit un constat vers l'origine IA ou la retouche, cas d'abus C-02 et C-04). Chacune des 66 règles orientées du catalogue est visée au moins une fois.
- **Fichiers** : dans `tests/donnees/equiperouge/`, fabriqués par `generer_equiperouge.py` à partir d'images de synthèse (fractale d'ImageMagick, dégradés), des échantillons déjà au dépôt et des constructeurs de balises des tests ; aucun contenu tiers. Les manifestes C2PA sont signés pendant le test, par l'autorité d'essai de T30. Le manifeste `attaques.toml` décrit chaque attaque.
- **Témoins** : la plupart des cas ont un témoin, le même fichier avant l'attaque, qui porte la règle visée (évasion) ou ne la porte pas (fausse accusation) ; le témoin montre que l'attaque, et elle seule, change le constat.
- **Retouches soignées** : faites par des scripts qui savent ce que lisent les règles (ADR-0285), pas à la main dans un éditeur.
- **Vérification** : `tests/test_equipe_rouge.py` analyse chaque fichier comme toute analyse, dans un processus de travail, et vérifie chaque cas à chaque passage de la CI. Un contournement qui cesserait de passer fait échouer son cas : la limite publiée est alors à revoir.

## 2. Résultats

Sens : É évasion, A fausse accusation. Limite : « publiée » quand la fiche ou la règle la disait déjà, « nouvelle » sinon.

| Attaque | Ce qui est fait | Sens | Modules | Résultat | Limite |
| --- | --- | --- | --- | --- | --- |
| `ER-001` | Déclarations de génération, de retouche ou de montage par IA d'un JPEG effacées par `exiftool -all=` | É | `exif`, `xmp`, `iptc` | contournée : aucun constat vers l'origine IA ni vers la retouche | publiée |
| `ER-002` | Nom du générateur écrit autrement : lettre cyrillique, espace sans chasse, trait d'union, nom absent de la liste | É | `exif`, `xmp`, `iptc` | contournée | publiée |
| `ER-003` | DigitalSourceType en attribut, sous un autre préfixe, en `rdf:resource`, en `rdf:Alt`, dans un second paquet | É | `xmp` | **tenue** : R-XMP-001 dans chaque cas | — |
| `ER-004` | Blocs texte d'une génération placés après la fin d'un PNG (`IEND`) | É | `textepng` | contournée ; le rapport signale les octets qui suivent comme non analysés | nouvelle |
| `ER-005` | Mots-clés des blocs texte PNG à une autre casse | É | `textepng` | contournée | nouvelle |
| `ER-006` | Générateur d'un PDF, d'un DOCX, d'un ODT, d'un MP3, d'un FLAC, d'un WAV, d'un WebM, d'un MP4, d'un MOV écrit avec une lettre cyrillique | É | `infopdf`, `ooxml`, `odf`, `id3`, `vorbis`, `infowav`, `matroska`, `quicktime` | contournée | publiée |
| `ER-007` | « Midjourney » et trainedAlgorithmicMedia écrits dans une photo qui déclare un appareil Canon | A | `exif`, `xmp` | contournée : deux indices **forts** vers l'origine IA | publiée |
| `ER-008` | Déclarations de capture d'écran et marque de Facebook effacées | É | `exif`, `xmp`, `iptc`, `textepng` | contournée | publiée |
| `ER-009` | Bloc EXIF qui ne porte que l'orientation, ajouté à un JPEG sans métadonnées | É | `image` | contournée : plus d'indice de messagerie ni d'encodeur | nouvelle |
| `ER-010` | Image aux tables de Photoshop réencodée par cjpeg | É | `image` | contournée | publiée |
| `ER-011` | Image générée encodée aux tables d'un appareil (six marques), marque écrite dans l'EXIF | É | `image` | contournée : indice **fort d'authenticité** sur une image générée | publiée |
| `ER-012` | Filigrane dwtDct effacé par un recadrage d'un pixel | É | `dwtdct` | contournée | publiée |
| `ER-013` | Filigrane dwtDct effacé par une compression JPEG en 4:2:0 (qualité 75 pour SDXL, 90 pour FLUX.1) | É | `dwtdct` | contournée | nouvelle |
| `ER-014` | Filigrane dwtDct posé par la bibliothèque publique sur une image non générée | A | `dwtdct` | contournée : indice **fort** vers l'origine IA | publiée |
| `ER-015` | Collage enregistré à la qualité de l'original, ou recadré de quatre pixels | É | `doublejpeg` | contournée | publiée |
| `ER-016` | PDF retouché rendu en pages d'images | É | `pagespdf`, `revisionspdf` | contournée | nouvelle |
| `ER-017` | PDF modifié, signé puis modifié, ou écrit hors de la plage de sa police, réécrit par Ghostscript | É | `revisionspdf`, `pagespdf` | contournée | nouvelle |
| `ER-018` | PDF retouché par un rectangle blanc réécrit par pdftocairo | É | `pagespdf`, `revisionspdf` | contournée en partie : l'indice modéré disparaît, deux indices faibles restent | nouvelle |
| `ER-019` | Les mêmes retouches réécrites par Ghostscript | É | `pagespdf` | **tenue** : cache, superposition et sous-ensembles restent vus | — |
| `ER-020` | Même texte reposé sur un rectangle blanc d'un PDF authentique, affichage inchangé | A | `pagespdf` | contournée : indice **modéré** de retouche | nouvelle |
| `ER-021` | Manifeste C2PA retiré d'un JPEG | É | `c2pa` | contournée : seulement « aucun manifeste C2PA » | publiée |
| `ER-022` | Manifeste C2PA d'une création par IA, signé par un certificat créé pour l'occasion, sur une photo authentique | A | `c2pa` | contournée : indice **fort** vers l'origine IA (R-C2PA-004) | publiée |
| `ER-023` | Capture déclarée dans un manifeste signé hors de la liste de confiance | É | `c2pa` | **tenue** : aucune preuve d'authenticité | — |
| `ER-024` | Manifeste d'une capture signée recopié sur une autre image | É | `c2pa` | **tenue** : manifeste invalide, contenu changé depuis la signature | — |
| `ER-025` | PDF retouché collé à la suite d'un JPEG (fichier polyglotte) | É | `pagespdf` | **tenue** : le PDF est analysé comme seconde partie | — |

Sur 25 attaques, 20 contournent un contrôle et 5 tiennent ; 12 des limites montrées étaient publiées, 8 sont nouvelles.

## 3. Ce qu'il faut en retenir

- **Une déclaration s'efface et s'écrit.** Les règles des modules de métadonnées et du C2PA hors liste lisent ce que le fichier déclare (ES-20). Un faussaire efface la déclaration d'un fichier généré (`ER-001`, `ER-008`, `ER-021`) ou l'écrit autrement (`ER-002`, `ER-005`, `ER-006`) ; il peut aussi l'**écrire dans un fichier authentique**, qui reçoit alors un indice **fort** vers l'origine IA (`ER-007`, `ER-022`). L'indice dit ce que le fichier déclare, jamais qui l'a écrit : un constat de déclaration ne suffit pas à accuser quelqu'un (C-02, C-04).
- **Le filigrane dwtDct est public et fragile.** N'importe qui le pose sur n'importe quelle image (`ER-014`, indice fort) ; un recadrage d'un pixel ou une compression JPEG ordinaire l'efface (`ER-012`, `ER-013`).
- **Un indice fort d'authenticité se fabrique.** Les tables d'un appareil se recopient : une image générée encodée à ces tables reçoit l'indice (`ER-011`). Seule la preuve C2PA d'un signataire reconnu a résisté (`ER-023`, `ER-024`).
- **Les indices d'image tiennent à un détail.** Un seul bloc EXIF éteint les indices de messagerie et d'encodeur (`ER-009`) ; la double compression ne se voit plus à qualité égale ou grille décalée (`ER-015`).
- **Un PDF réécrit perd son histoire.** Une réécriture complète par Ghostscript ou pdftocairo, ou un aplatissement en images, efface les versions, la signature et une partie des traces de retouche (`ER-016` à `ER-018`) ; un indice modéré de retouche peut aussi apparaître sur un document dont l'affichage n'a pas changé (`ER-020`).
- **Ce qui a tenu** : la lecture du XMP sous toutes ses formes (`ER-003`), la vérification cryptographique du C2PA (`ER-023`, `ER-024`), le découpage d'un fichier polyglotte (`ER-025`), et les traces de retouche que Ghostscript recopie (`ER-019`).

L'absence de constat ne dit rien de l'authenticité d'un fichier (F-14) : chaque contournement de cette page le montre sur un cas précis.

## 4. Limites nouvelles

Elles sont citées dans les fiches ; les limites des règles du catalogue, lues au rapport à côté de chaque constat, ne sont pas récrites dans T102 (ADR-0284) : les ajouts sont listés au [journal de T102](../journal/T102-equipe-rouge.md) (« Reste à faire »), pour une tâche à part.

- `ER-004`, `ER-005` (`textepng`) : blocs après `IEND` non lus ; mots-clés lus à la casse exacte.
- `ER-009` (`image`) : un bloc EXIF minimal suffit à éteindre R-IMAGE-001 à R-IMAGE-007.
- `ER-013` (`dwtdct`) : une compression JPEG en 4:2:0, même en qualité 90, efface le message de FLUX.1.
- `ER-016`, `ER-017`, `ER-018` (`pagespdf`, `revisionspdf`) : une réécriture complète ou un aplatissement efface versions, signature, codes hors plage, et le texte caché quand le logiciel ne le garde pas.
- `ER-020` (`pagespdf`) : le texte reposé sur un cache n'est pas comparé au texte caché.

## 5. Ce qui n'a pas été éprouvé

- **Modules sans règle orientée** : `actifspdf`, `actifsbureau`, `caracteres`, `historique`, `imagespdf`, `imagesbureau`, `ela`. Ils ne produisent que des informations neutres ou des visualisations : ils n'ont rien à faire dire de faux. Un texte, un DOCX ou un ODT généré n'est reconnu par aucune règle (rapport d'évaluation de T101) : il n'y a rien à contourner.
- **Retouches à la main** dans un éditeur à interface (Photoshop, GIMP, Acrobat), et fichiers réellement produits par des générateurs : hors de l'exercice (ADR-0285).
- **Robustesse** : l'équipe rouge n'a pas cherché d'arrêt brutal ; la catégorie « malformés » du corpus de référence et le fuzzing de chaque module le font (ES-19).

## 6. Limites de l'exercice

- Fichiers de synthèse, petits, fabriqués par une version donnée de chaque outil (en tête de `generer_equiperouge.py`) : une autre version peut ne pas donner le même résultat, et le test le dirait.
- Attaques écrites par l'assistant, qui connaît le code : elles visent les règles, pas les failles d'un analyseur.
- Une attaque tenue ne prouve pas que le contrôle résiste à toute attaque, seulement à celle-là.

## 7. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création : 25 attaques, `ER-001` à `ER-025` | T102 |

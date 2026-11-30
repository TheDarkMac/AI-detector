# Glossaire

> Statut : **v1.0**, proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique (§3).
> Source : [glossaire du projet](../glossaire.md), en langage courant (ADR-0021, A-10 de l'[analyse critique](../01-analyse/analyse-critique-cdc-v0.1.md)).

Les mots du rapport et de ce guide, en langage courant. Le glossaire du projet, plus technique, s'applique en cas de doute.

## 1. Termes du rapport

Ce sont les termes du glossaire placé à la fin de chaque rapport HTML, avec la même définition : un test le vérifie.

| Terme | Définition |
| --- | --- |
| Analyse interrompue | Analyse dont une partie n'a pas abouti pour une raison qui dépend de la machine (délai, mémoire, arrêt) : ses résultats ne sont pas garantis reproductibles. |
| Analyse non menée | Analyse qui aurait pu s'appliquer au fichier et ne l'a pas été, avec sa raison. |
| Couverture | Techniques appliquées ou non au fichier et marquages recherchés : un résultat négatif ne vaut que pour eux. |
| Direction | Hypothèse vers laquelle pointe un constat : origine IA, retouche, transformation (recompression, capture d'écran, messagerie), authenticité, ou rien de particulier. |
| Donnée identifiante | Donnée qui peut désigner une source : métadonnée nominative, numéro de série, coordonnées GPS, nom du fichier, empreinte. Masquée par défaut. |
| Empreinte | Résumé cryptographique (SHA-256) du fichier entier : qui détient le même fichier obtient la même empreinte. Elle peut donc désigner une source, et elle est masquée par défaut. |
| Fondement | Ce sur quoi repose un constat : vérification cryptographique, vérification déterministe, déclaration contenue dans le fichier, ou mesure. Une déclaration se réécrit librement. |
| Format réel | Format identifié par le contenu du fichier, non par son extension. |
| Indice | Constat compatible avec une hypothèse, sans l'établir. Il porte un niveau (faible, modéré, fort) fixé par sa règle d'après son taux de faux positifs mesuré. |
| Information neutre | Constat sans valeur probante, par exemple l'absence de métadonnées : il ne pointe vers aucune hypothèse. |
| Isolation | Restrictions imposées au processus qui lit le fichier : sans réseau, sans écriture, sans lancement de programmes. Réduite, elle protège moins le poste. |
| Marquage | Signal lisible par machine, posé exprès pour dire l'origine d'un contenu : manifeste C2PA, déclaration IPTC, filigrane invisible. Il ne couvre que les contenus de ceux qui le posent : son absence ne prouve rien. |
| Métadonnées | Données qu'un fichier déclare sur lui-même (appareil, logiciel, dates, auteur, position), écrites selon une norme : EXIF, XMP, IPTC, blocs texte PNG. Elles se réécrivent librement : l'outil les relève telles qu'elles sont écrites. |
| Niveau | Faible, modéré ou fort : propriété fixe de la règle d'un indice. Une règle dont le taux de faux positifs n'est pas mesuré est au niveau faible. |
| Observation | Donnée relevée dans le fichier (valeur d'un champ, mesure), sans interprétation. |
| Partie | Format reconnu dans le fichier et plage d'octets qu'il occupe. Un fichier polyglotte en a plusieurs ; une image extraite d'un PDF, d'un DOCX ou d'un ODT en est une aussi, numérotée à la suite. |
| Preuve | Fait établi par une vérification cryptographique ou déterministe, accompagné de l'énoncé exact de ce qu'il établit, et seulement cela. |
| Règle | Élément public et versionné du catalogue qui tire un constat d'observations ; elle dit ses limites connues. |

## 2. Autres termes

| Terme | Définition |
| --- | --- |
| Alerte | Ce qui change la portée de tout le rapport, annoncé en tête, rubrique « Attention » : masquage levé, catalogue ou liste de confiance fournis par l'utilisateur, isolation réduite, analyse interrompue. |
| Catalogue (de règles) | Ensemble public, versionné et daté des règles et des marquages recherchés, livré avec l'outil ; sa version, sa date et son empreinte figurent au rapport. `vk --regles` le liste. |
| Constat | Ce qu'une règle tire d'observations : une phrase en langage courant, les données observées, la règle, sa catégorie (preuve, indice, information neutre) et sa direction ; un niveau pour un indice. |
| Contrôle avant publication | Rubrique du rapport qui nomme, sans leur valeur, les données des métadonnées qui peuvent identifier la source si le fichier est publié tel quel. L'outil ne les retire pas. |
| Corpus de référence | Ensemble de fichiers d'origine connue (authentiques, générés, transformés, retouchés, malformés) sur lequel les taux d'erreur de chaque règle sont mesurés. |
| Double compression | Trace d'une image JPEG enregistrée deux fois avec des réglages différents : elle suggère un réenregistrement, sans dire lequel ni pourquoi. |
| dwtDct | Filigrane invisible public posé par Stable Diffusion 1, SDXL et FLUX.1 avec la bibliothèque invisible-watermark ; l'outil le lit. N'importe qui peut le poser, et une retouche légère l'efface. |
| ELA (niveau d'erreur de recompression) | Carte qui montre combien chaque zone d'une image JPEG change quand on la réenregistre. Aide à la lecture, ni preuve ni indice, sous son avertissement d'interprétation. |
| Fiche technique | Document qui décrit une technique : principe, entrées, taux d'erreur mesurés, limites connues. `vk --fiche MODULE` l'affiche. |
| Fichier polyglotte | Fichier reconnu dans plusieurs formats à la fois, par exemple un JPEG suivi d'un PDF ; chaque format est une partie, analysée à part. |
| Filigrane invisible | Marquage caché dans le contenu même (pixels, échantillons, choix des mots), non dans les métadonnées. La plupart ne se lisent qu'avec la clé ou le réseau de neurones de leur fournisseur. |
| Fin logique | Position où s'achève la structure d'un format. Des octets après elle ne sont pas analysés, et le rapport le dit. |
| Garantie de reproductibilité | Deux analyses du même fichier, avec les mêmes versions de l'outil, de Python, du catalogue et des dépendances, sans analyse interrompue, donnent le même rapport, à la date et au nom près. `vk --comparer` le vérifie. |
| Homoglyphe | Lettre d'une écriture qui se confond avec celle d'une autre, comme le « а » cyrillique et le « a » latin. |
| Horodatage, jeton | Attestation, par une autorité d'horodatage choisie par l'utilisateur, qu'un rapport existait à une heure donnée ; le jeton (`.tsr`) est sa réponse signée. Il n'atteste pas que le contenu du rapport est juste. |
| Journal de conservation | Fichier tenu sur demande (`--journal`), une entrée par analyse, refus ou rapport, chaînée à la précédente : une modification s'y détecte sans s'y empêcher. Sans nom de fichier ; non probant. |
| Limite connue | Ce qu'une règle ne sait pas distinguer, ou ce qui la trompe, écrit dans le catalogue et affiché à côté de chaque constat. |
| Liste de confiance (C2PA) | Certificats reconnus pour signer des manifestes C2PA. Un signataire hors de la liste peut avoir signé n'importe quoi : son manifeste ne donne aucune preuve. |
| Manifeste C2PA | Structure signée, dans le fichier, qui déclare son origine et ses transformations. Valide et signé par un signataire reconnu, il établit qui l'a signé et que le contenu n'a pas changé depuis, non que ce qu'il déclare est vrai. |
| Masquage | Les données identifiantes sont absentes de la sortie, remplacées par une mention ; `--reveler CATEGORIE` lève le masquage d'une catégorie, et le rapport l'annonce en tête. |
| Neutralisation | Écriture visible des caractères invisibles ou de contrôle tirés du fichier, par exemple `⟨U+202E⟩`, pour qu'ils ne trompent pas la lecture du rapport. |
| Partie extraite | Contenu trouvé dans une partie, comme une image JPEG d'un PDF ou d'un DOCX, analysé à son tour et numéroté à la suite des parties. |
| Refus | Fichier pour lequel l'outil ne livre aucun résultat, avec un motif : illisible, vide, trop volumineux, format non reconnu ou hors du périmètre, modifié pendant l'analyse. |
| Tables de quantification | Réglages de compression qu'un appareil ou un logiciel écrit dans une image JPEG. Elles se recopient : une image générée peut porter celles d'un appareil photo. |
| Taux de faux positifs | Part des fichiers d'une catégorie du corpus sur lesquels une règle se déclenche à tort, par exemple un indice vers l'origine IA sur des photos authentiques ; publié avec sa borne supérieure à 95 % de confiance. |
| Texte collé | Texte lu sur l'entrée standard (`vk --texte`), sans fichier : il est analysé tel que le terminal l'a transmis. |
| Transformation | Modification banale d'un contenu sans intention d'en changer le sens : recompression, redimensionnement, passage par une messagerie, capture d'écran. Elle efface une partie de ce que l'outil lit. |

## 3. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T103 |

# Glossaire du projet

> Statut : **v1.23** ; v1.0 mergée avec T11, v1.1 avec T12, v1.2 avec T13, v1.3 avec T14, v1.4 avec T15, v1.5 avec T16, v1.6 avec T17, v1.7 avec T18, v1.8 avec T20, v1.9 avec T25, v1.10 avec T30, v1.11 avec T31, v1.12 avec T50, v1.13 avec T51, v1.14 avec T52, v1.15 avec T53, v1.16 avec le complément bureautique de T52, v1.17 avec T80, v1.18 avec le complément de T80, v1.19 avec le complément texte de T53, v1.20 avec T81, v1.21 avec le complément de T81, v1.22 avec T91, v1.23 proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique.
> Source : glossaire du §11 du [cahier des charges](00-cahier-des-charges/cahier-des-charges-v0.1.md), complété selon A-10 de l'[analyse critique](01-analyse/analyse-critique-cdc-v0.1.md) et ADR-0021.

Ce glossaire fixe le vocabulaire de la documentation et du code. Il complète celui du cahier, qui n'est pas modifié (document source) ; quand les deux diffèrent, celui-ci s'applique au projet et l'écart est inscrit au [registre des arbitrages](02-arbitrages/registre-des-arbitrages.md). Le glossaire destiné aux utilisateurs du rapport, tiré de celui-ci en T103, est dans le [guide de l'utilisateur](utilisateur/glossaire.md).

## Termes du modèle de données

| Terme | Définition | Référence |
| --- | --- | --- |
| Observation | Donnée relevée par un module dans le fichier (valeur d'un champ, mesure), sans interprétation. Seul objet du rapport qui porte des valeurs tirées du fichier. | ADR-0058 |
| Constat | Ce qu'une règle du catalogue tire d'une ou plusieurs observations : phrase, données, règle, technique, fondement, catégorie, direction, et niveau pour un indice. | §6, ADR-0058 |
| Règle | Élément versionné du catalogue qui transforme des observations en constat ; elle fixe le gabarit, la catégorie, la direction, le fondement et le niveau du constat. Son identifiant (`R-<MODULE>-<NNN>`, par exemple `R-C2PA-001`) est distinct de celui d'une exigence (F-xx) ; sa version est un entier qui augmente à chaque changement. | A-47, ADR-0084, ADR-0085 |
| Règle du moteur | Règle écrite par des conditions, toutes requises, que le moteur applique aux observations d'un module après lui. | ADR-0084, ADR-0089 |
| Règle du module | Règle sans condition, appliquée par le code de son module, qui la cite par son identifiant ; réservée aux vérifications qu'aucune condition ne sait écrire (C2PA). | ADR-0084, ADR-0090 |
| Condition | Test sur une observation nommée : égale à une valeur, parmi une liste, conforme à un motif RE2, au-delà d'un seuil, ou présente. | ADR-0084, ADR-0089 |
| Catalogue (de règles) | Dossier de fichiers TOML séparé du moteur : un en-tête (format, version, date) et les règles de chaque module. Livré avec l'outil, ou fourni par l'utilisateur, qui le remplace alors en entier. | F-26, ADR-0029, ADR-0086, ADR-0088 |
| Empreinte du catalogue | SHA-256 de la liste `sha256sum` de ses fichiers, triée par chemin ; inscrite au rapport, au registre et à la release. | ADR-0088 |
| Registre des versions du catalogue | `docs/catalogue/versions.toml` : version, date et empreinte de chaque version, dans l'ordre ; une entrée ne change plus une fois sur `detector`. | NF-07, ADR-0085 |
| Technique hors V1 | Technique que cette version de l'outil ne livre pas ; inscrite à la couverture, sans version, non menée (`hors_v1`) sur les parties de ses formats. | ADR-0012, ADR-0087 |
| Gabarit | Identifiant de la phrase d'un constat, fixé par sa règle. Le texte de la phrase est dans la règle (`phrase.fr`) ; ses emplacements `{nom}` sont remplacés par la valeur des observations au moment de l'export. | ADR-0020, ADR-0091 |
| Fondement | Ce sur quoi repose un constat : vérification cryptographique, vérification déterministe, déclaration du fichier, ou mesure. | ES-20, ADR-0058 |
| Preuve | Fait établi par une vérification cryptographique ou déterministe, accompagné de l'énoncé exact de ce qu'il établit. Remplace la définition du cahier. | ADR-0021 |
| Indice | Constat compatible avec une hypothèse, sans l'établir ; il pointe toujours vers une hypothèse et porte un niveau. | §11 du cahier, ADR-0018 |
| Information neutre | Constat sans valeur probante (absence de métadonnées, champ standard) ; il ne pointe vers aucune hypothèse. | F-14, F-80 |
| Direction | Hypothèse vers laquelle pointe un constat : origine IA, retouche, transformation, authenticité, ou rien de particulier. | F-81, ADR-0055 |
| Transformation | Modification banale d'un contenu sans intention d'en changer le sens : recompression, redimensionnement, passage par une messagerie, capture d'écran. | ADR-0022, ADR-0055 |
| Niveau | Faible, modéré ou fort : propriété fixe d'une règle d'indice, attribuée d'après son taux de faux positifs mesuré. | ADR-0018 |
| Règle non évaluée | Règle dont le taux de faux positifs n'est pas encore mesuré ; son niveau est « faible ». | ADR-0018 |
| Analyse non menée | Analyse qui aurait pu s'appliquer au fichier et ne l'a pas été, avec sa raison prise dans une liste fermée. | F-82, ADR-0056 |
| Analyse interrompue | Analyse dont au moins une partie n'a pas abouti pour une raison qui dépend de la machine (délai, limite, arrêt, message invalide) ; hors garantie de reproductibilité. | ADR-0023, ADR-0056 |
| Couverture | Techniques appliquées ou non au fichier, avec leur état, et marquages recherchés ou non : borne la portée d'un résultat négatif. | F-25, ADR-0059, ADR-0178 |
| Technique, module | Une technique d'analyse est livrée sous la forme d'un module, sous-paquet de `modules/` avec son manifeste. Les deux mots désignent la même unité dans le modèle. | ADR-0042 |
| Localisation | Endroit du fichier où se trouve ce qui a été observé : chemin dans la structure, plage d'octets, page, zone d'image, intervalle de temps. | A-46 |
| Donnée identifiante | Donnée qui peut désigner une source : métadonnée nominative, numéro de série, coordonnées GPS, lieu nommé, texte libre, nom du fichier, empreinte. Masquée par défaut. | ES-13, ADR-0057, ADR-0159 |
| Texte libre | Texte écrit par une personne sans forme fixée : titre, légende, description, commentaire, mots-clés, propriété personnalisée. Donnée identifiante. | ADR-0159, ADR-0160 |
| Contrôle avant publication | Rubrique du rapport qui nomme, sans leur valeur, les données des métadonnées qui peuvent identifier la source si le fichier est publié tel quel ; l'outil ne les retire pas. | F-90, ADR-0014, ADR-0158 |
| Masquage, levée du masquage | Une donnée identifiante masquée est absente de la sortie (terminal, HTML, JSON), remplacée par une mention ; la levée nomme une catégorie à la fois (`--reveler`) et s'annonce en tête du rapport. | ES-13, ADR-0093, ADR-0095 |
| Export | Rapport écrit pour être lu ou transmis : HTML autonome ou JSON conforme au schéma du rapport ; masqué par défaut. Le rapport du modèle, complet, n'est pas un export. | F-83, ADR-0025, ADR-0095 |
| Alerte (du rapport) | Ce qui change la portée de tout le rapport, annoncé avant l'avertissement : masquage levé, catalogue fourni par l'utilisateur, isolation réduite, analyse interrompue. | ADR-0098 |
| Neutralisation | Écriture visible (`⟨U+XXXX⟩`, ou échappement `\uXXXX` en JSON) des caractères de contrôle, de mise en forme et des séparateurs de ligne, au moment d'écrire une sortie. | ES-12, ADR-0096 |
| Format réel | Format identifié par le contenu du fichier, non par son extension : celui de la partie 1. | F-02, ADR-0070 |
| Partie (d'un fichier) | Format reconnu dans le fichier et plage d'octets qu'il occupe, du début à sa fin logique. Un fichier en a une ou plusieurs ; chaque partie du périmètre est analysée. | ADR-0071 |
| Partie extraite | Contenu qu'un module a trouvé dans une partie (image JPEG d'un PDF, image d'un DOCX ou d'un ODT), reconnu par l'identification et analysé par les modules de son format comme une partie ; numérotée à la suite des parties, avec son origine : partie qui la contient, module, page, entrée ou objet. | F-63, ADR-0224 |
| Partie extraite décompressée | Partie extraite tirée de données compressées (entrée deflate d'un DOCX) : analysée dans son contenu décompressé, gardé en mémoire ; sa plage est celle des données compressées, et les positions de ses résultats se lisent dans le contenu. | ADR-0254 |
| Type déclaré (d'une entrée) | Type que le document donne à une entrée de son archive : types de contenu d'un DOCX (`[Content_Types].xml`), manifeste d'un ODT ; vérifié par l'identification avant toute analyse. | ADR-0253 |
| Vignette (d'un document) | Image de la première page que le logiciel range dans l'archive (`docProps/thumbnail.*` d'un DOCX, `Thumbnails/thumbnail.png` d'un ODT) ; comptée, non analysée. | ADR-0253 |
| Fichier polyglotte | Fichier reconnu dans plusieurs formats à la fois : un JPEG suivi d'une archive ZIP, un PDF caché dans un JPEG. | A-31, ES-07 |
| Fin logique | Position où s'achève la structure d'un format (EOI d'un JPEG, IEND d'un PNG, dernier `%%EOF` d'un PDF). Elle est établie, non établie (structure non parcourue ou de taille inconnue) ou tronquée (structure interrompue). | ES-07, ADR-0070 |
| Octets non reconnus | Plages du fichier qu'aucune partie ne couvre, dont les données après la fin logique ; déclarées non menées (`format_partiel`). | ES-07, ADR-0072 |
| Format du périmètre, hors périmètre | Les formats du §3 du cahier sont analysés ; d'autres sont reconnus pour être nommés, jamais analysés. Un fichier sans format du périmètre est refusé. | F-04, ADR-0070 |
| Concordance de l'extension | L'extension du nom est l'une de celles du format réel ; sinon, elle est discordante (F-03). | ADR-0072 |
| Texte collé | Texte lu sur l'entrée standard (`vk --texte`) ou passé à `analyser_texte`, sans fichier : une seule partie `texte`, ni nom ni extension, empreinte de ses octets en UTF-8 ; `saisie` vaut `texte_colle`. | A-29, ADR-0233 |
| Caractère invisible | Caractère qui ne s'affiche pas, ou pas comme un caractère : contrôle, marque ou forçage bidirectionnel, étiquette, sélecteur de variante, caractère sans chasse, espace inhabituelle, caractère à usage privé ; rangé dans l'une de ces sept familles d'après les tables Unicode 18.0 du projet. | F-73, ADR-0234 |
| Emploi ordinaire, inhabituel | Un caractère invisible est ordinaire quand son usage se reconnaît à ses voisins (liant d'un émoji composé, antiliant du persan, insécable du français, marque d'ordre en tête) ; inhabituel sinon. Seuls les inhabituels font un constat. | ADR-0234 |
| Étiquette (Unicode) | Caractère U+E0000 à U+E007F, invisible ; de U+E0020 à U+E007E, chacune porte un caractère ASCII : une suite d'étiquettes écrit un texte caché. Ordinaire dans un drapeau de subdivision. | ADR-0234 |
| Sélecteur de variante | Caractère invisible (U+FE00 à U+FE0F, U+E0100 à U+E01EF) qui choisit la forme du caractère qui le précède ; une suite de sélecteurs peut écrire des octets, comme l'enveloppe d'un manifeste C2PA. | ADR-0234, ADR-0236 |
| Homoglyphe, mot mêlé | Lettre d'une écriture qui se confond avec une lettre d'une autre (même squelette, UTS #39) ; un mot mêlé a, dans son écriture dominante, une telle lettre d'une autre écriture. | F-73, ADR-0235 |
| Lettre de compatibilité | Lettre ou chiffre qui n'est qu'une variante d'affichage d'un autre (gras mathématique, pleine chasse) : décomposition de compatibilité `<font>` ou `<wide>`. | ADR-0235 |
| Texte supprimé | Texte d'une suppression suivie d'un DOCX ou d'un ODT : il reste dans le fichier sans s'afficher dans la version finale ; analysé, ses positions le disent. | ADR-0240 |
| Texte masqué | Texte d'un DOCX ou d'un ODT que sa mise en forme cache (`w:vanish`, `text:display="none"`) ; analysé, compté, signalé par une information neutre. | ADR-0242 |
| Couche texte native | Texte qu'un PDF montre par ses polices, codes traduits en caractères par `/ToUnicode` ou par le nom de leur glyphe ; une page sans couche texte native (image seule) n'est pas lue, la lecture des documents numérisés étant exclue (raison `document_numerise`). | F-63, ADR-0017, ADR-0246, ADR-0247 |
| Texte invisible | Texte d'un PDF écrit dans un mode de rendu qui ne peint rien (3 ou 7) : couche d'un logiciel de reconnaissance de caractères, ou texte caché aux lecteurs ; analysé, compté, signalé par une information neutre. | ADR-0245 |
| Texte de remplacement | Texte qu'un contenu marqué d'un PDF donne à la place de ses glyphes (`/ActualText`) : celui que copient les lecteurs, lu par `caracteres`. | ADR-0246 |
| Historique d'édition | Ce qu'un document bureautique garde de la façon dont il a été écrit : temps d'édition, nombre d'enregistrements, sessions d'édition, modifications suivies, commentaires. Une valeur absente ou nulle reste une information neutre. | F-71, ADR-0249 |
| Session d'édition, identifiant de session (rsid) | Période d'édition d'un document, d'un enregistrement au suivant. Word et LibreOffice lui donnent un identifiant (« rsid ») et en marquent le texte écrit pendant elle ; un texte écrit d'une traite ou collé en une fois n'en porte qu'un. | ADR-0249 |
| Marque de révision | Élément d'un DOCX qui enregistre une modification suivie (insertion, suppression, déplacement, changement de mise en forme), avec son auteur et sa date ; une même modification peut en faire plusieurs. Dans un ODT, une région de modification. | ADR-0249, ADR-0250 |
| Enveloppe C2PATXT | Manifeste C2PA écrit dans un texte : en-tête `C2PATXT`, version, longueur et boîte JUMBF, en sélecteurs de variante après U+FEFF (C2PA 2.3, annexe A.7) ; trouvée et décrite par l'outil, non vérifiée. | ADR-0236 |

## Termes de l'architecture

| Terme | Définition | Référence |
| --- | --- | --- |
| Processus principal (P1) | Processus qui reçoit la commande, ouvre le fichier sans l'interpréter, valide les messages et produit le rapport. | ADR-0036 |
| Processus de travail (P2) | Processus restreint, un par fichier, qui lit et analyse le fichier. | ADR-0028, ADR-0036 |
| Exécution isolée | Analyse menée dans un processus de travail auquel le système retire réseau, écriture et lancement de programmes. | NF-01, ADR-0028 |
| Isolation réduite | État d'un processus de travail auquel manque au moins une restriction ; le rapport liste lesquelles. Sous Windows, elle l'est toujours (réseau, lecture, vidages). | ADR-0035, ADR-0059, ADR-0081 |
| Limite comptée | Limite que le moteur compte (octets décompressés, objets, dimensions, imbrication, taille et nombre des résultats) : un fichier la dépasse ou non sur toutes les machines. Dépassée, elle rend le module non mené (`limite_depassee`) sans sortir l'analyse de la garantie de reproductibilité. | ADR-0076, ADR-0078, ADR-0121 |
| Limite du système | Garde-fou posé par le système ou le processus principal : mémoire, temps. Dépassée, elle interrompt l'analyse (`memoire_depassee`, `delai_depasse`), hors garantie. | ADR-0076, ADR-0077 |
| Budget (d'un module) | Ensemble des limites comptées d'un module sur une partie, tenu par son contexte. | ADR-0078 |
| Arrêt brutal | Fin de l'outil sans rapport, par exception non traitée ou plantage ; NF-03 l'interdit : un échec donne un rapport partiel. | NF-03 |
| Manifeste (C2PA) | Structure signée, intégrée au fichier ou désignée par une adresse (manifeste distant), qui déclare son origine et ses transformations ; le manifeste actif est le dernier, celui que vérifient les règles. | §11 du cahier, ADR-0169, ADR-0170 |
| Liste de confiance (C2PA) | Ancres de certificats reconnues pour signer des manifestes (signataires) ou des horodatages (autorités d'horodatage) ; un signataire hors liste peut avoir signé n'importe quoi. Livrée : C2PA Trust List et C2PA TSA Trust List ; version, date et empreinte au rapport. | ADR-0021, ADR-0165, ADR-0171 |
| Marquage | Signal lisible par machine, posé exprès pour dire l'origine d'un contenu : manifeste C2PA, déclaration IPTC, filigrane invisible. Le catalogue inscrit ceux que l'outil recherche, et ceux qu'il ne recherche pas avec leur raison ; une signature de générateur dans les métadonnées n'en est pas un. | F-24, F-25, ADR-0175 à ADR-0177 |
| Filigrane invisible | Marquage caché dans le contenu même (pixels, échantillons, choix des mots), non dans les métadonnées ; sa lecture est en général un test statistique, souvent par un réseau de neurones ou avec la clé du fournisseur. | F-24, A-03, ADR-0174 |
| Signataire reconnu | Certificat dont la chaîne mène à une ancre de la liste de confiance employée : état « valide » d'un manifeste. | ADR-0169 |
| Manifeste (module) | Fichier TOML qui décrit un module sans exécuter son code : identifiant, version, formats, exigences, règles, fiche technique, directions permises, modules requis, bibliothèques qui lisent le fichier. | ADR-0042, ADR-0064, ADR-0120 |
| Fiche technique | Document qui décrit une technique : question, principe, entrées, observations, hypothèses distinguées, taux d'erreur, limites ; une par module, dans `docs/techniques/`. | NF-09, ADR-0022 |
| Famille de métadonnées | Ensemble de métadonnées d'une même norme, lu par un module : EXIF (structure TIFF), XMP (RDF en XML), IPTC-IIM (ressource Photoshop d'un JPEG), blocs texte PNG. | F-10, ADR-0114 |
| Lecteur de structure | Code du projet qui parcourt un conteneur ou une structure (segments JPEG, blocs PNG et WebP, boîtes HEIC, répertoires TIFF, XML) sans rien décoder de l'image, pour le compte d'un module. | ADR-0043, ADR-0114 |
| Contexte (d'un module) | Objet remis à un module par le moteur : lecture de la partie analysée par position, réception des observations, constats et analyses non menées. | ADR-0061, ADR-0071 |
| Module actif, désactivé | Un module actif est exécuté ; un module désactivé par l'utilisateur, ou qui en requiert un désactivé, ne l'est pas et figure au rapport comme non mené. | ADR-0063 |
| Module applicable | Module actif dont les formats comprennent le format de la partie analysée ; sinon, il est « non applicable » pour cette partie dans la couverture. | ADR-0059, ADR-0062, ADR-0071 |
| Analyse (résultat) | Ce que l'interface publique rend pour un fichier avant le rapport complet : identification, isolation, couverture, observations, constats, analyses non menées. | ADR-0073 |
| Refus | Fichier pour lequel l'outil ne livre aucun résultat, avec un motif explicite : illisible, non régulier, vide, format inconnu ou hors périmètre, fichier modifié pendant l'analyse, arrêt avant l'identification, hors limites (plus de 1 Gio). | F-04, ES-08, ADR-0075, ADR-0077 |
| Garde | Vérification qui empêche un analyseur de s'exécuter hors d'un processus de travail verrouillé. | ES-17, ADR-0061 |
| Ingrédient (C2PA) | Fichier source déclaré par un manifeste C2PA comme entrant dans la composition du contenu. | A-10, ADR-0169 |
| DigitalSourceType | Champ IPTC qui déclare la nature de la source d'un contenu, dont `trainedAlgorithmicMedia` (généré par IA). | F-11, T22 |
| Signature | Réservé au sens cryptographique : signature d'un manifeste C2PA, signature électronique d'un PDF. | A-10 |
| Empreinte d'outil | Trace laissée par un outil de génération (paramètres, nom du logiciel) ; le cahier dit « signature » (F-12). | A-10 |
| Empreinte (du fichier) | SHA-256 du fichier entier ; donnée identifiante. | ADR-0031, ADR-0040 |
| Journal de conservation | Fichier tenu sur `--journal`, une entrée par soumission, refus, export ou rapport lu, chaînée à la précédente par son empreinte : une modification s'y détecte sans s'y empêcher ; non probant, sans nom de fichier. | ADR-0030, ADR-0260, ADR-0261 |
| Horodatage (RFC 3161), jeton | Attestation, par une autorité d'horodatage, qu'une empreinte existait à une heure donnée ; le jeton (`.tsr`) est la réponse signée de l'autorité, vérifiable par `openssl ts -verify`. | ADR-0262, ADR-0263 |
| Mentions d'usage et d'avertissement | Texte qui dit à l'utilisateur ce que vaut un rapport, ce qui se fabrique, l'usage à en faire et ce qui lui revient (données personnelles, sécurité, responsabilité) ; affiché par `vk --mentions`, résumé par l'avertissement du rapport. | Livrable 6, ADR-0287, ADR-0288 |
| Non certifiée (date) | Donnée par l'horloge du poste, que son utilisateur peut régler : la date de l'analyse et celles du journal. | ES-16, ADR-0263 |

## Termes de l'évaluation

| Terme | Définition | Référence |
| --- | --- | --- |
| Corpus | Ensemble versionné de fichiers dont on connaît l'origine réelle, décrit par un manifeste (catégorie, partie, groupe, provenance, empreinte). | §8 du cahier, ES-22, ADR-0103 |
| Partie (du corpus) | Calibrage, qui sert à régler les seuils, ou évaluation, sur laquelle seule sont mesurés les taux publiés. | ADR-0016 |
| Groupe (du corpus) | Fichiers qui dérivent d'un même original ; tous dans la même partie. | A-12, ADR-0103 |
| Faux positif | Constat dirigé vers l'origine IA ou la retouche sur un fichier authentique ; pour une règle d'authenticité, son constat sur un fichier généré ou retouché. | ADR-0104 |
| Faux négatif | Fichier généré ou retouché sans constat dirigé vers son origine réelle. | ADR-0104 |
| Non analysable | Fichier sur lequel une technique concernée n'a pas été menée : refus, erreur, limite, partie tronquée. | §8 du cahier, ADR-0104 |
| Taux par fichier | Part des fichiers authentiques dont le rapport porte une preuve, ou un indice modéré ou fort, dirigé vers l'origine IA ou la retouche. | ADR-0018, ADR-0104 |
| Intervalle de Wilson | Intervalle de confiance d'un taux, publié à 95 % ; sa borne supérieure fixe le niveau permis d'une règle. | A-54, ADR-0101 |
| Niveau permis | Niveau le plus élevé que permet l'évaluation d'une règle : « fort » jusqu'à 1 %, « modéré » jusqu'à 5 % de borne supérieure. | ADR-0101, ADR-0107 |
| Écart (d'évaluation) | Ce qui fait échouer une évaluation : arrêt brutal, deux analyses différentes d'un même fichier, niveau non permis par la mesure, preuve fautive, cible par fichier non atteinte ou non mesurable. | ADR-0104, ADR-0113 |
| Garantie de reproductibilité | Conditions dans lesquelles deux analyses du même fichier doivent donner le même rapport, à la date et au nom près : même empreinte, même extension, mêmes versions de l'outil, de l'interpréteur, du catalogue et des dépendances, aucune analyse interrompue. | NF-06, ADR-0023, ADR-0108, ADR-0111 |
| Écart (de comparaison) | Champ qui diffère entre deux rapports, désigné par son chemin ; de condition (hors garantie), d'environnement (isolation) ou de résultat. | ADR-0112 |
| Défaut de reproductibilité | Écart de résultat entre deux rapports dans les conditions de la garantie. | ADR-0112 |
| Matrice de vérification | Tableau qui relie chaque exigence à son état, à ses méthodes de vérification et à leur résultat. | ADR-0024, ADR-0102 |
| Version d'un PDF | Début du fichier jusqu'à la marque `%%EOF` d'une section de la chaîne des références croisées : la première écriture, puis une par mise à jour incrémentale ; la linéarisation n'en fait qu'une. | F-60, ADR-0207 |
| Ajout permis | Changement d'une version d'un PDF que la norme prévoit sans changer le contenu affiché : signature, remplissage de formulaire, annotation, métadonnées ; tout autre objet changé est « non reconnu ». | F-60, ADR-0208 |
| Boîte d'un texte | Rectangle qu'occupe un texte posé sur une page d'un PDF, dans l'espace de la page : de son point de départ à la somme des avancées de ses glyphes, de la descente à la montée de sa police. | F-61, ADR-0215 |
| Texte superposé | Texte posé sur un texte différent déjà posé, dont les boîtes se recouvrent au moins pour moitié de la plus petite. | F-61, ADR-0214 |
| Cache | Rectangle plein et opaque peint sur un texte déjà posé, qu'il recouvre au moins pour moitié : le texte reste dans le fichier, invisible à l'affichage. | F-61, ADR-0214 |
| Incorporation d'une police | Façon dont un PDF porte une police : programme incorporé ou non, de quel type, en sous-ensemble (préfixe `ABCDEF+`) ou entier. | F-61, ADR-0216 |
| Élément actif (PDF) | Ce qu'un lecteur de PDF exécuterait ou ouvrirait : action (script, lancement d'un programme, ouverture d'un autre fichier, envoi d'un formulaire, adresse), formulaire XFA, fichier incorporé. L'outil le signale, jamais ne l'exécute. | F-62, ADR-0220 |
| Déclencheur (d'une action PDF) | Ce qui fait exécuter une action par un lecteur : ouverture du document, événement du document (fermeture, enregistrement, impression), affichage d'une page, calcul ou mise en forme d'un champ, geste de l'utilisateur. Les quatre premiers sont automatiques. | F-62, ADR-0220 |
| Élément actif (DOCX, ODT) | Ce qu'un traitement de texte exécuterait, activerait ou irait chercher hors du document : macros (projet VBA, bibliothèque Basic, scripts), événement lié à une macro, objet incorporé (OLE, ActiveX, document), ressource hors de l'archive (modèle, image, cadre, section, lien). L'outil le signale, jamais ne l'exécute ni ne le suit. | F-62, ADR-0229, ADR-0230 |
| Relation (d'un paquet OPC) | Lien qu'une partie d'un DOCX déclare vers une autre partie de l'archive, ou vers une cible hors de l'archive (`TargetMode="External"`), avec un type qui dit son rôle (ECMA-376, partie 2, §9). | ADR-0139, ADR-0229 |
| Filtre (d'un flux PDF) | Compression ou codage des données d'un flux (ISO 32000-2, §7.4) : `FlateDecode` pour des pixels compressés, `DCTDecode` pour un JPEG écrit tel quel, `JPXDecode` pour un JPEG 2000. Seule une image au seul filtre `DCTDecode` est analysée par les modules d'image. | F-63, ADR-0225 |

## Historique

| Date | Version | Modification | Origine |
| --- | --- | --- | --- |
| 2026-10-26 | 1.0 | Création | T11 |
| 2026-10-26 | 1.1 | Manifeste (module) précisé ; contexte, module actif ou désactivé, module applicable, garde ajoutés | T12 |
| 2026-10-27 | 1.2 | Format réel, partie, fichier polyglotte, fin logique, octets non reconnus, formats du périmètre, concordance de l'extension, analyse, refus ajoutés ; contexte et module applicable précisés | T13 |
| 2026-10-27 | 1.3 | Limite comptée, limite du système, budget ajoutés ; isolation réduite et refus précisés | T14 |
| 2026-10-27 | 1.4 | Règle précisée ; règle du moteur, règle du module, condition, catalogue, empreinte du catalogue, registre des versions, technique hors V1 ajoutés | T15 |
| 2026-10-28 | 1.5 | Gabarit précisé ; masquage, export, alerte, neutralisation ajoutés | T16 |
| 2026-10-28 | 1.6 | Termes de l'évaluation ajoutés | T17 |
| 2026-10-28 | 1.7 | Garantie de reproductibilité, écart de comparaison, défaut de reproductibilité ajoutés ; écart d'évaluation précisé | T18 |
| 2026-10-28 | 1.8 | Fiche technique, famille de métadonnées, lecteur de structure ; limite comptée et manifeste complétés | T20 |
| 2026-11-14 | 1.9 | Texte libre, contrôle avant publication ajoutés ; donnée identifiante complétée | T25 |
| 2026-11-14 | 1.10 | Liste de confiance, signataire reconnu ajoutés ; manifeste C2PA et ingrédient complétés | T30 |
| 2026-11-14 | 1.11 | Marquage, filigrane invisible ajoutés ; couverture complétée | T31 |
| 2026-11-16 | 1.12 | Version d'un PDF, ajout permis ajoutés ; statut corrigé, il annonçait encore la v1.10 | T50 |
| 2026-11-17 | 1.13 | Boîte d'un texte, texte superposé, cache, incorporation d'une police ajoutés | T51 |
| 2026-11-17 | 1.14 | Élément actif (PDF), déclencheur d'une action PDF ajoutés | T52 |
| 2026-11-17 | 1.15 | Partie extraite, filtre d'un flux PDF ajoutés | T53 |
| 2026-11-17 | 1.16 | Élément actif (DOCX, ODT), relation d'un paquet OPC ajoutés ; statut corrigé, il annonçait encore la v1.12 | T52 (complément bureautique) |
| 2026-11-17 | 1.17 | Texte collé, caractère invisible, emploi ordinaire ou inhabituel, étiquette, sélecteur de variante, homoglyphe et mot mêlé, lettre de compatibilité, enveloppe C2PATXT ajoutés | T80 |
| 2026-11-18 | 1.18 | Texte supprimé, texte masqué ajoutés | T80 (complément bureautique) |
| 2026-11-19 | 1.19 | Couche texte native, texte invisible, texte de remplacement ajoutés | T53 (complément texte) |
| 2026-11-23 | 1.20 | Historique d'édition, session d'édition, identifiant de session (rsid), marque de révision ajoutés | T81 |
| 2026-11-23 | 1.21 | Partie extraite étendue au DOCX et à l'ODT ; partie extraite décompressée, type déclaré, vignette ajoutés | T81 (complément) |
| 2026-11-25 | 1.22 | Journal de conservation, horodatage et jeton, date non certifiée ajoutés | T91 |
| 2026-11-30 | 1.23 | Mentions d'usage et d'avertissement ajoutées ; renvoi au glossaire utilisateur ; statut corrigé, il annonçait encore la v1.22 proposée | T103 |

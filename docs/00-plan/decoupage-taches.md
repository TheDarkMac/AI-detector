# Découpage du travail en tâches

> Statut : **v0.50** ; v0.4 validée par TheDarkMac le 2026-10-26 (lancement de T00), v0.5 mergée avec T01, v0.6 avec T02, v0.7 avec T03, v0.8 avec T04, v0.9 avec T10, v0.10 avec T11, v0.11 avec T12, v0.12 avec T13, v0.13 avec T14, v0.14 avec T15, v0.15 avec T16, v0.16 avec T17, v0.17 avec T18, v0.18 avec T20, v0.19 avec T21, v0.20 avec le complément audio et vidéo de T21, v0.21 avec le complément bureautique de T21, v0.22 avec T22, v0.23 avec T23, v0.24 avec T24, v0.25 avec T25, v0.26 avec T30, v0.27 avec T31, v0.28 avec T40, v0.29 avec T41, v0.30 avec T42, v0.31 avec le complément de T40, v0.32 avec T32, v0.33 avec T50, v0.34 avec T51, v0.35 avec T52, v0.36 avec T53, v0.37 avec le complément bureautique de T52, v0.38 avec T80, v0.39 avec le complément de T80, v0.40 avec le complément texte de T53, v0.41 avec T81, v0.42 avec le complément de T81, v0.43 avec T90, v0.44 avec T91, v0.45 avec T92, v0.46 avec T95, v0.47 avec T100, v0.48 avec T101, v0.49 avec T102, v0.50 avec T103, v0.51 proposée dans la PR de T105. Document vivant : toute modification est inscrite au §6.
> Source : [`cahier-des-charges-v0.1.md`](../00-cahier-des-charges/cahier-des-charges-v0.1.md) (v0.1, 24 oct. 2026).
> Date de rédaction : 2026-10-26.

## 1. Principe du découpage

- Une **tâche = une branche = une PR** vers `detector`. Aucune tâche ne mélange deux sujets.
- Chaque tâche cite les **exigences** du cahier qu'elle couvre (F-xx, NF-xx) : c'est la base de la matrice de traçabilité exigée en section 8.
- Une technique d'analyse n'est « terminée » que si elle a : son code, ses tests, sa **fiche technique** (NF-09 : principe, entrées, sorties, limites, taux d'erreur) et ses règles dans le catalogue.
- **Les fichiers `CLAUDE.md` (à tout niveau de l'arborescence, y compris `CLAUDE.local.md`) et le dossier `.claude/` ne sont jamais commités.** Raison : toute règle, décision et étape est déjà documentée dans `docs/` ; ces fichiers ne serviraient qu'à l'outil d'assistance et feraient doublon avec la documentation, qui reste la seule source de référence. La règle est appliquée par `.git/info/exclude` dès T00, et vérifiée avant chaque commit.
  - Pourquoi `.git/info/exclude` et non `.gitignore` : choix de TheDarkMac ; l'exclusion reste propre au dépôt local et n'est pas versionnée. Détail des options dans [ADR-0002](../decisions/ADR-0002-exclusion-fichiers-assistant.md) (correction : ERR-0002).
  - Garde-fou : le job CI `fichiers-interdits` refuse toute PR qui contiendrait ces fichiers (ADR-0006).
  - Conséquence : ce fichier n'est ni versionné ni cloné. Chaque poste de travail doit le configurer lui-même ; la procédure est décrite dans `CONTRIBUTING.md` (T00).
- L'ordre suit trois contraintes du cahier :
  1. **NF-15** impose le modèle de menace *avant* tout choix d'architecture.
  2. Les points ouverts (section 10) doivent être tranchés avant le code qu'ils conditionnent.
  3. Le socle (modèle de constat, rapport, catalogue, sécurité) précède toute technique, sinon chaque module réinventerait sa sortie.

## 2. Vue d'ensemble des phases

| Phase | Contenu | Dépend de |
| --- | --- | --- |
| P0 — Cadrage | Dépôt, conventions, arbitrages, modèle de menace, architecture | — |
| P1 — Socle | Squelette, modèle de données, moteur de modules, identification, sécurité, catalogue, rapport, banc d'évaluation | P0 |
| P2 — Métadonnées | Extraction tous formats, règles IA, incohérences, contrôle avant publication | P1 |
| P3 — Provenance | C2PA, filigranes publics | P1 |
| P4 — Image (signal) | Quantification JPEG, double compression, ELA, bruit, CFA, PRNU | P1, P2 |
| P5 — PDF | Révisions, objets, éléments actifs, extraction, comparaison | P1, P2, (P4 pour les images extraites) |
| P6 — Audio | Spectrogramme, silences, ENF, réencodages | P1 |
| P7 — Vidéo | Structure, images clés, piste son, ruptures | P4, P6 |
| P8 — Texte | Stylométrie, historique d'édition, références, caractères invisibles | P1, P2 |
| P9 — Restitution avancée | Visualisations, interface, journal de conservation, comparaison d'exemplaires | P1 + modules concernés |
| P10 — Qualité & livrables | Corpus, évaluation, équipe rouge, documentation utilisateur, mentions | Toutes |

Le périmètre de la V1 et l'ordre des tâches sont fixés par [ADR-0012](../decisions/ADR-0012-perimetre-v1.md) : voir §4. Les phases P6 et P7 n'ont aucune tâche en V1.

## 3. Détail des tâches

### P0 — Cadrage (aucun code applicatif)

| ID | Tâche | Exigences | Livrable |
| --- | --- | --- | --- |
| T00 | Initialisation du dépôt : `main`, `detector`, protection de `detector`, conventions (branches, commits, PR), exclusion locale de `CLAUDE.md` et `.claude/` via `.git/info/exclude` (voir §1), arborescence de la documentation, gabarits ADR / journal / erratum | Méthode de travail | `CONTRIBUTING.md` (dont procédure d'exclusion), `docs/` structuré, protection active |
| T01 | Analyse critique du cahier : ambiguïtés, incohérences, dépendances cachées (voir §5) | Toutes | `docs/01-analyse/` |
| T02 | Arbitrage des points ouverts (section 10) : un ADR par décision, avec options écartées et raisons | Section 10 | `docs/decisions/ADR-xxxx`, `docs/02-arbitrages/` |
| T03 | Modèle de menace : adversaires, biens à protéger, surfaces d'attaque (fichiers hostiles, requêtes sortantes, fuite de sources) | NF-15, NF-01, NF-16, NF-18 | Livrable 7 : [`modele-de-menace/`](../modele-de-menace/modele-de-menace.md) |
| T04 | Architecture et choix techniques (langage, bibliothèques, format du catalogue, mécanismes d'isolation par système, ADR-0028), canal de distribution (ADR-0029), justifiés par T02 et T03 ; réalise les exigences de sécurité ES-xx qui lui sont rattachées | NF-10, NF-01, NF-06 | [`architecture/`](../architecture/architecture.md), ADR-0034 à ADR-0044 |

### P1 — Socle

| ID | Tâche | Exigences |
| --- | --- | --- |
| T10 | Squelette du projet Python (ADR-0034), outillage (formatage, analyse statique, tests), uv et verrou à empreintes (ADR-0037), intégration continue sur Linux, macOS et Windows (ADR-0035), workflow de publication PyPI avec attestations (ADR-0041), examen des dépendances transitives et disponibilité des paquets binaires (ADR-0039, ADR-0043) ; nom du projet (ADR-0045) ; outillage, CI et surveillance des failles (ADR-0046 à ADR-0052) | NF-09 (outillage), ES-18 |
| T11 | Modèle de données : **Constat** (phrase, donnée observée, règle, catégorie, direction), **Rapport**, analyse non menée, couverture ; schémas des messages et du rapport ; glossaire du projet (ADR-0021) ; livrable : [`modele-de-donnees/`](../modele-de-donnees/modele-de-donnees.md), ADR-0054 à ADR-0059 | F-80, F-81, F-82, §6, ES-04, ES-20 |
| T12 | Moteur de modules : découverte et manifestes (ADR-0042), activation/désactivation, isolation des erreurs par module ; lancement du processus de travail et protocole (ADR-0036) ; décisions : ADR-0060 à ADR-0065 | Modularité, NF-10, NF-03 |
| T13 | Soumission et identification : format réel par signature binaire, discordance d'extension, refus hors périmètre, empreinte SHA-256 (ADR-0040) vérifiée en fin d'analyse, fichiers polyglottes signalés (ES-07, ES-08) ; plusieurs fichiers par commande, analysés indépendamment (ADR-0015) ; format réel transmis par le processus de travail, option de désactivation des modules (ADR-0063) ; décisions : ADR-0070 à ADR-0075 (chaque format d'un polyglotte analysé, texte collé reporté à T80) | F-01 à F-05 |
| T14 | Sécurité d'exécution : limites taille/temps/mémoire, bombes de décompression, processus restreint par fichier (ADR-0028), mécanismes par système (ADR-0035) dont le Job Object sous Windows, lanceur de l'environnement virtuel compris (ADR-0065), valeurs des limites et du délai provisoires de T12, aucune trace sur le poste (ES-15), fuzzing des analyseurs (ES-19) dont l'identification (ADR-0070), rapport partiel en cas d'échec, refus « hors limites » (F-04, ADR-0075) ; décisions : ADR-0076 à ADR-0083 (budget mixte, limites fixes, fuzzing par Hypothesis) | NF-01, NF-02, NF-03, NF-08, F-04 |
| T15 | Catalogue de règles versionné et daté, séparé du moteur, avec schéma de validation, livré avec l'outil, version et empreinte au rapport (ADR-0029) ; fichiers TOML et JSON Schema (ADR-0038), expressions RE2 (ADR-0039) ; règles citées par les manifestes, techniques hors V1 par format (ADR-0059, ADR-0064) ; décisions : ADR-0084 à ADR-0090 (conditions fermées, version propre et registre, catalogue utilisateur en remplacement, techniques hors V1 dans l'outil) ; guide : [`docs/catalogue/`](../catalogue/README.md) | F-26, NF-06, NF-07, ES-09 |
| T16 | Génération du rapport : résumé sans verdict (ADR-0018), rubriques §6, exports HTML autonome et JSON avec schéma (ADR-0025), masquage par défaut des données identifiantes, empreinte comprise (ADR-0031), protection du HTML contre l'injection (ES-12), avertissement ; décisions : ADR-0091 à ADR-0098 (phrases dans les règles, `--rapport DOSSIER`, `--reveler CATEGORIE`, HTML par la bibliothèque standard) | F-83, §6, NF-11, NF-12, NF-14, NF-18 |
| T17 | Banc d'évaluation : corpus séparé calibrage / évaluation (ADR-0016), calcul FP / FN / non analysables par technique et catégorie, taux de FP par fichier et bornes des niveaux d'indice (ADR-0018) ; matrice exigence → méthode de vérification → résultat (ADR-0024), exigences ES-xx comprises ; analyse exécutée sans réseau (ES-11) ; décisions : ADR-0099 à ADR-0107 (banc du dépôt, espace de noms réseau vide, bornes 1 % et 5 % sur la borne de Wilson, matrice par marqueurs et TOML) ; matrice : [`verification/`](../verification/matrice.md) | §8, NF-09 |
| T18 | Test de reproductibilité : deux analyses identiques donnent des constats identiques ; rapport entier comparé, à la date et au nom près, conditions variées sur un poste et entre systèmes en CI, interpréteur au rapport, double analyse au banc, commande `vk --comparer` ; décisions : ADR-0108 à ADR-0113 | NF-06, critère §8 |

### P2 — Métadonnées

| ID | Tâche | Exigences |
| --- | --- | --- |
| T20 | Extraction image : EXIF, XMP, IPTC, blocs texte PNG ; un module par famille, JPEG, PNG, WebP et HEIC, XML par expat sans DTD, oracle exiftool, premières fiches techniques (`docs/techniques/`) ; décisions : ADR-0114 à ADR-0122 | F-10, F-14 (absence observée), ES-05 (XMP), ES-13 |
| T21 | Extraction PDF : dictionnaire Info et XMP du catalogue, lecteur de structure PDF du projet, PDF chiffré non déchiffré ; décisions : ADR-0123 à ADR-0128. Compléments, une branche et une PR chacun (ADR-0123) : audio et vidéo (balises ID3, RIFF `INFO` et `bext`, commentaires Vorbis, `moov` d'ISOBMFF, `Info` et `Tags` de WebM, XMP de WAV, M4A, MP4 et MOV ; oracle écrit par ffmpeg ; décisions : ADR-0130 à ADR-0135), puis DOCX et ODT (propriétés principales, étendues et personnalisées d'un DOCX, `meta.xml` d'un ODT, lecteur ZIP du projet, relations et références ni lues ni suivies ; oracle écrit par LibreOffice ; décisions : ADR-0136 à ADR-0141) | F-10 |
| T22 | Règles d'origine IA déclarée (IPTC DigitalSourceType) et catalogue des signatures de générateurs (paramètres, logiciel) ; indices faibles d'une déclaration, directions des modules de métadonnées étendues, catalogue 0.2.0 ; décisions : ADR-0142 à ADR-0146 | F-11, F-12 |
| T23 | Incohérences internes (dates, logiciel/appareil, dimensions) ; absence = information neutre ; comparaison de deux observations par un test du catalogue, format 2, et lecture des dates ; informations neutres, catalogue 0.3.0 ; décisions : ADR-0147 à ADR-0152 | F-13, F-14 |
| T24 | Indices de transfert par messagerie / capture d'écran : captures d'écran déclarées (macOS, iOS, gnome-screenshot), marque de Facebook, JPEG sans métadonnées aux côtés d'une messagerie ou aux tables de libjpeg ; module `image` (dimensions réelles, tables de quantification) ; indices faibles vers la transformation, recommandation d'obtenir l'original au résumé, catalogue 0.4.0 ; décisions : ADR-0153 à ADR-0157 | F-06, F-30 (tables de libjpeg) |
| T25 | Contrôle avant publication — marques identifiantes issues des métadonnées (auteur, n° de série, GPS) : rubrique du rapport et ligne du résumé, dérivées des catégories identifiantes ; lieux nommés et textes libres en deux catégories masquées, schéma 0.4.0 ; valeur FBMD marquée numéro de série ; pas de liste de garde dans P1 ; décisions : ADR-0158 à ADR-0163 | F-90 (partie métadonnées), ES-13 |

### P3 — Provenance et marquages

| ID | Tâche | Exigences |
| --- | --- | --- |
| T30 | C2PA : détection du manifeste, vérification signature / intégrité / chaîne, états (absent, valide, hors liste de confiance, invalide, non vérifiable), restitution des déclarations (ADR-0164 à ADR-0172) ; manifestes distants et révocation selon ADR-0033 dans un complément de T30 (ADR-0166) | F-20 à F-23 |
| T31 | Filigranes invisibles : inventaire des schémas lisibles sans réseau de neurones, point d'extension du catalogue, liste des marquages recherchés (ADR-0012) ; marquages au catalogue, recherchés ou non, avec leur raison (ADR-0174 à ADR-0179) | F-24, F-25 |
| T32 | Lecteur du filigrane dwtDct d'invisible-watermark (Stable Diffusion 1, SDXL, FLUX.1) : décodage des pixels sur celui de T41 (coefficients et luminance d'un JPEG, ADR-0185 ; T40 n'en a pas eu besoin, ADR-0180), seuil de bits concordants et faux positifs mesurés sur le corpus (ADR-0174) ; pixels des JPEG et des PNG par le projet, chaque message lu dans son domaine et décidé par rang, seuils par la loi hypergéométrique vérifiés sur un relevé de Commons, faute de corpus de référence (ADR-0202 à ADR-0206) | F-24 |

### P4 — Image (signal)

| ID | Tâche | Exigences |
| --- | --- | --- |
| T40 | Tables de quantification JPEG comparées à des tables connues (tables de libjpeg reconnues dès T24, ADR-0153) : libjpeg à deux qualités, mozjpeg, encodeur MJPEG de ffmpeg, empreinte des tables comme point d'extension du catalogue (ADR-0180 à ADR-0184). Complément, sur sa propre branche et sa propre PR (ADR-0180) : tables de Photoshop et d'appareils relevées sur des fichiers publics de provenance établie, livrées au catalogue par leur empreinte ; relevé de 2 646 en-têtes d'originaux de Wikimedia Commons, au moins 3 fichiers de 2 comptes, Photoshop par niveau (deux jeux selon la taille de l'image), appareils par marque, appareils adaptatifs exclus, catalogue 0.9.0 (ADR-0191 à ADR-0196) | F-30 |
| T41 | Double compression JPEG : premier pas de quantification estimé par calibrage sur la luminance (Lukáš et Fridrich 2003), décodage entropique du projet, séquentiel et progressif, numpy pour le calcul en entiers, indice faible vers la transformation (ADR-0185 à ADR-0190) ; double compression non alignée non cherchée | F-31 |
| T42 | ELA + avertissement d'interprétation + carte : luminance recompressée à la qualité 95 de libjpeg en entiers, une valeur par bloc, gain fixe ; image entière jusqu'à 65 536 blocs, le haut au-delà ; carte sans règle ni constat, rubrique « Visualisations » sous son avertissement, masquée par défaut (catégorie « contenu ») ; avancée en V1 (ADR-0197 à ADR-0201) | F-32, F-84 |
| T43 | Analyse spectrale du résidu de bruit | F-33, F-84 |
| T44 | Traces de dématriçage CFA | F-34 |
| T45 | PRNU comparé à des photos de référence fournies, sans base d'appareils (ADR-0032) | F-35, CU-4 |

### P5 — PDF

| ID | Tâche | Exigences |
| --- | --- | --- |
| T50 | Révisions incrémentales, reconstitution des versions, distinction des ajouts légitimes ; chronologie ; versions de la chaîne des sections, linéarisation regroupée, fin de chaque version au rapport, objets changés rangés par leur type, signatures lues par leur structure, rien déchiffré, chronologie en tableau (schéma 0.8.0), une information neutre et deux indices faibles vers la retouche, catalogue 0.11.0 (ADR-0207 à ADR-0212) | F-60, F-84 |
| T51 | Objets ajoutés/remplacés, textes superposés, polices incohérentes ; contenus des pages par le lecteur du projet, apparences des annotations comprises, boîtes par les largeurs déclarées (AFM d'Adobe pour les 14 polices standard), texte sur texte, caches, police en plusieurs incorporations, codes hors plage, objets changés un par un en tableau (schéma 0.9.0), quatre indices faibles vers la retouche, catalogue 0.12.0 (ADR-0213 à ADR-0218) | F-61 |
| T52 | Éléments actifs signalés, jamais exécutés ; PDF seul, bureautique renvoyée à un complément ; recherche depuis le catalogue de la dernière version, actions et leurs chaînes, scripts du document, formulaire XFA, fichiers incorporés ; nature et déclencheur de chaque action, sans adresse ni nom ni code ; document chiffré lu par sa structure ; cinq informations neutres, catalogue 0.13.0 (ADR-0219 à ADR-0222). Complément bureautique, sur sa propre branche et sa propre PR : module `actifsbureau` pour DOCX et ODT, macros, événements, objets incorporés et références hors de l'archive, trouvés comme le logiciel les trouve, nature et déclencheur sans adresse, nom ni code, quatre informations neutres, catalogue 0.15.0 (ADR-0228 à ADR-0231) | F-62, NF-01, ES-06 |
| T53 | Extraction images + couche texte native, routage vers modules image et texte ; images seules, texte renvoyé à un complément de T53 après T80 ; parties extraites numérotées à la suite des parties, champ `extrait` du manifeste, message `extraction` ; JPEG écrits tels quels, analysés par les modules d'image, autres images comptées par filtre ; seize au plus, jusqu'à 2 Mio ; quatre informations neutres, schéma 0.10.0, catalogue 0.14.0 (ADR-0223 à ADR-0227). Complément, sur sa propre branche et sa propre PR, après T80 : couche texte native, lue par le module `caracteres` (ADR-0243) : pages, formes, annotations (ADR-0244), texte invisible signalé (ADR-0245), `/ToUnicode` puis Adobe Glyph List, `/ActualText`, lignes dans l'ordre du flux, lecteur des polices partagé avec `pagespdf` (ADR-0246) ; page sans couche texte native non lue, raison `document_numerise`, schéma 0.12.0, catalogue 0.18.0 (ADR-0247) | F-63, F-73 |
| T54 | Comparaison à des documents de référence | F-64, CU-4 |

### P6 — Audio

| ID | Tâche | Exigences |
| --- | --- | --- |
| T60 | Décodage commun + spectrogramme + coupures de bande passante | F-40, F-84 |
| T61 | Silences : silence numérique parfait, plancher de bruit, respirations | F-41 |
| T62 | ENF, comparaison à une référence si disponible | F-42 |
| T63 | Réencodages successifs | F-43 |

### P7 — Vidéo

| ID | Tâche | Exigences |
| --- | --- | --- |
| T70 | Conteneur et structure d'encodage (encodeur, images clés) | F-50 |
| T71 | Extraction d'images clés → module image | F-51 |
| T72 | Piste son → module audio | F-52 |
| T73 | Réencodages et ruptures de structure du flux | F-53 |

### P8 — Texte

| ID | Tâche | Exigences |
| --- | --- | --- |
| T80 | Caractères invisibles et homoglyphes ; saisie du texte collé et analyses qui s'y appliquent (A-29, ADR-0074) ; texte brut et texte collé, module `caracteres` ; table Unicode 18.0 du projet, sept familles d'invisibles, emplois ordinaires reconnus à leurs voisins, texte des étiquettes masqué par défaut ; homoglyphes d'après UTS #39, lettres de compatibilité ; manifeste C2PA d'un texte trouvé et décrit, non vérifié ; `vk --texte` et `analyser_texte`, octets transmis au travail après la configuration, ni nom ni extension ; douze informations neutres, schéma 0.11.0, catalogue 0.16.0 (ADR-0232 à ADR-0237). Complément, sur sa propre branche et sa propre PR : corps des DOCX et des ODT (ADR-0232) ; corps, notes, en-têtes et pieds de page, commentaires ; texte supprimé d'une modification suivie et texte masqué par la mise en forme analysés, signalés à leurs positions ; module `caracteres` 0.2.0, positions par partie, paragraphe et caractère ; R-CARACTERES-013, catalogue 0.17.0 (ADR-0239 à ADR-0242) | F-73, F-01, F-24 |
| T81 | Historique d'édition DOCX/ODT (absence = neutre) ; module `historique` (ADR-0248) : temps d'édition et enregistrements, sessions d'édition par les identifiants de révision de Word et de LibreOffice et part du texte du corps de la plus représentée, modifications suivies et commentaires comptés, leurs auteurs comptés sans être lus, dates lues sans fuseau (ADR-0249, ADR-0250) ; huit informations neutres, dont deux incohérences de dates, catalogue 0.19.0 (ADR-0251). Complément, sur sa propre branche et sa propre PR : images d'un DOCX ou d'un ODT extraites vers les modules d'image (A-24, ADR-0248) ; module `imagesbureau` (ADR-0252), entrées déclarées image, vignette à part, format déclaré vérifié par l'identification (ADR-0253), images compressées analysées décompressées (ADR-0254), cinq informations neutres, catalogue 0.20.0 (ADR-0255) | F-71, F-63 |
| T82 | Stylométrie | F-70 |
| T83 | Existence des références (DOI, titres) dans des bases publiques | F-72, NF-16 |

### P9 — Restitution avancée et traçabilité

| ID | Tâche | Exigences |
| --- | --- | --- |
| T90 | Interface : en V1, ligne de commande et rapport HTML (ADR-0010, ADR-0025) ; interface web locale ensuite. WCAG 2.2 AA vérifié par une grille des critères et un passage d'axe-core, hors de la CI (ADR-0256) ; nom de chaque technique en langage courant (ADR-0257) ; résumé du terminal par partie et par état, textes accordés au nombre (ADR-0258) ; sommaire du rapport et écrans étroits (ADR-0259) | NF-11, NF-12 |
| T91 | Journal de chaîne de conservation et horodatage fiable des rapports, optionnels, aucune trace par défaut (ADR-0030) : `--journal FICHIER` à chaque commande, annoncé à chaque emploi, `--qui`, `--verifier-journal` (ADR-0260) ; soumissions, refus, exports et rapports lus, une ligne JSON chaînée par SHA-256 (ADR-0261) ; `--horodater URL`, un jeton RFC 3161 par fichier de rapport (ADR-0262), vérifié sur son contenu, non sur sa signature ; date de l'analyse marquée non certifiée (ADR-0263) | NF-17 |
| T92 | Affichage de la conservation des données (durée, lieu) : bloc à la fin de chaque analyse ou comparaison, énoncé complet par `vk --conservation` (ADR-0264) ; rubrique du rapport HTML sans chemin, JSON inchangé (ADR-0265) ; ce qui échappe à l'outil nommé sans promesse (ADR-0266) ; analyse des traitements au regard du RGPD, NF-13 partielle jusqu'à T103 (ADR-0267) | NF-04, NF-05, NF-13 |
| T93 | Comparaison de plusieurs exemplaires d'un document, sans attribution à un destinataire (ADR-0032) | F-91 |
| T94 | Points de traçage d'imprimante : présence signalée, sans décodage (ADR-0032) | F-90 (partie image) |
| T95 | Publication du catalogue et des fiches : tout est public (ADR-0019), plus de politique d'accès à développer ; fiches copiées dans le paquet, `vk --fiche MODULE` (ADR-0268) ; `vk --regle IDENTIFIANT`, une règle dans la forme des fichiers du catalogue (ADR-0269) ; commande de la fiche citée par la couverture du rapport HTML (ADR-0270) ; release inchangée, catalogue 0.20.1 (ADR-0271) | NF-19 |

### P10 — Qualité et livrables

| ID | Tâche | Livrable (section 9) |
| --- | --- | --- |
| T100 | Constitution du corpus (5 catégories) ou sa description : corpus réel tiré de sources libres, fichiers hors du dépôt (ADR-0272) ; authentiques datés, générés déclarés et textes de l'assistant (ADR-0273) ; effectifs et parties (ADR-0274) ; dérivés fabriqués par scripts (ADR-0275) ; manifeste au dépôt et description publiée (ADR-0276) | Livrable 5 |
| T101 | Rapport d'évaluation : taux par technique et catégorie ; banc en parallèle avec reprise (ADR-0277) ; évaluation et niveau permis inscrits au catalogue, seconde passe avec le catalogue 0.21.0 (ADR-0278) ; taux écrits dans les fiches par le banc (ADR-0279) ; rapports publiés tels que mesurés, écarts corrigés ensuite (ADR-0280) | Livrables 4, 5 |
| T102 | Équipe rouge : fichiers qui trompent les contrôles → limites connues ; dans les deux sens, évasion et fausse accusation, chaque règle orientée visée (ADR-0282) ; petits fichiers au dépôt, avec leur témoin, vérifiés par un test (ADR-0283) ; contournements publiés dans les fiches et une page, catalogue inchangé, corrections à part (ADR-0284) ; retouches soignées par des scripts qui connaissent les règles (ADR-0285) | §8 |
| T103 | Documentation utilisateur et mentions d'avertissement : guide en pages Markdown dans `docs/utilisateur/`, tenu d'accord avec l'outil par un test (ADR-0286) ; mentions résumées dans l'avertissement du rapport, entières par `vk --mentions` (ADR-0287) ; responsabilité par la licence, sans clause propre au projet (ADR-0288) ; aide de `vk` en français, codes de sortie compris (ADR-0289) | Livrables 3, 6 |
| T104 | Étude d'usage (biais d'automatisation) — protocole ; hors V1 (ADR-0026) | §8 |
| T105 | Recueil d'avis de vérificateurs sur un prototype, après T30 (ADR-0026) ; en deux temps : protocole, documents et trousse, puis avis et décisions au complément de T105 (ADR-0290) ; séance guidée et questionnaire (ADR-0291) ; comptes rendus anonymisés, consentement hors du dépôt (ADR-0292) ; roue construite localement et trousse vérifiée, `python -m banc.recueil` (ADR-0293) | §10 (validation du besoin) |

> Les fiches techniques (livrable 4) ne sont **pas** une tâche à part : chacune est livrée avec sa technique.

## 4. Périmètre de la V1

Fixé par [ADR-0012](../decisions/ADR-0012-perimetre-v1.md), provisoire jusqu'au recueil d'avis (T105, ADR-0026), c'est-à-dire jusqu'au merge du complément de T105 (ADR-0290). T105, placée après T30, a été sautée et n'a été menée qu'après T103 ([ERR-0018](../errata/ERR-0018-t105-sautee.md)).

| Statut | Tâches |
| --- | --- |
| **V1**, dans l'ordre | T00 → T04 ; T10 → T18 ; T20 → T25 (T25 limitée aux métadonnées, ADR-0014) ; T30 ; T105 ; T31 ; T40 et son complément, T41 ; T42 (ADR-0197) ; T32 ; T50 → T53 ; complément bureautique de T52 ; T80 ; complément de T80 (DOCX, ODT) ; complément de T53 (texte) ; T81 ; complément de T81 (images d'un DOCX ou d'un ODT) ; T90 → T92, T95 ; T100 → T103 |
| **Candidates V2** (ordre non fixé) | T43, T44, T45, T54, T60, T61, T63, T70 → T73, T93, T94 (garde-fous d'ADR-0032), analyse groupée (ADR-0015) |
| **Hors V1, sans engagement** | T62 (ENF), T82 (stylométrie), T83 (références), T104 (étude d'usage) |

T91 reste en V1 parce que NF-17 s'applique à la V1, dans la portée fixée pour un outil local par ADR-0030. Pour chaque tâche hors V1, les analyses concernées figurent au rapport comme non menées (F-82).

## 5. Remarques issues de l'analyse du cahier

Elles sont développées dans l'[analyse critique](../01-analyse/analyse-critique-cdc-v0.1.md) (T01).

1. **Ligne 96** : un contenu intégré (schéma « chaîne d'analyse ») est absent du fichier ; seul son libellé subsiste.
2. **F-51** applique F-30/F-31 (tables de quantification et double compression **JPEG**) aux images clés vidéo, qui sont encodées en H.264/H.265/VP9/AV1, pas en JPEG. Ces deux analyses ne se transposent pas telles quelles. *(Tranché : ADR-0012, F-51 à réécrire avant T71.)*
3. **F-24** (filigranes publics) : peu de filigranes ont un lecteur public *et* non neuronal. Plusieurs lecteurs récents (audio, vidéo) sont eux-mêmes des réseaux de neurones, ce qui heurte le principe « aucune IA embarquée ». Le catalogue V1 risque d'être très court. *(Tranché : ADR-0012, T31 réduite à un inventaire et un point d'extension. Inventaire de T31 : un seul schéma lisible, le dwtDct de Stable Diffusion, de SDXL et de FLUX.1, confié à T32, ADR-0174.)*
4. **F-72** et la vérification C2PA (F-21) nécessitent des requêtes réseau : tension avec NF-16 et avec un éventuel fonctionnement hors ligne. *(Tranché : ADR-0010, hors ligne par défaut ; ADR-0013, F-72 hors V1.)*
5. **F-90 / F-91** (contrôle avant publication) servent un autre besoin que la détection d'IA (protection des sources) : à prioriser séparément. *(Tranché : ADR-0014.)*
6. **F-63** (lecture des documents numérisés) touche la frontière « sans IA » (OCR). *(Corrigé : ERR-0001, puis ERR-0004 : les points de traçage de F-90 relèvent du traitement d'image, pas de l'OCR. Tranché : ADR-0017, lecture des documents numérisés exclue.)*
7. **Section 8** : un taux d'erreur publié par technique est un critère d'acceptation ; sans corpus (T100), aucune technique ne peut être formellement acceptée. Le banc d'évaluation (T17) est donc avancé dans le socle.

## 6. Historique des modifications

| Date | Version | Modification | Origine |
| --- | --- | --- | --- |
| 2026-10-26 | 0.1 | Création du découpage | Analyse du cahier des charges |
| 2026-10-26 | 0.2 | Ajout de la règle : `CLAUDE.md` et `.claude/` ne sont jamais commités (§1, T00) | Demande de TheDarkMac, règle omise lors de la consigne initiale |
| 2026-10-26 | 0.3 | L'exclusion passe de `.gitignore` à `.git/info/exclude` (§1, T00) ; ajout de la procédure de configuration par poste dans `CONTRIBUTING.md` | Demande de TheDarkMac ; la v0.2 versionnait l'exclusion dans le dépôt |
| 2026-10-26 | 0.4 | Validation par TheDarkMac ; correction de « F-94 » en F-90 (§5, ERR-0001) ; correction de la justification de `.git/info/exclude` (§1, ERR-0002) ; ajout du garde-fou CI (§1) ; lien vers le cahier des charges déplacé dans `docs/` | T00 |
| 2026-10-26 | 0.5 | Remarque 6 corrigée : seule F-63 touche l'OCR (§5, ERR-0004) ; renvoi vers l'analyse critique | T01 |
| 2026-10-26 | 0.6 | Arbitrages de T02 : §4 remplacé par le périmètre V1 (ADR-0012) ; T13, T16, T17, T31, T90, T91, T95, T104 précisées ; T105 ajoutée (ADR-0026) ; remarques 3 à 6 du §5 renvoient aux ADR | T02 |
| 2026-10-26 | 0.7 | Modèle de menace de T03 : T03 renvoie à son livrable ; T04, T13 à T17, T30, T45, T91, T93, T94 précisées (ADR-0028 à ADR-0033) ; §4, conditions de T93 et T94 en V2 | T03 |
| 2026-10-26 | 0.8 | Architecture de T04 : T04 renvoie à son livrable ; T10, T12, T13, T14, T15 précisées (ADR-0034 à ADR-0043) | T04 |
| 2026-10-26 | 0.9 | T10 précisée : nom du projet, outillage, CI et surveillance des failles (ADR-0045 à ADR-0052) | T10 |
| 2026-10-26 | 0.10 | T11 renvoie à son livrable, schémas et glossaire ajoutés (ADR-0054 à ADR-0059) | T11 |
| 2026-10-26 | 0.11 | T12 renvoie à ses décisions (ADR-0060 à ADR-0065) ; T13 reçoit la transmission du format et l'option de désactivation, T14 le Job Object et les valeurs provisoires (ADR-0063, ADR-0065) | T12 |
| 2026-10-27 | 0.12 | T13 renvoie à ses décisions (ADR-0070 à ADR-0075) ; T14 reçoit le refus « hors limites » et le fuzzing de l'identification ; T80 la saisie du texte collé (ADR-0074) | T13 |
| 2026-10-27 | 0.13 | T14 renvoie à ses décisions (ADR-0076 à ADR-0083) | T14 |
| 2026-10-27 | 0.14 | T15 renvoie à ses décisions (ADR-0084 à ADR-0090) et au guide du catalogue ; T23 reçoit la comparaison de deux observations (ADR-0084) | T15 |
| 2026-10-28 | 0.15 | T16 renvoie à ses décisions (ADR-0091 à ADR-0098) | T16 |
| 2026-10-28 | 0.16 | T17 renvoie à ses décisions (ADR-0099 à ADR-0107) et à la matrice de vérification | T17 |
| 2026-10-28 | 0.17 | T18 renvoie à ses décisions (ADR-0108 à ADR-0113) ; la commande `vk --comparer` s'ajoute à son périmètre (ADR-0109) | T18 |
| 2026-10-28 | 0.18 | T20 renvoie à ses décisions (ADR-0114 à ADR-0122) ; HEIC inclus (ADR-0115) | T20 |
| 2026-11-12 | 0.19 | T21 réduite au PDF, audio et vidéo puis DOCX et ODT en compléments (ADR-0123) ; renvoi à ses décisions (ADR-0123 à ADR-0128) | T21 |
| 2026-11-13 | 0.20 | Complément audio et vidéo de T21 : les neuf formats en une branche, renvoi à ses décisions (ADR-0130 à ADR-0135) | T21 (complément) |
| 2026-11-13 | 0.21 | Complément bureautique de T21 : renvoi à ses décisions (ADR-0136 à ADR-0141) ; T21 complète | T21 (complément bureautique) |
| 2026-11-13 | 0.22 | T22 renvoie à ses décisions (ADR-0142 à ADR-0146) | T22 |
| 2026-11-13 | 0.23 | T23 renvoie à ses décisions (ADR-0147 à ADR-0152) ; comparaison par un test du catalogue (ADR-0147) | T23 |
| 2026-11-14 | 0.24 | T24 renvoie à ses décisions (ADR-0153 à ADR-0157) ; tables de libjpeg avancées de T40 | T24 |
| 2026-11-14 | 0.25 | T25 renvoie à ses décisions (ADR-0158 à ADR-0163) ; ES-13 ajoutée à ses exigences | T25 |
| 2026-11-14 | 0.26 | T30 renvoie à ses décisions (ADR-0164 à ADR-0172) ; requêtes en ligne dans un complément (ADR-0166) | T30 |
| 2026-11-14 | 0.27 | T31 renvoie à ses décisions (ADR-0174 à ADR-0179) ; T32 ajoutée, en V1 après T40 et T41 (§3, §4) ; remarque 3 complétée (§5) | T31 |
| 2026-11-14 | 0.28 | T40 renvoie à ses décisions (ADR-0180 à ADR-0184) ; complément de T40 ajouté, en V1 (§3, §4) ; T32 sans T40 pour le décodage des pixels | T40 |
| 2026-11-15 | 0.29 | T41 renvoie à ses décisions (ADR-0185 à ADR-0190) ; T32 sur le décodage de T41 ; statut corrigé, il annonçait encore la v0.26 | T41 |
| 2026-11-15 | 0.30 | T42 avancée en V1, après le complément de T40, et renvoyée à ses décisions (ADR-0197 à ADR-0201) ; retirée des candidates V2 (§3, §4) | T42 |
| 2026-11-16 | 0.31 | Complément de T40 renvoyé à ses décisions (ADR-0191 à ADR-0196) (§3) | Complément de T40 |
| 2026-11-16 | 0.32 | T32 renvoyée à ses décisions (ADR-0202 à ADR-0206) : pixels JPEG et PNG, relevé de Commons (§3) | T32 |
| 2026-11-16 | 0.33 | T50 renvoyée à ses décisions (ADR-0207 à ADR-0212) (§3) | T50 |
| 2026-11-17 | 0.34 | T51 renvoyée à ses décisions (ADR-0213 à ADR-0218) (§3) | T51 |
| 2026-11-17 | 0.35 | T52 renvoyée à ses décisions (ADR-0219 à ADR-0222), ES-06 ajoutée à ses exigences (§3) | T52 |
| 2026-11-17 | 0.36 | T53 renvoyée à ses décisions (ADR-0223 à ADR-0227) ; couche texte renvoyée à un complément de T53, placé après T80 dans l'ordre de la V1 (§3, §4) | T53 |
| 2026-11-17 | 0.37 | Complément bureautique de T52 renvoyé à ses décisions (ADR-0228 à ADR-0231) et placé après T53 dans l'ordre de la V1, où il manquait (§3, §4) ; statut corrigé, il annonçait encore la v0.33 | T52 (complément bureautique) |
| 2026-11-17 | 0.38 | T80 renvoyée à ses décisions (ADR-0232 à ADR-0237), F-01 et F-24 ajoutées à ses exigences ; corps des DOCX et ODT renvoyé à un complément de T80, placé après T80 dans l'ordre de la V1 (§3, §4) | T80 |
| 2026-11-18 | 0.39 | Complément de T80 renvoyé à ses décisions (ADR-0239 à ADR-0242) (§3) | T80 (complément bureautique) |
| 2026-11-19 | 0.40 | Complément texte de T53 renvoyé à ses décisions (ADR-0243 à ADR-0247), F-73 ajoutée à ses exigences (§3) | T53 (complément texte) |
| 2026-11-23 | 0.41 | T81 renvoyée à ses décisions (ADR-0248 à ADR-0251) ; complément de T81 (images d'un DOCX ou d'un ODT) ajouté à l'ordre de la V1 (§3, §4) | T81 |
| 2026-11-23 | 0.42 | Complément de T81 renvoyé à ses décisions (ADR-0252 à ADR-0255) ; F-63 ajoutée à T81 (§3) | T81 (complément) |
| 2026-11-25 | 0.43 | T90 renvoyée à ses décisions (ADR-0256 à ADR-0259) | T90 |
| 2026-11-25 | 0.44 | T91 renvoyée à ses décisions (ADR-0260 à ADR-0263) ; état du document mis à jour (v0.43 n'y figurait pas) | T91 |
| 2026-11-25 | 0.45 | T92 renvoyée à ses décisions (ADR-0264 à ADR-0267) | T92 |
| 2026-11-25 | 0.46 | T95 renvoyée à ses décisions (ADR-0268 à ADR-0271) ; état du document mis à jour (v0.45 n'y figurait pas) | T95 |
| 2026-11-25 | 0.47 | T100 renvoyée à ses décisions (ADR-0272 à ADR-0276) | T100 |
| 2026-11-26 | 0.48 | T101 renvoyée à ses décisions (ADR-0277 à ADR-0280) (§3) | T101 |
| 2026-11-30 | 0.49 | T102 renvoyée à ses décisions (ADR-0282 à ADR-0285) (§3) | T102 |
| 2026-11-30 | 0.50 | T103 renvoyée à ses décisions (ADR-0286 à ADR-0289) (§3) | T103 |
| 2026-11-30 | 0.51 | T105 renvoyée à ses décisions (ADR-0290 à ADR-0293) (§3) ; §4 : fin du caractère provisoire du périmètre, écart d'ordre de T105 (ERR-0018) | T105 |

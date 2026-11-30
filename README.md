# Voight-Kampff

Outil d'analyse de fichiers qui relève les preuves et les indices de génération ou de retouche par IA, **sans embarquer aucun modèle d'IA**.

L'outil ne délivre pas de verdict certain : il distingue ce qui se vérifie (signature, structure du fichier) de ce qui est seulement déclaré (métadonnées) ou mesuré (anomalies de compression), et explique chaque constat. Ce n'est pas un détecteur d'IA : il reconnaît surtout les contenus que leur générateur a déclarés, et une déclaration s'efface ou se fabrique. Lisez les [mentions d'usage et d'avertissement](docs/utilisateur/mentions.md) avant de vous en servir.

## Ce qu'il fait

La commande `vk FICHIER...` identifie le format réel de chaque fichier par son contenu, puis l'analyse dans un processus restreint, sans réseau ; elle affiche un résumé, et `--rapport DOSSIER` écrit un rapport HTML autonome et un rapport JSON par fichier. Vingt-cinq techniques sont livrées (`vk --modules`), chacune décrite par sa fiche (`vk --fiche MODULE`, [`docs/techniques/`](docs/techniques/README.md)), avec ses taux d'erreur mesurés et ses limites connues :

- images (JPEG, PNG, WebP, HEIC) : métadonnées EXIF, XMP, IPTC et blocs texte PNG, manifeste C2PA, filigrane dwtDct, tables de quantification et structure de l'image, double compression, carte ELA ;
- PDF : métadonnées, versions successives, textes superposés et caches, polices, éléments actifs, images et texte des pages ;
- DOCX et ODT : métadonnées, historique d'édition, éléments actifs, images, caractères invisibles ou substitués ;
- texte : caractères invisibles ou substitués, manifeste C2PA d'un texte ;
- son et vidéo : métadonnées des conteneurs seulement.

Les données qui peuvent identifier une source (nom du fichier, empreinte, auteur, numéro de série, GPS) sont masquées par défaut ; `--reveler CATEGORIE` en montre une catégorie, et le rapport l'annonce en tête. Rien n'est gardé sur le poste ni envoyé au réseau par défaut ; `vk --conservation` dit où et jusqu'à quand l'outil garde ce qu'il écrit à la demande (rapports, journal de conservation, jetons d'horodatage). Le catalogue de règles, public, versionné et daté, est livré avec l'outil (`vk --regles`, `vk --regle IDENTIFIANT`).

## Documentation

- [Guide de l'utilisateur](docs/utilisateur/README.md) : installer et lancer l'outil, lire un rapport, ce que l'outil ne peut pas affirmer, données et traces, glossaire.
- [Rapports d'évaluation](docs/verification/evaluations/README.md) et [équipe rouge](docs/verification/equipe-rouge.md) : ce que l'outil reconnaît, ce qui le trompe.
- [`docs/`](docs/README.md) : décisions, journal, modèle de menace, architecture ; `CONTRIBUTING.md` pour contribuer.

Aucune version publiée ne contient encore l'analyse : le paquet `voight-kampff-forensics` n'est réservé sur PyPI que par une pré-version sans analyse (`0.1.0.dev0`). L'outil s'installe depuis la branche `detector` de ce dépôt ([Utiliser l'outil](docs/utilisateur/utiliser-l-outil.md), §1), où se fait le développement.

## Licence

Le dépôt, code et documentation compris, est publié sous licence [Apache-2.0](LICENSE). L'outil est fourni tel quel, sans garantie (sections 7 et 8 de la licence).

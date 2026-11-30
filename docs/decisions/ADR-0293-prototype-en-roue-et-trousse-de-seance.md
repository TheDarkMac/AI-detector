# ADR-0293 — Prototype remis en roue construite localement, avec une trousse de fichiers vérifiée

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; contenu de la trousse et vérification précisés par l'assistant
- **Tâche** : T105
- **Exigences liées** : §10 du cahier ; NF-04, NF-16 ; ADR-0010, ADR-0041, ADR-0069, ADR-0170, ADR-0171, ADR-0291

## Contexte

Les participants doivent essayer l'outil tel qu'il est, sur un état connu, avec les mêmes fichiers d'une séance à l'autre (ADR-0291). Aucune version contenant l'analyse n'est publiée sur PyPI (journal de T103). Les manifestes C2PA d'essai sont signés à la volée par une autorité d'essai dont les certificats expirent, et ne sont pas gardés au dépôt ([ADR-0170](ADR-0170-regles-du-module-c2pa.md)).

## Options envisagées

### Option A — Roue construite localement et trousse (recommandée)

TheDarkMac construit la roue (`uv build --wheel`) sur un commit fixé de `detector` ; `python -m banc.recueil` construit une trousse (fichiers, liste de confiance d'essai, roue, notice, empreintes). Le participant installe la roue avec pip.

- Avantages : rien n'est publié ; l'état est identifié (commit, empreinte de la roue) ; l'installation est celle qu'aurait un utilisateur réel, et ses difficultés sont un avis.
- Inconvénients : la roue est remise à la main ; Python 3.12 ou plus récent est requis sur le poste du participant.

### Option B — Pré-version publiée sur PyPI

- Avantages : installation la plus simple.
- Inconvénients : publication publique d'un prototype, action à part qui engage le nom du paquet ; la publication suit ses propres décisions (ADR-0041, ADR-0069).

### Option C — Poste de TheDarkMac seulement

- Avantages : aucune installation.
- Inconvénients : le participant ne lit pas le rapport dans ses conditions de travail ; en visioconférence, il ne fait rien lui-même.

## Décision

Option A. `banc/recueil.py` (`python -m banc.recueil DOSSIER [--roue FICHIER.whl]`) :

- copie dans `fichiers/` huit fichiers de `tests/donnees/` sous des noms neutres (`f01.jpg` à `f08.jpg`, `.png`, `.pdf`, `.docx`), sauf `f02.jpg`, signé à la construction : manifeste C2PA d'essai qui déclare une création par IA générative ;
- écrit dans `confiance/` la liste de confiance d'essai, qui ne reconnaît que l'autorité d'essai ; la notice fait analyser chaque fichier avec `--confiance confiance`, pour que la preuve C2PA soit vérifiable, et le rapport annonce alors que la liste est fournie par l'utilisateur ;
- copie la roue dans `roue/`, écrit `LISEZ-MOI.txt` (installation, commande, date limite d'emploi : trente jours, durée du certificat d'essai) et `EMPREINTES.txt` (SHA-256 de chaque fichier, au format de `sha256sum`) ;
- analyse ensuite chaque fichier et échoue si l'un ne porte pas les règles de la grille, ou en porte une vers l'origine IA qu'il ne doit pas porter.

L'autorité d'essai (`c2pa_essai.py`) passe de `tests/` à `banc/` pour servir aux tests et à la trousse.

## Raisons

- Option A retenue : la seule qui ne publie rien et fasse lire le rapport au participant, sur son poste.
- Option B écartée : une publication sur PyPI est une décision distincte, qu'un recueil d'avis ne justifie pas.
- Option C écartée : en visioconférence, le participant regarderait au lieu de faire.
- Noms neutres : un nom tel que `collage` ou `sdxl` donnerait la réponse.
- Liste de confiance fournie : avec la liste livrée, le signataire d'essai n'est pas reconnu, et la trousse ne montrerait aucune preuve.
- Vérification à la construction : la trousse est construite longtemps après ce choix ; un catalogue changé entre-temps ne doit pas rendre la grille fausse sans que l'animateur le sache.

## Conséquences

- Les fichiers de la trousse sont fabriqués : ils montrent les cas que l'outil sait traiter, pas la variété des fichiers réels (protocole, §8).
- L'installation télécharge les dépendances depuis PyPI ; l'analyse, elle, ne sort pas du poste.
- Une trousse de plus de trente jours est à reconstruire.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

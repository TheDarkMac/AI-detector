# ADR-0285 — Retouches soignées faites par des scripts qui connaissent les règles

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant
- **Tâche** : T102
- **Exigences liées** : §8 du cahier ; ADR-0019, ADR-0275 ; C-01 du modèle de menace

## Contexte

ADR-0275 a fabriqué les retouches du corpus de référence par des scripts mécaniques, et renvoyé à T102 les « retouches soignées » : celles d'une personne qui veut ne laisser aucune trace. Le faussaire de l'oracle C-01 connaît les règles publiques ; une retouche soignée, pour cet outil, est une retouche faite en sachant ce que lisent ses règles.

## Options envisagées

### Option A — Scripts informés des règles (recommandée)

L'assistant écrit des scripts qui retouchent puis effacent ce que lisent les règles : tables de quantification et métadonnées choisies, même qualité à la recompression, grille décalée, PDF réécrit en entier ou aplati, texte reposé à l'identique.

- Avantages : chaque retouche est décrite et refaisable ; elle vise une règle précise.
- Inconvénients : pas de geste humain, ni de logiciel d'édition à interface.

### Option B — Scripts, et retouches faites à la main par TheDarkMac ou d'autres

- Avantages : des retouches réelles, dans de vrais logiciels.
- Inconvénients : ce que chaque fichier a subi n'est connu que par la déclaration de son auteur ; travail manuel hors de la tâche.

## Décision

Option A. Les retouches à la main restent possibles plus tard, comme attaques de plus, dans une nouvelle version du manifeste.

## Raisons

- Option A retenue : la règle visée et l'opération faite sont connues pour chaque fichier, ce que demande le test d'ADR-0283.
- Option B écartée : un fichier dont on ne sait pas exactement ce qu'il a subi ne dit pas quelle limite il montre.

## Conséquences

- Les retouches de l'équipe rouge sont des opérations de script (ImageMagick, cjpeg, exiftool, Ghostscript, pdftocairo, écriture directe des structures), décrites dans `attaques.toml` et `generer_equiperouge.py`.
- Une retouche faite dans un éditeur à interface (Photoshop, Acrobat) n'est pas éprouvée ; la page de l'équipe rouge le dit.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

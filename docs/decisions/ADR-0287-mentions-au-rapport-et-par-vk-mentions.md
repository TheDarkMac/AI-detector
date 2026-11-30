# ADR-0287 — Mentions d'avertissement résumées au rapport, entières par `vk --mentions`

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; texte des mentions rédigé par l'assistant, à relire dans la PR
- **Tâche** : T103
- **Exigences liées** : livrable 6 du cahier (§9) ; §6 (rubrique Avertissement) ; NF-13, NF-14 ; C-02, C-04, RR-02, RR-04 du modèle de menace ; ADR-0008, ADR-0009, ADR-0015, ADR-0018, ADR-0020, ADR-0098, ADR-0264

## Contexte

Le livrable 6 demande des mentions d'usage et d'avertissement destinées aux utilisateurs. ADR-0009 veut qu'elles déconseillent de fonder seul une accusation, ADR-0008 qu'elles ne présentent pas l'outil comme un détecteur d'IA, le modèle de menace qu'elles disent que l'outil ne reconnaît que les contenus déclarés (RR-04) ; l'équipe rouge a montré qu'un indice fort se fabrique (`ER-007`, `ER-014`, `ER-022`, `ER-011`). La rubrique Avertissement du rapport, validée en T16, avait trois phrases (aucun verdict, preuve et indice, absence de constat) ; ADR-0098 renvoyait les mentions définitives à T103.

## Options envisagées

### Option A — Avertissement du rapport complété et `vk --mentions` (recommandée)

- Avantages : l'essentiel est lu là où le rapport l'est ; le texte entier est dans l'outil, lisible hors ligne, comme l'énoncé de la conservation (ADR-0264) ; une seule source, `textes.toml`, reprise par le guide.
- Inconvénients : une option de plus ; l'avertissement s'allonge de deux phrases.

### Option B — Avertissement complété, texte entier dans le guide seulement

- Avantages : aucune option.
- Inconvénients : hors ligne, l'utilisateur n'a pas les mentions entières.

### Option C — Guide seulement

- Avantages : ne touche pas aux textes validés en T16.
- Inconvénients : l'utilisateur qui lit le rapport, et qui risque d'en tirer une accusation (C-04), ne voit pas la mise en garde au moment de le lire.

## Décision

Option A.

- `textes.toml`, `[mentions].enonce` : titre, puis ce que fait l'outil, preuve et indice, absence de constat, ce qui se fabrique, usage, données personnelles, sécurité, responsabilité (ADR-0288), guide de l'utilisateur. `vk --mentions`, seule (code 2 sinon), les affiche ; `docs/utilisateur/mentions.md` les reprend mot pour mot (test).
- Avertissement du rapport (terminal et HTML ; le JSON n'en porte pas) : deux phrases ajoutées, « Ne fondez pas une accusation sur ce seul rapport… » et le renvoi à `vk --mentions`.
- `vk --help` renvoie aux mentions et au guide en fin d'aide (ADR-0289).
- Les mentions ne citent aucun taux : ils changent avec le catalogue, et la fiche de chaque technique les donne (`vk --fiche`). Le guide cite ceux de l'évaluation en cours, avec sa source.

## Raisons

- Option A retenue : la mise en garde contre l'accusation doit être sous les yeux de qui lit le rapport, et le texte entier doit suivre l'outil hors ligne.
- Option B écartée : l'outil est fait pour fonctionner hors ligne (ADR-0010).
- Option C écartée : C-04 est un risque de lecture du rapport ; la mitigation doit être dans le rapport.

## Conséquences

- Les mentions et les deux phrases de l'avertissement sont à relire par TheDarkMac dans la PR, comme les textes de T16.
- Un changement des mentions se fait dans `textes.toml` ; le test oblige à reporter le texte dans `mentions.md`.
- Le rapport HTML change (deux paragraphes) : la garantie de reproductibilité compare les rapports d'une même version de l'outil, elle n'est pas touchée.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

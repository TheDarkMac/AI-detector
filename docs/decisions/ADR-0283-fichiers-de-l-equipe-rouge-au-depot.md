# ADR-0283 — Fichiers de l'équipe rouge petits, au dépôt, vérifiés par un test

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; forme du manifeste et du test précisée par l'assistant
- **Tâche** : T102
- **Exigences liées** : §8 du cahier ; NF-09, NF-19 ; ADR-0170, ADR-0272, ADR-0275, ADR-0282

## Contexte

Il faut garder les fichiers qui trompent les contrôles, savoir ce que chacun a subi, et s'apercevoir quand un changement de l'outil ferme ou rouvre un contournement. Les fichiers du corpus de référence restent sur le poste (ADR-0272) ; ceux de l'équipe rouge peuvent être fabriqués sans contenu tiers.

## Options envisagées

### Option A — Petits fichiers au dépôt, vérifiés par un test (recommandée)

Un script versionné fabrique les fichiers à partir d'images de synthèse, des échantillons du dépôt et des constructeurs de balises des tests ; un manifeste décrit chaque attaque ; un test analyse chaque fichier et vérifie ce que l'outil en dit.

- Avantages : refaisable par tous, vérifié à chaque passage de la CI ; un contournement fermé par un changement fait échouer son cas, et la limite publiée est revue.
- Inconvénients : fichiers petits et de synthèse, moins variés qu'un corpus réel ; le test ajoute environ deux minutes à la suite.

### Option B — Corpus « equipe-rouge » hors du dépôt, mesuré par le banc

- Avantages : dérivés du corpus de référence, plus réalistes ; taux mesurés.
- Inconvénients : rien n'est vérifié en CI ; les fichiers ne sont que sur le poste.

### Option C — Les deux

- Avantages : réalisme et vérification continue.
- Inconvénients : deux fabrications à tenir, pour des attaques qui dépendent de la structure du fichier plus que de son contenu.

## Décision

Option A, précisée par l'assistant :

- **Dossier** `tests/donnees/equiperouge/` : `generer_equiperouge.py` (outils et versions en tête), `attaques.toml` (manifeste), les fichiers ; chaque fichier fait moins de 256 Kio ;
- **Attaque** `ER-NNN` : titre, sens (`evasion`, `fausse_accusation`), résultat (`contourne`, `tenu`), limite (`publiee`, `nouvelle`, `sans_objet`), modules, méthode, constat observé ; des **cas**, chacun avec le fichier attaqué, le plus souvent son **témoin** (le même fichier avant l'attaque, ou un échantillon déjà au dépôt), les règles visées et, pour chacun, s'il les porte ;
- **Manifestes C2PA** fabriqués pendant le test, comme ceux de T30 (ADR-0170), avec la liste de confiance d'essai ou la liste livrée : leurs certificats expireraient ;
- **Test** `tests/test_equipe_rouge.py` : chaque fichier analysé une fois, par `analyser`, quatre à la fois ; chaque cas vérifié ; chaque fichier du dossier cité ; chaque règle orientée visée (ADR-0282) ; chaque attaque décrite dans la page de l'équipe rouge et, si elle contourne, citée dans les limites connues des fiches de ses modules (ADR-0284).

## Raisons

- Option A retenue : la vérification continue est ce qui garde la publication des limites exacte dans le temps.
- Option B écartée : une limite publiée sans test peut devenir fausse sans que personne le voie.
- Option C écartée : les attaques retenues portent sur la structure (métadonnées, tables, versions, segments), qu'un fichier de synthèse porte aussi bien qu'un original.
- Témoins : sans eux, un fichier sans constat pourrait l'être pour une autre raison (fichier mal fabriqué) ; le témoin montre que la règle s'y déclenchait avant l'attaque.

## Conséquences

- Les PDF et les archives DOCX et ODT changent à chaque génération (dates, identifiants) : ne régénérer que pour changer les fichiers.
- Un fichier régénéré avec une autre version d'un outil peut ne plus contourner la même règle : le test le dit.
- La suite complète s'allonge d'environ deux minutes (une centaine d'analyses).

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

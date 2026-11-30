# ADR-0286 — Guide de l'utilisateur en pages Markdown dans `docs/utilisateur/`, tenu d'accord avec l'outil par un test

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; découpage en pages et contenu du test précisés par l'assistant
- **Tâche** : T103
- **Exigences liées** : livrable 3 du cahier (§9) ; NF-11, NF-13, NF-14 ; ADR-0008, ADR-0009, ADR-0020, ADR-0021, ADR-0268

## Contexte

Le livrable 3 demande une documentation utilisateur : lire un rapport, comprendre ce que l'outil ne peut pas affirmer. Vingt-trois décisions et neuf journaux lui ont renvoyé un point (codes de sortie, motifs de refus, isolation par système, texte collé sous PowerShell, journal, horodatage, traces hors de l'outil, glossaire utilisateur, etc.). Rien n'existait encore pour l'utilisateur, hors de `vk --help`, des textes du rapport et du `README.md` du dépôt, qui ne décrivait que les premières techniques (journal de T95).

## Options envisagées

### Option A — Pages Markdown dans `docs/utilisateur/` (recommandée)

Une page par question de l'utilisateur, liées entre elles et depuis le `README.md` et `vk --help` ; un test vérifie que les options et les codes cités existent, et que les textes repris de l'outil sont identiques.

- Avantages : lisible sur la forge sans rien installer ; vérifié par le lint Markdown et par un test, comme les fiches ; aucun code de plus dans l'outil.
- Inconvénients : hors ligne, l'utilisateur n'a que l'aide, les mentions et le rapport, pas le guide.

### Option B — Mêmes pages, copiées dans le paquet et affichées par `vk --guide [SUJET]`

- Avantages : guide lisible hors ligne, comme les fiches (ADR-0268).
- Inconvénients : une option et une copie de plus à tenir ; un guide de plusieurs pages se lit mal au terminal ; ce qui doit être lu hors ligne (mentions, conservation, fiches) l'est déjà.

### Option C — Un seul long document

- Avantages : un fichier à tenir.
- Inconvénients : difficile à parcourir ; une question (lire un rapport) se perd dans les autres (installation, RGPD).

## Décision

Option A. `docs/utilisateur/` : `README.md` (sommaire), `mentions.md`, `utiliser-l-outil.md`, `lire-un-rapport.md`, `ce-que-l-outil-ne-peut-pas-affirmer.md`, `donnees-et-traces.md`, `glossaire.md`, chacune avec son statut et son historique. `tests/test_documentation_utilisateur.py` vérifie :

- les pages attendues, liées depuis le sommaire, et leurs liens relatifs ;
- chaque option citée existe, chaque option de l'outil est décrite dans `utiliser-l-outil.md` ;
- repris mot pour mot de l'outil : les mentions (`mentions.md`), l'énoncé de la conservation (`donnees-et-traces.md`, ADR-0264), les codes de sortie de `vk --help` (ADR-0289), chaque motif de refus et chaque restriction manquante (`utiliser-l-outil.md`), chaque raison d'analyse non menée (`lire-un-rapport.md`), chaque terme du glossaire du rapport avec sa définition (`glossaire.md`) ;
- aucune tournure de certitude dans le guide et le `README.md` du dépôt (NF-14).

## Raisons

- Option A retenue : elle répond au livrable sans changer l'outil plus que les mentions ne l'exigent, et le test empêche le guide de dériver de l'outil.
- Option B écartée : les textes qui doivent être lus au moment de l'analyse sont déjà dans l'outil (`--mentions`, `--conservation`, `--fiche`) ; le reste se lit avant ou après, sur la forge.
- Option C écartée : le guide répond à des questions distinctes, lues à des moments distincts.
- Faits propres aux systèmes : pris des pages officielles lues le 2026-11-30 (Microsoft pour PowerShell et PSReadLine, zsh) et du manuel de Bash 5.2 installé sur le poste, cités dans les pages ; ce qui n'a pas pu être vérifié (encodage employé par PowerShell pour relire la sortie d'un programme externe) est dit non vérifié.

## Conséquences

- Toute option ajoutée à `vk`, tout motif de refus, toute raison d'analyse non menée ou tout terme du glossaire du rapport doit être reporté au guide, sous peine d'échec du test.
- Le guide décrit l'installation depuis le dépôt : à récrire quand une version contenant l'analyse sera publiée sur PyPI.
- Le glossaire utilisateur est tiré du glossaire du projet (ADR-0021, A-10) ; les deux restent distincts.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

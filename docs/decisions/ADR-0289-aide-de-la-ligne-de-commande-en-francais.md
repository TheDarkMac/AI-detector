# ADR-0289 — Aide de la ligne de commande en français, codes de sortie compris ; erreurs de syntaxe d'argparse en anglais

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; mise en œuvre précisée par l'assistant
- **Tâche** : T103
- **Exigences liées** : NF-11 ; ADR-0020 (interface en français), ADR-0075, ADR-0112, ADR-0258 ; limites relevées par T90 (`docs/verification/accessibilite.md`)

## Contexte

T90 a relevé deux limites de `vk --help`, laissées à T103 : les codes de sortie ne sont décrits que dans le module `cli` ; ce qu'écrit `argparse` lui-même (« usage: », « positional arguments », « options: », « show this help message and exit », « show program's version number and exit », « error: » et les messages d'erreur de syntaxe) reste en anglais, Python ne livrant pas sa traduction.

## Options envisagées

### Option A — Titres, aide de `-h` et `--version`, préfixes et codes de sortie en français ; messages de syntaxe en anglais (recommandée)

- Avantages : tout ce que l'utilisateur lit en premier est en français ; les codes de sortie sont dans l'aide ; peu de code, qui ne dépend pas des messages internes d'argparse.
- Inconvénients : une erreur de syntaxe mêle un préfixe français et un message anglais.

### Option B — Tout traduire, messages d'erreur compris

Sous-classe d'`ArgumentParser` qui remplace chaque gabarit de message d'argparse par sa traduction.

- Avantages : aucune phrase anglaise.
- Inconvénients : les gabarits sont internes à argparse et changent d'une version de Python à l'autre (3.12 à 3.14 testées) : une traduction manquante passerait inaperçue, ou casserait un message.

### Option C — Outil inchangé, tout dans le guide

- Avantages : aucun code.
- Inconvénients : l'aide reste en partie en anglais, et les codes de sortie hors de l'outil.

## Décision

Option A, dans `cli.py` :

- l'analyseur est créé sans l'aide automatique (`add_help=False`) ; deux groupes titrés « arguments » et « options » portent toutes les options (les groupes par défaut d'argparse, vides, ne s'affichent pas) ; `-h`/`--help` (`action="help"`) et `--version` (`action="version"`) y sont ajoutés avec une aide en français ;
- le formateur hérite de `RawDescriptionHelpFormatter` : la description et l'épilogue sont écrits tels quels, coupés à la main à moins de 80 colonnes ; sa méthode `add_usage` donne le préfixe « utilisation : » ;
- `error` est remplacée : utilisation, puis « voight-kampff : erreur : » suivi du message, code 2 ; les messages de l'outil sont en français, ceux d'argparse en anglais ;
- l'épilogue donne les codes de sortie de l'analyse, de `--comparer` et de `--verifier-journal`, puis renvoie à `vk --mentions` et au guide de l'utilisateur ;
- ces textes sont dans `textes.toml`, table `[aide]` (ADR-0020) ; le guide reprend le bloc des codes mot pour mot (test, ADR-0286), et liste les messages d'argparse les plus courants avec leur sens.

## Raisons

- Option A retenue : elle traite les deux limites de T90 sans dépendre des messages internes d'argparse.
- Option B écartée : fragile à chaque version de Python ; le guide explique les quatre messages les plus courants.
- Option C écartée : l'aide est le premier texte que lit l'utilisateur.
- `add_usage` n'est pas une méthode documentée d'argparse ; sa signature est la même de Python 3.12 à 3.14, et un test vérifie le préfixe sur chaque version de la CI.

## Conséquences

- Les deux-points des titres de groupe sont ajoutés par argparse : les titres finissent par une espace pour donner « arguments : » et « options : », comme en français.
- Un nouveau code de sortie doit être ajouté à l'épilogue et au guide.
- `docs/verification/accessibilite.md` : la limite des codes de sortie est levée ; celle des messages d'argparse reste, réduite au message lui-même.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

# Utiliser l'outil

> Statut : **v1.0**, proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique (§11).
> Décisions : [ADR-0286](../decisions/ADR-0286-guide-de-l-utilisateur-dans-docs.md), [ADR-0289](../decisions/ADR-0289-aide-de-la-ligne-de-commande-en-francais.md) ; chaque comportement décrit renvoie à sa décision.

Voight-Kampff est une commande de terminal, installée sous deux noms, `voight-kampff` et `vk`. Ce guide écrit `vk`. `vk --help` en résume les options et les codes de sortie.

## 1. Installer

Aucune version publiée ne contient encore l'analyse : le paquet `voight-kampff-forensics` n'est sur PyPI que sous une pré-version qui réserve son nom (`0.1.0.dev0`). L'outil s'installe donc depuis le dépôt, sur sa branche `detector`, comme le décrit [`CONTRIBUTING.md`](../../CONTRIBUTING.md) :

1. Installer [uv](https://docs.astral.sh/uv/), version 0.13.5 (celle de l'intégration continue), et Git.
2. Récupérer le dépôt et passer sur sa branche `detector` :

   ```bash
   git clone https://github.com/TheDarkMac/AI-detector.git
   cd AI-detector
   git switch detector
   ```

3. Installer l'environnement depuis le verrou, qui fixe chaque dépendance et son empreinte :

   ```bash
   uv sync --locked
   ```

4. Lancer l'outil par uv, depuis ce dossier :

   ```bash
   uv run vk --help
   ```

Python 3.12 ou ultérieur est requis. L'intégration continue teste l'outil sous Linux, macOS et Windows, avec Python 3.12, 3.13 et 3.14 ; l'isolation diffère selon le système (§9).

## 2. Analyser un fichier

```bash
vk photo.jpg
vk photo.jpg document.pdf
```

Chaque fichier est analysé indépendamment des autres, dans un processus de travail ouvert pour lui seul ([ADR-0015](../decisions/ADR-0015-lots-flux-et-anteriorite.md), [ADR-0028](../decisions/ADR-0028-niveau-d-isolation.md)). Le terminal affiche, pour chacun, un résumé repéré par son rang (`[1/2]`) : format réel, concordance de l'extension, parties du fichier, isolation, techniques appliquées, marquages recherchés, nombre de preuves, d'indices par direction et par niveau, d'informations neutres et d'analyses non menées, contrôle avant publication, versions du catalogue et de la liste de confiance. Viennent ensuite l'avertissement, puis ce que l'outil a gardé (§8 de [Données et traces](donnees-et-traces.md)).

Le résumé ne donne pas le détail des constats : pour les lire, écrivez les rapports.

```bash
vk --rapport rapports photo.jpg document.pdf
```

`--rapport DOSSIER` écrit, pour chaque fichier, un rapport HTML autonome et un rapport JSON, nommés par le rang du fichier dans la commande : `1.html` et `1.json`, `2.html` et `2.json`. Le dossier est créé au besoin, pas ses dossiers parents ; s'il contient déjà l'un de ces noms, la commande s'arrête sans rien écrire (code 2) : aucun rapport n'est jamais écrasé ([ADR-0092](../decisions/ADR-0092-ecriture-des-rapports.md)). Le rapport HTML s'ouvre dans un navigateur, sans réseau ; sa lecture est décrite dans [Lire un rapport](lire-un-rapport.md).

Les données qui peuvent identifier une source (nom du fichier, empreinte, auteurs, numéros de série, coordonnées GPS, lieux, textes libres, contenu) sont masquées, au terminal comme dans les rapports. `--reveler CATEGORIE` en montre une catégorie ; l'option se répète, et le rapport l'annonce en tête ([ADR-0093](../decisions/ADR-0093-levee-du-masquage.md)). Catégories : `metadonnee_nominative`, `numero_de_serie`, `gps`, `lieu`, `texte_libre`, `nom_de_fichier`, `empreinte`, `contenu`. Ne levez le masquage que pour ce dont vous avez besoin, et vérifiez à qui vous transmettez un rapport démasqué.

## 3. Analyser un texte

```bash
vk --texte
```

`--texte` lit le texte sur l'entrée standard, au lieu d'un fichier : collez-le, puis tapez Ctrl-D (Ctrl-Z puis Entrée sous Windows) ([ADR-0233](../decisions/ADR-0233-saisie-du-texte-colle.md)). Il s'emploie sans fichier ; avec `--rapport`, son rapport s'écrit `1.html` et `1.json`. Le texte doit être en UTF-8, de 16 Mio au plus.

Un terminal peut changer un texte collé avant de le passer à l'outil (fins de ligne, caractères invisibles retirés), et l'outil analyse les octets qu'il reçoit. Pour analyser un texte tel qu'il est écrit, enregistrez-le dans un fichier et analysez ce fichier :

```bash
vk texte.txt
```

Un fichier de texte est reconnu à son contenu, comme tout autre format. Sous Linux et macOS, une redirection depuis un fichier passe aussi ses octets sans changement : `vk --texte < texte.txt`.

Sous Windows, PowerShell encode le texte qu'il envoie par un tube (`|`) à un programme externe selon sa variable `$OutputEncoding` (page [about_Character_Encoding](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding) de Microsoft). D'après la page [about_Preference_Variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_preference_variables) de Microsoft, lue le 2026-11-30, elle vaut par défaut un encodage UTF-8 sous PowerShell 7, et un encodage ASCII sous Windows PowerShell 5.1 ([version 5.1 de la page](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_preference_variables?view=powershell-5.1)). Avec Windows PowerShell 5.1, un texte non ASCII passé par un tube arrive donc abîmé, ou il est refusé comme illisible. Dans tous les cas, analyser le fichier lui-même (`vk texte.txt`) évite toute conversion.

## 4. Commandes et options

`vk --help` liste toutes les options. Celles qui ne s'emploient qu'avec d'autres, ou seules, le disent ; une combinaison invalide arrête la commande avec un message et le code 2.

### Consulter l'outil

| Option | Effet |
| --- | --- |
| `-h`, `--help` | Affiche l'aide, codes de sortie compris. `vk` sans argument l'affiche aussi. |
| `--version` | Affiche la version de l'outil. |
| `--modules` | Liste les modules d'analyse livrés, avec leur version. |
| `--regles` | Affiche la version, la date et l'empreinte du catalogue de règles employé, ses règles et les marquages qu'il recherche ([ADR-0175](../decisions/ADR-0175-marquages-au-catalogue.md)). |
| `--regle IDENTIFIANT` | Affiche tout d'une règle : conditions et seuils, limites connues, évaluation ; répétable, seule ou avec `--catalogue` ([ADR-0269](../decisions/ADR-0269-detail-d-une-regle-par-vk-regle.md)). |
| `--fiche MODULE` | Affiche la fiche technique d'un module livré : principe, taux d'erreur mesurés, limites connues ; seule ([ADR-0268](../decisions/ADR-0268-fiches-livrees-dans-le-paquet.md)). |
| `--conservation` | Dit où et combien de temps l'outil garde ce qu'il lit et écrit, et ce qui lui échappe ; seule ([ADR-0264](../decisions/ADR-0264-affichage-de-la-conservation-au-terminal.md)). |
| `--mentions` | Affiche les [mentions d'usage et d'avertissement](mentions.md) ; seule ([ADR-0287](../decisions/ADR-0287-mentions-au-rapport-et-par-vk-mentions.md)). |

### Analyser

| Option | Effet |
| --- | --- |
| `FICHIER...` | Fichiers à analyser, chacun indépendamment des autres (§2). |
| `--texte` | Analyse le texte lu sur l'entrée standard, sans fichier (§3). |
| `--rapport DOSSIER` | Écrit les rapports HTML et JSON de chaque fichier dans ce dossier, sans rien écraser (§2). |
| `--reveler CATEGORIE` | Montre une catégorie de données identifiantes ; répétable (§2). |
| `--desactiver MODULE` | N'exécute pas ce module ; répétable. Le rapport le porte en analyse non menée, de même que les modules qui en dépendent ([ADR-0063](../decisions/ADR-0063-desactivation-et-liste-des-modules.md)). Les noms sont ceux de `vk --modules`. |
| `--catalogue DOSSIER` | Remplace le catalogue de règles livré par celui de ce dossier, en entier ; le rapport l'annonce en tête, ses constats dépendant de règles que le projet n'a pas relues ([ADR-0086](../decisions/ADR-0086-catalogue-fourni-par-l-utilisateur.md)). |
| `--confiance DOSSIER` | Remplace de même la liste de confiance C2PA livrée, celle des signataires reconnus ; le rapport l'annonce ([ADR-0171](../decisions/ADR-0171-liste-de-confiance-au-rapport.md)). |

### Comparer deux rapports

```bash
vk --comparer premier/1.json second/1.json
```

`--comparer RAPPORT_A RAPPORT_B` compare deux rapports JSON du même fichier, à la date de l'analyse et au nom près ([ADR-0112](../decisions/ADR-0112-comparaison-de-deux-rapports.md)). Elle dit si leurs résultats sont identiques, et si la garantie de reproductibilité s'applique : même fichier (empreintes égales), même extension, mêmes versions de l'outil, de Python, du catalogue et des dépendances, aucune analyse interrompue ([ADR-0023](../decisions/ADR-0023-reproductibilite.md)). Elle liste au plus 50 écarts, par leur chemin dans le rapport et leur nature (condition de la garantie, environnement, résultat), jamais leur valeur.

Une empreinte masquée ne se compare pas : les deux fichiers ne sont alors pas établis comme identiques, et la garantie ne s'applique pas. Pour comparer sous garantie, écrivez les deux rapports avec `--reveler empreinte`. Elle s'emploie seule, ou avec `--journal`.

### Garder une trace

| Option | Effet |
| --- | --- |
| `--journal FICHIER` | Tient un journal de conservation dans ce fichier : une entrée par fichier analysé, refus, rapport écrit ou rapport comparé, sans nom de fichier. Avec une analyse ou `--comparer`. Ce qu'il vaut : §4 de [Données et traces](donnees-et-traces.md). |
| `--qui NOM` | Nom inscrit à chaque entrée du journal, déclaré, non vérifié ; avec `--journal`. |
| `--verifier-journal FICHIER` | Vérifie la chaîne d'un journal ; seule. |
| `--horodater URL` | Fait horodater chaque rapport écrit par l'autorité RFC 3161 de cette adresse, que vous choisissez ; avec `--rapport`. Ce qu'elle reçoit et comment vérifier un jeton : §5 de [Données et traces](donnees-et-traces.md). |

## 5. Refus

Un fichier refusé n'a aucun résultat : le terminal l'écrit sur l'erreur standard, `refusé :` suivi du motif, sans citer son nom ni son chemin ([ADR-0075](../decisions/ADR-0075-soumission-et-refus.md)). Les autres fichiers de la commande sont analysés ; la commande finit avec le code 1.

| Motif affiché | Cause | Que faire |
| --- | --- | --- |
| fichier illisible | Le système refuse de l'ouvrir ; son message suit. | Vérifier le chemin et les droits de lecture. |
| pas un fichier régulier (dossier, périphérique, tube) : seul un fichier régulier est analysé | Dossier, périphérique ou tube nommé. | Désigner le fichier lui-même. |
| fichier vide : aucun format à identifier | Taille nulle. | — |
| fichier trop volumineux : l'outil analyse au plus 1 Gio | Plus de 1 Gio ([ADR-0077](../decisions/ADR-0077-valeurs-des-limites.md)). | — |
| format non reconnu : il n'est pas dans le périmètre de l'outil | Aucun format reconnu à son contenu. | Vérifier que le fichier n'est pas corrompu ou chiffré. |
| format hors du périmètre de l'outil | Formats reconnus, nommés, mais aucun que l'outil analyse. | — |
| le fichier a changé pendant l'analyse : son empreinte n'est plus la même, aucun résultat n'est livré | Le fichier a été modifié pendant sa lecture (téléchargement en cours, synchronisation). | Attendre qu'il soit complet, ou en analyser une copie. |
| analyse arrêtée avant l'identification du format | Le processus de travail s'est arrêté avant d'avoir lu le format ; la raison suit. | Relancer ; si cela se répète, le signaler. |
| texte collé vide : rien à analyser | `--texte` n'a rien reçu. | — |
| texte collé trop long : l'outil en analyse au plus 16 Mio ; enregistrez-le dans un fichier | Plus de 16 Mio sur l'entrée standard. | Analyser un fichier. |
| texte collé illisible : UTF-8 attendu | Le texte reçu n'est pas de l'UTF-8 (§3). | Analyser le fichier lui-même. |

## 6. Limites de l'outil

Deux familles de limites arrêtent une analyse, sans jamais arrêter l'outil ([ADR-0076](../decisions/ADR-0076-limites-comptees-et-limites-du-systeme.md)) :

- **Limites comptées** : taille décompressée, nombre d'objets, dimensions, imbrication, nombre de résultats. Elles se comptent dans le fichier, et un fichier les dépasse sur toutes les machines. La technique concernée s'arrête et figure en analyse non menée (« Une limite de l'outil (taille, décompression, nombre d'objets) a été atteinte ») ; le rapport reste reproductible.
- **Limites du système** : 2 Gio de mémoire et 120 secondes par fichier ([ADR-0077](../decisions/ADR-0077-valeurs-des-limites.md)). Le délai se mesure en temps écoulé et dépend de la charge du poste. Une analyse qui les dépasse est **interrompue** : le rapport l'annonce en tête, ses résultats sont partiels et hors garantie de reproductibilité. Relancer l'analyse sur un poste moins chargé peut l'aboutir.

## 7. Codes de sortie

Le code de sortie dit si la commande a réussi ; un script peut le lire. Ce bloc est celui de `vk --help` :

```text
codes de sortie :
  0  analyse : chaque fichier analysé, même partiellement, et ses rapports
     écrits ; --comparer : résultats identiques ; --verifier-journal :
     journal cohérent
  1  analyse : au moins un fichier refusé, ou un rapport, un horodatage ou
     une entrée du journal non écrits ; --comparer : résultats différents ;
     --verifier-journal : journal rompu
  2  commande invalide ; catalogue ou liste de confiance invalides ; rapport
     ou jeton qui existe déjà ; --comparer : rapport illisible ou invalide ;
     --verifier-journal : fichier qui n'est pas un journal
```

Une entrée du journal qui ne s'écrit pas arrête la commande, avec le code 1 : rien n'est montré sans être journalisé ([ADR-0261](../decisions/ADR-0261-contenu-et-chaine-du-journal.md)).

## 8. Aide et messages

L'aide est en français. Les messages qu'écrit la bibliothèque `argparse` de Python pour une erreur de syntaxe restent en anglais, Python ne livrant pas leur traduction ([ADR-0289](../decisions/ADR-0289-aide-de-la-ligne-de-commande-en-francais.md)) ; ils suivent le préfixe `voight-kampff : erreur :`. Les plus courants :

| Message | Sens |
| --- | --- |
| `unrecognized arguments: …` | Option inconnue, ou mal écrite. |
| `argument --fiche: expected one argument` | Une option attend une valeur, absente. |
| `argument --reveler: invalid choice: …` | Valeur hors de la liste permise ; la liste suit. |
| `argument --comparer: expected 2 arguments` | `--comparer` attend deux rapports. |

Les autres messages d'erreur, ceux de l'outil, sont en français.

## 9. Isolation selon le système

Chaque fichier est lu par un processus de travail qui se retire, avant de lire le premier octet, le réseau, l'accès aux autres fichiers et le lancement de programmes ([ADR-0028](../decisions/ADR-0028-niveau-d-isolation.md), [ADR-0035](../decisions/ADR-0035-systemes-et-mecanismes-d-isolation.md)). Le rapport en donne l'état à la rubrique Isolation : « complète », ou « réduite » avec ce qui manque, aussi annoncé en tête.

| Système | Isolation | Ce qui peut manquer |
| --- | --- | --- |
| Linux | Complète avec un noyau qui offre Landlock et seccomp | Sans Landlock : lecture d'autres fichiers et écriture sur le disque non bloquées ; avec une version ancienne de Landlock : écriture non bloquée. |
| macOS | Complète, par le profil Seatbelt du système ; la mémoire est surveillée par le processus principal | Ce que le système refuserait d'appliquer, que le rapport nomme. |
| Windows | **Toujours réduite** ([ADR-0081](../decisions/ADR-0081-restrictions-sous-windows.md)) | Réseau non bloqué, lecture d'autres fichiers non bloquée, vidage de la mémoire sur le disque possible en cas de plantage. |

Sous Windows, ou dès que le rapport annonce une isolation réduite, un fichier piégé qui exploiterait une faille d'une bibliothèque de lecture aurait plus de prise sur le poste. Pour un fichier qui peut viser votre poste, reçu d'une source hostile par exemple, analysez-le dans une machine virtuelle ou un conteneur sans accès à vos données ([RR-02 du modèle de menace](../modele-de-menace/modele-de-menace.md)). Le projet ne fournit pas encore de configuration de conteneur vérifiée.

Les libellés de ce qui manque, au rapport :

- réseau non bloqué ;
- écriture sur le disque non bloquée ;
- lecture d'autres fichiers non bloquée ;
- lancement de programmes non bloqué ;
- mémoire non limitée par le système ;
- temps de calcul non limité par le système ;
- vidage de la mémoire sur le disque possible en cas de plantage.

## 10. Lire la sortie de l'outil ailleurs que dans le terminal

Quand sa sortie est redirigée vers un fichier ou un tube, l'outil l'écrit en UTF-8, quel que soit l'encodage du poste ([ADR-0238](../decisions/ADR-0238-sortie-redirigee-en-utf8.md)). Sous PowerShell, la sortie d'un programme externe est relue par PowerShell avant d'être écrite ou passée à la suite ; l'encodage qu'il emploie pour la relire n'est pas donné par les pages de Microsoft lues le 2026-11-30, et n'a pas été vérifié. Pour garder un résultat exact, écrivez les rapports (`--rapport`) : l'outil les écrit lui-même, en UTF-8, sans passer par le terminal.

## 11. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T103 |

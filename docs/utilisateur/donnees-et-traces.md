# Données et traces

> Statut : **v1.0**, proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique (§8).
> Décisions : conservation affichée, [ADR-0264](../decisions/ADR-0264-affichage-de-la-conservation-au-terminal.md) à [ADR-0266](../decisions/ADR-0266-ce-qui-echappe-a-l-outil.md) ; journal et horodatage, [ADR-0260](../decisions/ADR-0260-activation-du-journal-de-conservation.md) à [ADR-0263](../decisions/ADR-0263-reponse-de-l-autorite-et-date-non-certifiee.md) ; RGPD, [ADR-0267](../decisions/ADR-0267-analyse-des-traitements-rgpd.md).

Les fichiers à vérifier sont souvent sensibles : ils peuvent désigner une source, et contenir des données sur des personnes. Cette page dit ce que l'outil en garde, ce que valent le journal de conservation et l'horodatage, ce qui vous revient au regard du RGPD, et comment limiter les traces que laissent, hors de l'outil, le shell et le système.

## 1. Ce que l'outil garde

Par défaut, rien : aucune copie, aucun cache, aucun historique, aucune télémétrie, aucune requête sur le réseau. `vk --conservation` affiche l'énoncé complet, repris ici mot pour mot (un test le vérifie) :

> Fichier analysé : lu là où il se trouve, jamais modifié ni copié sur le disque. Son contenu n'existe que dans la mémoire du processus de travail ouvert pour lui seul, qui se termine avec son analyse. Rien n'en est gardé ensuite : ni copie, ni cache, ni historique, ni télémétrie.
>
> Texte collé (--texte) : lu sur l'entrée standard, en mémoire seulement ; rien n'en est gardé.
>
> Rapports (--rapport DOSSIER) : écrits seulement si vous le demandez, dans le dossier que vous nommez, jamais écrasés ; sous Linux et macOS, lisibles par leur seul propriétaire. Ils y restent jusqu'à ce que vous les supprimiez : l'outil ne les efface pas, ne les relit que pour --comparer et ne les envoie nulle part. Leurs données identifiantes sont masquées, sauf --reveler.
>
> Jetons d'horodatage (--horodater URL) : écrits à côté des rapports et gardés de même. L'autorité que vous choisissez reçoit l'empreinte de chaque rapport, avec votre adresse et l'heure de la demande, et la garde selon sa propre politique, que l'outil ne connaît pas.
>
> Journal de conservation (--journal FICHIER) : tenu seulement si vous le demandez, dans le fichier que vous nommez ; sous Linux et macOS, lisible par son seul propriétaire. Il garde l'empreinte des fichiers analysés et des rapports, sans leur nom, avec la date et le nom déclaré par --qui, jusqu'à ce que vous le supprimiez.
>
> Rien d'autre ne quitte le poste : l'outil ne fait aucune autre requête sur le réseau. Le processus de travail est privé de réseau et d'écriture sur le disque quand son isolation est complète ; sinon, le rapport dit ce qui lui manque (rubrique Isolation).
>
> Hors de l'outil : l'historique de votre shell et le défilement du terminal gardent les commandes tapées, noms de fichier compris, et ce que l'outil affiche ; le système peut écrire la mémoire sur le disque (fichier d'échange, mise en veille prolongée) ; d'autres logiciels peuvent copier les rapports écrits (sauvegarde, synchronisation, indexation). Rien de cela ne dépend de l'outil, qui ne peut ni le voir ni l'empêcher.

À la fin de chaque analyse ou comparaison, un bloc « Conservation des données » rappelle ce que la commande a lu et écrit, et où. Le rapport HTML porte une rubrique de même nom, sans chemin.

## 2. Les rapports

- Ils sont écrits seulement sur `--rapport DOSSIER`, dans ce dossier, et y restent jusqu'à ce que vous les supprimiez. L'outil ne les efface jamais.
- Sous Linux et macOS, ils sont lisibles par leur seul propriétaire. Sous Windows, leurs droits sont ceux que le dossier donne à ce qu'il contient : l'outil ne les restreint pas.
- Ils ne sont pas chiffrés : protégez le dossier comme le fichier analysé (§7).
- Leurs données identifiantes sont masquées, sauf `--reveler`. Un rapport démasqué peut désigner une source : ne le transmettez qu'à qui en a besoin.

## 3. Le fichier analysé

Il est lu là où il se trouve, sans être copié ni modifié. Sa protection avant et après l'analyse vous revient : canal par lequel vous l'avez reçu, stockage, effacement (H4 du [modèle de menace](../modele-de-menace/modele-de-menace.md)).

## 4. Le journal de conservation

`--journal FICHIER` tient, dans le fichier que vous nommez, une entrée par fichier analysé, refus, rapport écrit et rapport comparé ([ADR-0261](../decisions/ADR-0261-contenu-et-chaine-du-journal.md)). Chaque entrée porte sa date, l'événement, l'empreinte SHA-256 du fichier ou du rapport, le nom déclaré par `--qui` s'il est donné, et l'empreinte de l'entrée précédente : c'est la chaîne. Il ne porte aucun nom de fichier ni chemin.

Ce qu'il vaut :

- il permet de montrer, plus tard, quels fichiers ont été analysés et quels rapports écrits, dans quel ordre, et de vérifier qu'un fichier ou un rapport est bien celui du journal, par son empreinte ;
- il n'est **pas probant** : ses dates sont celles de l'horloge du poste, que son utilisateur peut régler ; « qui » est déclaré, non vérifié ;
- une modification se détecte, sans s'empêcher : qui a le fichier peut le récrire en entier, changer la dernière entrée, ou supprimer les dernières entrées, sans rompre la chaîne. Pour qu'une suppression finale se voie, notez ailleurs, à chaque usage, le nombre d'entrées et la date de la dernière, que donne la vérification ;
- une commande lancée sans `--journal` n'y figure pas.

Ce qu'il révèle : à qui détient l'original d'un fichier, son empreinte suffit à confirmer que vous l'avez eu. Gardez le journal comme les rapports.

```bash
vk --verifier-journal journal.jsonl
```

La vérification dit si la chaîne est cohérente (code 0), avec le nombre d'entrées et les dates de la première et de la dernière, rompue (code 1, avec le numéro de l'entrée), ou si le fichier n'est pas un journal (code 2).

## 5. L'horodatage

`--horodater URL`, avec `--rapport`, fait horodater chaque rapport écrit par une autorité d'horodatage RFC 3161 que vous choisissez ; l'outil n'en propose aucune ([ADR-0262](../decisions/ADR-0262-horodatage-de-chaque-fichier-de-rapport.md)). L'autorité reçoit l'empreinte du rapport, rien d'autre du rapport ni du fichier analysé ; elle voit aussi votre adresse sur le réseau et l'heure de la demande, et garde ce qu'elle reçoit selon sa propre politique. Choisissez-la d'après sa localisation et cette politique.

Sa réponse, le jeton, s'écrit à côté du rapport : `1.json.tsr` pour `1.json`. Ce qu'il atteste : que ce rapport existait à l'heure donnée par l'autorité. Il n'atteste pas que son contenu est juste.

L'outil vérifie que le jeton répond à sa demande, mais pas la signature de l'autorité ([ADR-0263](../decisions/ADR-0263-reponse-de-l-autorite-et-date-non-certifiee.md)). Pour la vérifier, avec OpenSSL :

```bash
openssl ts -verify -data rapports/1.json -in rapports/1.json.tsr -CAfile certificat-de-l-autorite.pem
```

Le certificat à donner à `-CAfile` est celui de l'autorité de certification de l'autorité d'horodatage, que celle-ci publie, en général sur la page où elle donne son adresse. Téléchargez-le depuis son site, en HTTPS ; si l'enjeu le demande, comparez son empreinte à celle qu'elle publie par un autre canal. L'outil demande à l'autorité de joindre son certificat au jeton ; si la vérification réclame un certificat intermédiaire absent du jeton, donnez-le par `-untrusted` (page `openssl-ts` d'OpenSSL).

## 6. Ce qui vous revient au regard du RGPD

En traitement local, le projet ne reçoit aucune de vos données : c'est vous qui traitez celles des fichiers et des rapports. L'[analyse des traitements](../verification/donnees-personnelles.md) (§5) les détaille ; en résumé, il vous revient de :

- fonder vos traitements sur une base légale (article 6 du RGPD) et informer les personnes concernées (articles 13 et 14), selon les dérogations que l'article 85 prévoit pour le journalisme et qui s'appliquent à vous ;
- ne pas réemployer les rapports à une autre fin sans base légale ;
- ne lever le masquage que pour la catégorie nécessaire, et ne transmettre un rapport démasqué qu'à qui en a besoin ;
- ne pas tenir une métadonnée pour vraie parce qu'elle est au rapport : l'outil la reproduit telle qu'elle est écrite ;
- fixer la durée de conservation des rapports et du journal, et les supprimer à son terme ;
- protéger le poste et ses sauvegardes (§7) ;
- choisir une autorité d'horodatage dont la localisation et la politique conviennent à votre usage ;
- répondre aux demandes des personnes sur les rapports et le journal que vous gardez ;
- tenir votre registre des activités de traitement et, si elle est requise, mener l'analyse d'impact.

Ce résumé n'est pas un avis juridique ([ADR-0020](../decisions/ADR-0020-langue-et-cadre-legal.md)).

## 7. Limiter les traces hors de l'outil

L'outil ne voit pas ce que gardent le shell, le terminal et le système, et ne peut pas l'empêcher ([ADR-0266](../decisions/ADR-0266-ce-qui-echappe-a-l-outil.md)). Voici comment limiter les plus courantes ; aucune de ces mesures n'efface ce qui a déjà été écrit.

### Historique du shell

Le shell garde les commandes tapées, noms de fichier et de dossier compris.

| Shell | Ce qu'il garde | Pour ne pas garder une commande |
| --- | --- | --- |
| Bash | `~/.bash_history` par défaut (variable `HISTFILE`) | Avec `HISTCONTROL=ignorespace` (ou `ignoreboth`), une ligne qui commence par une espace n'est pas gardée : tapez une espace avant `vk`. Page de manuel de Bash, `HISTCONTROL`. |
| Zsh | Le fichier nommé par sa variable `HISTFILE` | Avec `setopt HIST_IGNORE_SPACE`, une ligne qui commence par une espace est retirée de l'historique ; elle y reste jusqu'à la commande suivante ([options de zsh](https://zsh.sourceforge.io/Doc/Release/Options.html)). |
| PowerShell (PSReadLine) | Sous Windows, `$Env:APPDATA\Microsoft\Windows\PowerShell\PSReadLine\`, un fichier `…_history.txt` par hôte ; ailleurs, sous `$Env:XDG_DATA_HOME/powershell/PSReadLine/`, à défaut `$HOME/.local/share/powershell/PSReadLine/` | `Set-PSReadLineOption -HistorySaveStyle SaveNothing` : aucun fichier d'historique pour la session ([Set-PSReadLineOption](https://learn.microsoft.com/en-us/powershell/module/psreadline/set-psreadlineoption)). PSReadLine écarte de lui-même certaines lignes qui semblent contenir un secret, pas les noms de fichier. |

Pages lues le 2026-11-30 ; manuel de Bash 5.2.

### Défilement du terminal

La fenêtre du terminal garde ce que l'outil a affiché, rapports compris s'ils ont été écrits au terminal. Fermez-la après l'analyse d'un fichier sensible.

### Mémoire écrite sur le disque

Le système peut écrire la mémoire sur le disque (fichier d'échange, mise en veille prolongée), contenu du fichier analysé compris. Un disque chiffré en entier (FileVault sous macOS, BitLocker sous Windows, LUKS sous Linux) protège ce qui y est écrit, quand l'échange et la veille prolongée sont sur ce disque.

### Sauvegarde, synchronisation, indexation

D'autres logiciels peuvent copier ou lire les rapports écrits : sauvegarde, synchronisation vers un service en ligne, indexation pour la recherche du système. Écrivez les rapports et le journal dans un dossier qu'aucun service de synchronisation ne suit, dont les sauvegardes sont chiffrées, et que l'indexation du système exclut.

### Poste compromis

Si le poste est compromis, aucune de ces mesures ne tient, et l'outil non plus (RR-05 du modèle de menace).

## 8. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T103 |

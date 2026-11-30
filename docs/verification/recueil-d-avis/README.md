# Recueil d'avis de vérificateurs sur le prototype : protocole

> Statut : **v1.0**, proposée dans la PR de T105. Document vivant : toute modification est inscrite à l'historique (§9).

Le §10 du cahier demande de valider le besoin auprès d'utilisateurs réels. [ADR-0026](../../decisions/ADR-0026-validation-du-besoin.md) a retenu un recueil d'avis sur un prototype : quelques vérificateurs essaient l'outil, leurs avis sont consignés ici, et un changement de périmètre fait l'objet d'un nouvel ADR. Le périmètre de la V1 ([ADR-0012](../../decisions/ADR-0012-perimetre-v1.md)) reste provisoire jusque-là.

Le recueil se fait en deux temps ([ADR-0290](../../decisions/ADR-0290-recueil-d-avis-en-deux-temps.md)) : la PR de T105 livre ce protocole, ses documents et la trousse de séance ; TheDarkMac mène les séances ; le complément de T105 consigne les comptes rendus anonymisés, leur synthèse et les décisions qui en découlent.

| Document | Rôle |
| --- | --- |
| Ce protocole | Objet, participants, déroulé, données, suites |
| [Information et consentement](consentement.md) | Remis et signé avant la séance ; gardé hors du dépôt |
| [Guide de l'animateur](seance.md) | Préparation, déroulé minuté, tâches, grille des fichiers |
| [Questionnaire](questionnaire.md) | Rempli par le participant à la fin de la séance |
| [Gabarit de compte rendu](gabarit.md) | Un compte rendu anonymisé par participant |
| [Comptes rendus et synthèse](avis/README.md) | Ce que le complément de T105 publie |

**Ce document n'est pas un avis juridique.** Il décrit ce que le projet prévoit pour limiter les données collectées ; la qualification juridique du recueil et ses obligations ne sont pas établies ici ([ADR-0020](../../decisions/ADR-0020-langue-et-cadre-legal.md)).

## 1. Ce que le recueil cherche à savoir

1. **Le besoin** : les vérificateurs rencontrent-ils les fichiers que l'outil sait analyser (originaux, documents, images avec leurs métadonnées), ou surtout des copies dépouillées par les réseaux sociaux (A-15) ?
2. **La lecture du rapport** : distinguent-ils une preuve d'un indice, une déclaration non signée d'une signature vérifiée, une absence de constat d'une garantie (NF-14, principes P-03 et P-04) ? Commettent-ils une erreur grave, au sens d'[ADR-0026](../../decisions/ADR-0026-validation-du-besoin.md) : conclure « généré » ou « retouché » sur un fichier authentique ?
3. **Le périmètre** : quelles techniques, quels médias et quelles formes de l'outil leur manquent le plus, parmi celles écartées de la V1 ou candidates à la V2 ([découpage](../../00-plan/decoupage-taches.md), §4) ?
4. **L'usage** : la ligne de commande, l'installation, le rapport HTML leur conviennent-ils ?

Le recueil n'est pas l'étude d'usage du §8 du cahier : celle-ci reste hors V1, son protocole est à T104. Ses résultats ne sont pas des mesures : quelques avis orientent des décisions, ils ne valent pas statistique.

## 2. Participants

- **Profils** : ceux du public prioritaire, [ADR-0009](../../decisions/ADR-0009-public-cible.md) : journalistes, vérificateurs de faits ; juristes ou enquêteurs en second.
- **Nombre** : trois à six. Au moins deux journalistes ou vérificateurs de faits ; au plus deux juristes ou enquêteurs.
- **Recrutement** : par TheDarkMac, dans son réseau ou par une demande directe à une rédaction ou à un collectif de vérification. Aucune annonce publique ne collecte de candidatures.
- **Exclusions** : aucune personne qui a contribué au projet ; aucune personne mineure.
- **Contrepartie** : le protocole n'en prévoit pas. Si TheDarkMac en offre une, elle est dite dans l'information remise avant la séance.

## 3. Prototype et trousse

Le prototype est l'outil tel qu'il est sur `detector` à un commit fixé, construit en roue sur le poste de TheDarkMac et remis au participant avec une trousse de fichiers ; rien n'est publié sur PyPI ([ADR-0293](../../decisions/ADR-0293-prototype-en-roue-et-trousse-de-seance.md)). Pour chaque série de séances, depuis la racine du dépôt, sur le commit retenu :

```bash
uv build --wheel --out-dir dist/
```

```bash
uv run --locked python -m banc.recueil ../trousse-recueil --roue dist/voight_kampff_forensics-0.1.0.dev0-py3-none-any.whl
```

La commande construit la trousse dans un dossier absent ou vide, puis analyse chacun de ses fichiers et échoue si l'un ne porte pas les règles que lui prête la [grille de l'animateur](seance.md#4-grille-des-fichiers). La trousse contient :

| Élément | Contenu |
| --- | --- |
| `fichiers/` | Huit fichiers d'essai aux noms neutres, `f01` à `f08`, tirés de `tests/donnees/` ou signés à la construction (manifeste C2PA d'essai) |
| `confiance/` | Liste de confiance C2PA qui ne reconnaît que l'autorité d'essai créée pour la trousse |
| `roue/` | La roue du prototype |
| `LISEZ-MOI.txt` | Notice du participant : installation, commande d'analyse, date limite d'emploi |
| `EMPREINTES.txt` | Empreinte SHA-256 de chaque fichier de la trousse (vérifiable par `sha256sum -c EMPREINTES.txt`) |

Le certificat de l'autorité d'essai expire trente jours après la construction : au-delà, la trousse est reconstruite. Le commit, l'empreinte de la roue et la date de construction sont notés dans chaque compte rendu ; une série de séances emploie une seule trousse.

Les fichiers de la trousse ne viennent d'aucune affaire réelle et ne contiennent aucune donnée sur une personne réelle : le signataire du manifeste C2PA d'essai et les auteurs déclarés sont fictifs.

## 4. Déroulé

Une séance guidée d'environ 45 minutes, en présence ou en visioconférence, un participant à la fois ([ADR-0291](../../decisions/ADR-0291-seance-guidee.md)). Le détail est dans le [guide de l'animateur](seance.md) :

1. accueil, rappel de l'information, consentement déjà signé (5 min) ;
2. installation de la roue sur le poste du participant, ou vérification qu'elle est faite (5 min) ;
3. tâches sur les fichiers de la trousse, en pensant à voix haute ; l'animateur observe et n'explique pas (25 min) ;
4. questionnaire écrit (10 min).

Le participant peut aussi analyser l'un de ses propres fichiers. L'animateur ne regarde ni ce fichier ni son rapport ; il note seulement ce que le participant dit de l'outil à cette occasion.

## 5. Données sur les participants

Fixé par [ADR-0292](../../decisions/ADR-0292-donnees-des-participants.md).

| Donnée | Où | Combien de temps |
| --- | --- | --- |
| Nom, moyen de contact, signature | Formulaire de consentement et échanges de TheDarkMac, hors du dépôt | Formulaire : tant que le compte rendu reste publié, pour pouvoir montrer le consentement ; contact : jusqu'à la relecture du compte rendu |
| Notes de l'animateur, questionnaire rempli | Chez TheDarkMac, hors du dépôt | Détruits dès que le compte rendu est relu par le participant et publié |
| Compte rendu anonymisé | Dépôt public, `avis/V-NN.md` | Durée de vie du dépôt, sauf retrait demandé |

- **Au dépôt** : un identifiant `V-01`, `V-02`… attribué dans l'ordre des séances ; le profil parmi ceux d'ADR-0009 ; l'ancienneté dans le métier par tranche ; le mois de la séance ; ce qui a été observé et répondu. Jamais : nom, employeur, rédaction, ville, adresse, numéro, ni aucun détail qui, joint aux autres, désignerait la personne dans un petit milieu.
- **Aucun enregistrement** sonore ou vidéo, aucune capture d'écran du poste du participant.
- **Citations** : mot pour mot seulement avec l'accord exprès du participant, coché sur le formulaire ; sinon, reformulées.
- **Relecture** : le participant reçoit son compte rendu avant publication et peut le corriger ou le refuser. Un compte rendu refusé n'est pas publié ; seule sa contribution à la synthèse, sans détail, peut l'être s'il l'accepte.
- **Retrait** : le participant peut retirer son consentement à tout moment, sans justification ; son compte rendu est alors retiré du dépôt par un commit. L'historique de Git en garde la trace : l'information remise avant la séance le dit.
- `tests/test_recueil.py` refuse un compte rendu qui porte une adresse électronique, un numéro de téléphone ou un profil hors de ceux d'ADR-0009.

## 6. Des avis aux décisions

1. Chaque compte rendu est publié dans `avis/`, relu par son participant.
2. Une fois les séances finies, une synthèse (`avis/README.md`) regroupe les avis par question du §1 : ce qui revient, ce qui diverge, les erreurs graves observées et sur quels fichiers.
3. Chaque demande qui changerait le périmètre de la V1 ou l'ordre des candidates V2 fait l'objet d'un ADR (ADR-0026), qui cite les comptes rendus. Une demande écartée l'est aussi, avec ses raisons.
4. Une erreur de lecture répétée d'un même constat donne une tâche ou un correctif du texte du rapport, de l'avertissement ou du guide de l'utilisateur.
5. Le périmètre V1 cesse d'être provisoire (§4 du découpage, ADR-0012) quand la synthèse et ses décisions sont mergées.

## 7. Ce que le recueil ne fait pas

- Il ne mesure pas la qualité des techniques : c'est le rôle du banc d'évaluation et de l'équipe rouge ([rapports d'évaluation](../evaluations/README.md), [équipe rouge](../equipe-rouge.md)).
- Il ne collecte aucun fichier des participants, ni aucun rapport qu'ils produisent.
- Il ne promet pas qu'une demande sera retenue.

## 8. Faisabilité et limites

- Quelques séances ne représentent pas le métier : les avis d'un petit nombre de personnes, choisies dans un réseau, peuvent toutes pencher du même côté. La synthèse le rappelle.
- L'animateur est l'auteur de l'outil : il peut, sans le vouloir, orienter le participant. Le guide fixe ce qu'il dit, et lui interdit d'expliquer un constat pendant les tâches.
- Les fichiers de la trousse sont fabriqués : ils montrent les cas que l'outil sait traiter, pas la variété des fichiers réels. La part libre de la séance (§4) et le questionnaire le compensent en partie.

## 9. Historique

| Date | Version | Modification | Origine |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T105 |

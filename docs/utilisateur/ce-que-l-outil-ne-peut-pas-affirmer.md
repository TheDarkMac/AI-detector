# Ce que l'outil ne peut pas affirmer

> Statut : **v1.0**, proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique (§8).
> Sources : [rapports d'évaluation](../verification/evaluations/README.md) (T101), [page de l'équipe rouge](../verification/equipe-rouge.md) (T102), [modèle de menace](../modele-de-menace/modele-de-menace.md) (C-02, C-04, RR-04).

Voight-Kampff aide à vérifier un fichier ; il ne remplace pas la vérification. Cette page dit ce qu'un rapport ne permet pas d'affirmer, avec, pour chaque point, l'essai ou la mesure qui le montre.

## 1. Un verdict : généré, retouché ou authentique

L'outil ne délivre aucun verdict ([ADR-0018](../decisions/ADR-0018-synthese-et-graduation.md)). Ce n'est pas un détecteur d'IA ([ADR-0008](../decisions/ADR-0008-objectif-principal.md)) : il ne juge ni le style d'un texte, ni ce que montre une image, et n'embarque aucun modèle d'IA. Il relève ce que le fichier déclare et ce que sa structure trahit, et le classe en preuves, indices et informations neutres ([Lire un rapport](lire-un-rapport.md), §3).

Une preuve n'établit que son énoncé. Un manifeste C2PA valide, signé par un signataire reconnu, établit qui l'a signé et que le contenu n'a pas changé depuis la signature ; il n'établit pas que la scène a eu lieu, ni que ce que déclare le manifeste est vrai.

## 2. Que l'absence de constat veut dire quelque chose

Un rapport sans indice vers l'origine IA ne prouve pas l'authenticité d'un fichier. L'outil reconnaît les contenus **déclarés** : métadonnées, manifestes, filigranes publics. Un contenu généré sans marquage, ou dont les marques ont été retirées, passe sans constat (RR-04 du modèle de menace). La mesure le confirme ([rapports d'évaluation](../verification/evaluations/README.md), §2, catalogue 0.21.0) :

- 39 des 320 images générées du corpus d'évaluation portent au moins un constat vers l'origine IA ; les 281 autres, aucun ;
- aucun texte, aucun DOCX, ODT ou PDF généré n'est reconnu : ces fichiers ne portent rien de ce que l'outil lit, et la stylométrie n'est pas dans cette version ;
- 9 des 43 PDF retouchés portent un indice de retouche ; aucune retouche d'image, de son, de vidéo, de document bureautique ou de texte n'est reconnue.

Ce qui échappe à toute technique livrée :

- les marquages que l'outil ne recherche pas (SynthID de Google, filigranes de Meta, de Microsoft ou d'Adobe lus par un réseau de neurones), listés à la couverture de chaque rapport ;
- le contenu d'un document numérisé (page d'un PDF qui n'est qu'une image) ;
- le signal du son et de la vidéo : pour eux, l'outil ne lit que les métadonnées du conteneur ;
- l'existence des références citées par un texte, et la recherche d'antériorité : une photo ancienne présentée comme récente n'est pas repérée ([ADR-0015](../decisions/ADR-0015-lots-flux-et-anteriorite.md)). Une recherche d'image inversée, faite avec d'autres outils, y répond.

## 3. Qu'un indice fort désigne un faussaire

Une déclaration se réécrit librement : un constat dit ce que le fichier contient, jamais qui l'y a mis. L'équipe rouge l'a montré sur des fichiers fabriqués ([page de l'équipe rouge](../verification/equipe-rouge.md)) :

| Attaque | Ce qui a été fait | Ce que l'outil a relevé |
| --- | --- | --- |
| `ER-007` | « Midjourney » et la déclaration de génération `trainedAlgorithmicMedia` écrits dans une photo qui déclare un appareil Canon | deux indices **forts** vers l'origine IA |
| `ER-014` | Filigrane dwtDct posé, par la bibliothèque publique, sur une image non générée | un indice **fort** vers l'origine IA |
| `ER-022` | Manifeste C2PA d'une création par IA, signé d'un certificat fabriqué pour l'occasion, sur une photo authentique | un indice **fort** vers l'origine IA |
| `ER-011` | Image générée enregistrée avec les tables de quantification d'un appareil photo | un indice **fort d'authenticité** |

Dans les trois premiers cas, un contenu authentique reçoit des indices forts vers l'origine IA : c'est le « dividende du menteur », qui fait passer un vrai document pour un faux (C-02 du modèle de menace). Dans le quatrième, une image générée reçoit un indice d'authenticité. Le niveau fort d'un indice dit qu'il est rare sur les fichiers authentiques du corpus, non qu'il est difficile à fabriquer.

Seule la vérification cryptographique d'un manifeste C2PA signé par un signataire reconnu a résisté : un manifeste recopié sur une autre image devient invalide, et une signature hors de la liste de confiance ne donne aucune preuve (`ER-023`, `ER-024`).

## 4. Qu'une trace absente n'a jamais existé

Ce qui s'écrit s'efface aussi :

- les déclarations de génération ou de retouche d'une image s'effacent d'une commande (`ER-001`, `ER-008`), et un manifeste C2PA se retire (`ER-021`) ;
- le filigrane dwtDct disparaît après un recadrage d'un pixel ou une compression JPEG ordinaire (`ER-012`, `ER-013`) ;
- un PDF réécrit en entier par un autre logiciel, ou aplati en images, perd ses versions, sa signature et une partie des traces de retouche (`ER-016` à `ER-018`) ;
- un fichier passé par une messagerie, un réseau social ou une capture d'écran a perdu ses métadonnées et une partie de sa structure : le résumé le signale par des indices de transformation, et recommande d'obtenir l'original.

## 5. Que les indices se combinent

Le rapport ne combine pas ses constats ([ADR-0018](../decisions/ADR-0018-synthese-et-graduation.md)). Plusieurs indices qui reposent sur la même déclaration, ou sur la même transformation, ne sont pas des éléments indépendants : effacer ou écrire un seul bloc de métadonnées les fait apparaître ou disparaître ensemble. Lisez le fondement et les données observées de chacun.

## 6. Que les mesures valent pour votre fichier

Les taux d'erreur publiés sont mesurés sur un corpus ([corpus de référence](../verification/corpus-de-reference.md)), avec ses limites ([rapports d'évaluation](../verification/evaluations/README.md), §4) :

- les générateurs changent : un générateur récent peut écrire autre chose que ceux du corpus ;
- l'origine des images générées est celle que leurs auteurs ont déclarée, non vérifiée ; celle des fichiers authentiques peut cacher une retouche non déclarée ;
- certains formats sont peu représentés (bureautique, WebP, Ogg, FLAC) : leurs intervalles sont larges ;
- les retouches du corpus sont mécaniques ; une retouche soignée à la main n'a pas été mesurée.

Sur ce corpus, 8 des 2 385 fichiers authentiques portent un indice modéré ou fort, ou une preuve, vers l'origine IA ou la retouche : 0,3 %, au plus 0,7 % avec une confiance de 95 %. Les indices de transformation, eux, se déclenchent souvent sur des photos authentiques (jusqu'à 98 sur 826 pour une règle) : c'est pourquoi les plus fréquents restent « faible ». Chaque taux, par règle et par catégorie de fichiers, est dans la fiche de sa technique (`vk --fiche MODULE`).

## 7. Avant de conclure

- Avez-vous l'original, ou une copie passée par une messagerie, un réseau social, une capture d'écran ?
- Sur quoi repose chaque constat : une signature vérifiée, la structure du fichier, une déclaration que n'importe qui peut écrire, une mesure ?
- Qu'en disent les limites connues de sa règle (`vk --regle IDENTIFIANT`) ?
- Quelles techniques et quels marquages la couverture exclut-elle ? Quelles analyses n'ont pas été menées, et pourquoi ?
- Le rapport annonce-t-il une alerte : isolation réduite, catalogue fourni, analyse interrompue ?
- Qu'en disent la source, les circonstances, une recherche d'antériorité, d'autres outils ?

Ne fondez pas sur ce seul rapport une accusation, ni une décision qui engage une personne ([mentions](mentions.md)).

## 8. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T103 |

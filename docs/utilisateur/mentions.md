# Mentions d'usage et d'avertissement

> Statut : **v1.0**, proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique (§3).
> Décisions : [ADR-0287](../decisions/ADR-0287-mentions-au-rapport-et-par-vk-mentions.md), [ADR-0288](../decisions/ADR-0288-responsabilite-par-la-licence.md) ; livrable 6 du cahier des charges.

Les mentions ci-dessous sont celles qu'affiche `vk --mentions`, mot pour mot : un test le vérifie (`tests/test_documentation_utilisateur.py`). L'avertissement de chaque rapport en reprend l'essentiel et y renvoie.

## 1. Mentions

Ce que fait l'outil : il relève, dans le fichier même, des preuves et des indices de génération ou de retouche, et dit sur quoi chacun repose. Ce n'est pas un détecteur d'IA : il ne délivre aucun verdict, et ne dit jamais si un contenu a été produit par une IA ou par une personne.

Une preuve n'établit que ce que son énoncé dit : qu'un manifeste C2PA est signé par un signataire reconnu et n'a pas changé depuis, par exemple, non que ce qu'il déclare est vrai. Un indice est compatible avec une hypothèse sans l'établir ; son niveau (faible, modéré, fort) est fixé d'après la part des fichiers authentiques du corpus d'évaluation qui le portaient.

L'absence de constat ne prouve rien : l'outil lit surtout ce que le fichier déclare (métadonnées, manifestes, filigranes publics). Un contenu généré sans marquage, ou dont les marques ont été retirées, ne laisse aucun constat ; la plupart des fichiers générés du corpus d'évaluation n'en portaient aucun (taux de chaque technique : vk --fiche MODULE).

Ce qui se fabrique : une déclaration se réécrit librement. N'importe qui peut écrire dans une photo authentique le nom d'un générateur, y poser le filigrane public dwtDct, ou un manifeste C2PA signé d'un certificat de sa fabrication : elle reçoit alors des indices forts vers l'origine IA. À l'inverse, une image générée peut être enregistrée avec les tables de quantification d'un appareil photo et recevoir un indice fort d'authenticité. Un constat dit ce que le fichier contient, jamais qui l'y a mis.

Usage : ne fondez pas sur ce seul rapport une accusation (fraude, triche, désinformation), ni une décision qui engage une personne. Confrontez-le à d'autres vérifications : la source et le fichier original, les circonstances, une recherche d'antériorité, que l'outil ne fait pas. Un fichier passé par une messagerie, un réseau social ou une capture d'écran a perdu une partie de ce que l'outil lit : obtenez l'original si vous le pouvez.

Données personnelles : les fichiers et les rapports peuvent contenir des données sur des personnes (auteurs, positions, numéros de série). L'outil les traite sur votre poste et n'en garde rien de lui-même (vk --conservation) ; l'usage des rapports, leur durée de conservation et l'information des personnes concernées vous reviennent, au regard du RGPD.

Sécurité : un fichier à analyser peut être piégé. Chaque fichier est lu par un processus restreint ; sous Windows, la restriction est réduite (réseau et lecture des autres fichiers non bloqués, rubrique Isolation du rapport) : analysez un fichier qui peut viser votre poste dans un conteneur ou une machine virtuelle.

Responsabilité : l'outil est fourni « tel quel », sans garantie d'aucune sorte, selon la licence Apache-2.0 (sections 7 et 8) : ses auteurs et contributeurs ne répondent pas des décisions prises à partir de ses rapports, sauf ce que la loi applicable impose. La décision, et l'usage que vous faites d'un rapport, vous reviennent. Cette mention résume la licence et n'est pas un avis juridique : seul le texte de la licence fait foi.

Guide de l'utilisateur, pour lire un rapport et savoir ce que l'outil ne peut pas affirmer : docs/utilisateur/ du dépôt, <https://github.com/TheDarkMac/AI-detector/tree/detector/docs/utilisateur>

## 2. D'où viennent ces mentions

| Mention | Ce qui la fonde |
| --- | --- |
| Ce que fait l'outil | Objectif du projet, provenance et intégrité, non « détecteur d'IA » ([ADR-0008](../decisions/ADR-0008-objectif-principal.md)) ; aucun score ni verdict ([ADR-0018](../decisions/ADR-0018-synthese-et-graduation.md)). |
| Preuve et indice | Définition de la preuve ([ADR-0021](../decisions/ADR-0021-definition-de-la-preuve.md)) ; niveau d'un indice fixé par son taux de faux positifs ([ADR-0101](../decisions/ADR-0101-bornes-des-niveaux-et-cible.md), [ADR-0278](../decisions/ADR-0278-evaluation-et-niveau-des-indices-au-catalogue.md)). |
| L'absence de constat | Rapport d'évaluation : 39 des 320 images générées portent un constat vers l'origine IA, aucun texte ni document généré ([§2 des rapports d'évaluation](../verification/evaluations/README.md)) ; contenu sans marquage ou marques retirées (RR-04 du [modèle de menace](../modele-de-menace/modele-de-menace.md)). |
| Ce qui se fabrique | Équipe rouge : `ER-007` (générateur écrit dans une photo), `ER-014` (filigrane dwtDct posé), `ER-022` (manifeste C2PA signé d'un certificat fabriqué), `ER-011` (tables d'un appareil sur une image générée) ([page de l'équipe rouge](../verification/equipe-rouge.md)). |
| Usage | Ne pas fonder seul une accusation ([ADR-0009](../decisions/ADR-0009-public-cible.md), C-04 du modèle de menace) ; recherche d'antériorité hors de l'outil ([ADR-0015](../decisions/ADR-0015-lots-flux-et-anteriorite.md)) ; obtenir l'original (F-06). |
| Données personnelles | [Analyse des traitements](../verification/donnees-personnelles.md), §5 : ce qui revient à l'utilisateur ; détail dans [Données et traces](donnees-et-traces.md). |
| Sécurité | Isolation réduite sous Windows et conteneur recommandé ([ADR-0035](../decisions/ADR-0035-systemes-et-mecanismes-d-isolation.md), [ADR-0081](../decisions/ADR-0081-restrictions-sous-windows.md), RR-02 du modèle de menace). |
| Responsabilité | Licence Apache-2.0 du projet, sections 7 (absence de garantie) et 8 (limitation de responsabilité) ([LICENSE](../../LICENSE)) ; aucune clause propre au projet ([ADR-0288](../decisions/ADR-0288-responsabilite-par-la-licence.md)). |

## 3. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T103 |

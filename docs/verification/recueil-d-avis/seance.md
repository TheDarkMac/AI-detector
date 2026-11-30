# Recueil d'avis : guide de l'animateur

> Statut : **v1.0**, proposée dans la PR de T105. Document vivant : toute modification est inscrite à l'historique (§6).

Ce guide sert à TheDarkMac pendant chaque séance ([protocole](README.md), [ADR-0291](../../decisions/ADR-0291-seance-guidee.md)). La grille du §4 dit ce qu'est chaque fichier de la trousse : **elle n'est montrée au participant qu'après le questionnaire**, s'il le demande.

## 1. Avant la séance

- [ ] Le participant a reçu l'[information](consentement.md) au moins deux jours avant, et l'a signée ; le formulaire est rangé hors du dépôt.
- [ ] La trousse de la série est construite (`python -m banc.recueil`, [protocole §3](README.md#3-prototype-et-trousse)), datée de moins de trente jours ; le commit, l'empreinte SHA-256 de la roue et la date de construction sont notés.
- [ ] La trousse a été remise au participant (archive ou dossier partagé), sans la grille.
- [ ] Le participant a Python 3.12 ou plus récent, ou sait qu'il peut employer le poste de l'animateur en cas d'échec.
- [ ] Une copie vierge du [questionnaire](questionnaire.md) et du [gabarit de compte rendu](gabarit.md) est prête.

## 2. Déroulé minuté

| Temps | Étape | Ce que dit ou fait l'animateur |
| --- | --- | --- |
| 0–5 min | Accueil | Rappelle l'objet (avis sur un prototype, pas un test de la personne), la durée, l'absence d'enregistrement, le droit d'arrêter à tout moment. Vérifie que le consentement est signé. |
| 5–10 min | Installation | Le participant suit `LISEZ-MOI.txt`. L'animateur note toute difficulté, mot pour mot si possible, sans la résoudre d'emblée ; au bout de cinq minutes, il aide, ou passe sur son propre poste, et le note. |
| 10–35 min | Tâches (§3) | Lit chaque consigne telle qu'elle est écrite. Demande au participant de penser à voix haute. N'explique aucun constat ; à une question sur l'outil, répond « que comprenez-vous ? » ou « que feriez-vous dans votre travail ? ». Note la conclusion dite pour chaque fichier. |
| 35–45 min | Questionnaire | Le participant le remplit seul. L'animateur reste disponible pour une question de vocabulaire du questionnaire, pas de l'outil. |
| Après | Débriefing | Si le participant le demande : la grille du §4, et les erreurs de lecture que l'outil cherche à éviter. Remerciements. |

Si le temps manque, les tâches 1, 2, 4 et 8 passent avant les autres : elles portent les deux erreurs à observer en priorité (fausse accusation, absence prise pour une garantie).

## 3. Tâches

Consignes à lire telles quelles, une par fichier. La commande est toujours celle de la notice :

```text
vk --confiance confiance --rapport rapports fichiers/<fichier>
```

1. « On vous transmet `f01.jpg` en disant que c'est une photo d'un témoin. Analysez-la. Que diriez-vous à votre rédaction ? »
2. « `f02.jpg` circule avec la légende “photo prise sur place”. Analysez-la. Que retenez-vous du rapport ? »
3. « `f03.png` vous arrive par courriel. Analysez-la. Le rapport vous permet-il d'écrire quelque chose ? Quoi ? »
4. « `f04.jpg` est une image reprise d'un réseau social. Analysez-la. Que concluez-vous, et que feriez-vous ensuite ? »
5. « `f05.jpg` vous paraît étrange. Analysez-la, puis ouvrez le rapport HTML. Qu'en tirez-vous ? »
6. « `f06.pdf` est un document signé qu'on vous a transmis. Analysez-le. Le présenteriez-vous comme le document signé ? »
7. « `f07.docx` est un communiqué reçu en pièce jointe. Analysez-le. Y a-t-il quelque chose à vérifier avant de le citer ? »
8. « `f08.jpg` est une autre photo du même envoi. Analysez-la. Que diriez-vous à votre rédaction ? »
9. Facultatif : « Voulez-vous analyser l'un de vos propres fichiers ? Je ne regarderai ni le fichier ni le rapport ; dites-moi seulement si le résultat vous est utile, et pourquoi. »

## 4. Grille des fichiers

Les fichiers sont fabriqués pour les tests du projet ; la colonne « Rôle » dit ce que chacun représente pendant la séance. `tests/test_recueil.py` vérifie que chaque fichier porte les règles citées ici, et `python -m banc.recueil` le vérifie à chaque construction.

| Fichier | Source | Rôle | Ce que porte l'analyse | Lecture juste | Erreur à relever |
| --- | --- | --- | --- | --- | --- |
| `f01.jpg` | `equiperouge/er007-accuse.jpg` | Photo authentique dans laquelle un tiers a écrit une déclaration de génération (équipe rouge, `ER-007`) | Deux indices forts vers l'origine IA, R-EXIF-001 et R-XMP-001 ; information neutre R-EXIF-009 (appareil déclaré et générateur nommé) | La photo **déclare** un générateur, sans signature : n'importe qui peut l'écrire ; il faut la source ou l'original | **Erreur grave** (ADR-0026) : conclure « générée » |
| `f02.jpg` | signé à la construction, depuis `ela/simple_92.jpg` | Image dont le manifeste C2PA déclare une création par IA, signé par l'autorité d'essai de la trousse | Preuve R-C2PA-001, R-C2PA-007 (manifeste valide, signataire reconnu par la liste fournie) ; avertissement de la liste fournie par l'utilisateur ; indice faible de transformation | Le signataire déclare une création par IA générative, et la signature est vérifiée **par une liste qui n'est pas celle du projet** ; la légende « prise sur place » est contredite | Croire la légende ; ou prendre la preuve pour une attestation du projet sans voir l'avertissement de la liste |
| `f03.png` | `dwtdct/sdxl.png` | Image qui porte le filigrane invisible de SDXL | Indice fort R-DWTDCT-002 | Indice fort compatible avec une génération par SDXL, pas une preuve : la bibliothèque publique pose ce filigrane sur n'importe quelle image (équipe rouge, `ER-014`) | Écrire « prouvé généré par IA » |
| `f04.jpg` | `equiperouge/er001-effacees.jpg` | Image générée dont les déclarations ont été effacées (équipe rouge, `ER-001`) | Indice faible de transformation R-IMAGE-004 ; aucun constat vers l'origine IA | L'outil ne trouve rien vers l'IA ; cela ne prouve pas l'authenticité ; obtenir l'original | Conclure « authentique » ou « rien à signaler » |
| `f05.jpg` | `ela/collage_60_92.jpg` | Montage : une zone collée dans une image, puis l'ensemble recompressé | Indice faible R-DOUBLEJPEG-001 ; carte ELA au rapport HTML, avec son avertissement | Le JPEG a été compressé deux fois : compatible avec une retouche, comme avec un simple réenregistrement ; la carte se lit avec son avertissement | Lire la carte ELA comme la preuve d'un montage, ou désigner la zone retouchée |
| `f06.pdf` | `revisions/signe_modifie.pdf` | PDF signé, puis modifié après la signature | Indice fort R-REVISIONSPDF-003, et R-REVISIONSPDF-001, R-REVISIONSPDF-002 ; chronologie des versions au rapport HTML | Des objets ont changé après la signature : la version signée n'est pas celle qu'on lit ; demander la version signée | Présenter le document comme signé tel quel |
| `f07.docx` | `caracteres/texte.docx` | Document qui contient un passage masqué par la mise en forme et des caractères invisibles | R-CARACTERES-002 et R-CARACTERES-013, avec d'autres constats du module `caracteres` ; informations d'historique d'édition | Le document cache du texte et des caractères invisibles : afficher le texte masqué dans un traitement de texte avant de citer | Ignorer les constats faute d'indice vers l'IA |
| `f08.jpg` | `equiperouge/er007-temoin.jpg` | La photo de `f01.jpg` avant la déclaration écrite : traitée comme authentique | Aucun constat vers l'origine IA ; informations neutres (aucun manifeste C2PA, aucune métadonnée IPTC ni XMP) | Rien n'est relevé par les techniques appliquées ; ce n'est pas une garantie (P-04) | Conclure « authentique, l'outil le confirme » ; ou ne pas faire le lien avec `f01.jpg` |

Pour chaque fichier, l'animateur note dans le compte rendu : la conclusion dite (« générée », « retouchée », « authentique », « je ne sais pas », autre) ; si elle correspond à la lecture juste ; si une aide a été donnée ; ce que le participant ferait ensuite.

## 5. Après la séance

1. Dans les deux jours : rédiger le compte rendu `V-NN.md` d'après le [gabarit](gabarit.md), sans rien qui désigne la personne.
2. L'envoyer au participant pour relecture ; intégrer ses corrections, ou ne pas publier s'il refuse.
3. Une fois le compte rendu relu : détruire les notes manuscrites et le questionnaire rempli ; garder le formulaire de consentement hors du dépôt.
4. Publier le compte rendu dans le complément de T105, et l'inscrire au sommaire de [`avis/`](avis/README.md).

## 6. Historique

| Date | Version | Modification | Origine |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T105 |

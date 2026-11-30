# Lire un rapport

> Statut : **v1.0**, proposée dans la PR de T103. Document vivant : toute modification est inscrite à l'historique (§9).
> Décisions : contenu et ordre du rapport, [ADR-0098](../decisions/ADR-0098-contenu-ordre-et-textes-du-rapport.md) ; constat, [ADR-0058](../decisions/ADR-0058-observation-et-constat.md) ; aucun score ni verdict, [ADR-0018](../decisions/ADR-0018-synthese-et-graduation.md).

`vk --rapport DOSSIER FICHIER` écrit deux rapports de chaque fichier ([Utiliser l'outil](utiliser-l-outil.md), §2) :

- `1.html`, à lire : un document autonome, qui s'ouvre dans un navigateur sans réseau, avec un sommaire en tête et un glossaire à la fin ;
- `1.json`, pour les machines et pour comparer deux analyses (`vk --comparer`) : il porte les mêmes résultats, conformes au schéma publié `src/voight_kampff/schemas/rapport.schema.json` ([ADR-0095](../decisions/ADR-0095-export-json-masque.md)).

Ce guide suit le rapport HTML, dans son ordre.

## 1. Avant tout : ce que le rapport ne dit pas

Le rapport ne délivre aucun verdict, aucun score, aucune probabilité. Il ne combine pas ses constats pour en tirer une conclusion : il les range par catégorie, par direction et par niveau, et dit sur quoi chacun repose. Deux indices forts ne font pas une preuve, et dix indices faibles pas davantage. Ce que le rapport ne peut pas affirmer est détaillé dans [Ce que l'outil ne peut pas affirmer](ce-que-l-outil-ne-peut-pas-affirmer.md).

## 2. Les rubriques

| Rubrique | Ce qu'elle contient |
| --- | --- |
| Attention | Seulement s'il y a lieu, avant tout le reste : masquage levé, catalogue ou liste de confiance fournis par l'utilisateur, isolation réduite, analyse interrompue. Chacune change la portée de tout le rapport. |
| Avertissement | Rappel de ce que vaut le rapport, repris des [mentions](mentions.md). |
| Résumé | Les preuves, avec leur énoncé ; le nombre d'indices par direction et par niveau ; les informations neutres ; les techniques par état ; les analyses non menées ; les visualisations ; le contrôle avant publication. |
| Identification | Nom (masqué), format réel, extension, taille, empreinte SHA-256 (masquée), date de l'analyse, parties reconnues et parties extraites. La date est celle de l'horloge du poste, non certifiée. |
| Versions | Versions de l'outil, de Python, du catalogue de règles (avec sa date et son empreinte), de la liste de confiance C2PA, et des bibliothèques qui ont lu le fichier. Deux rapports ne se comparent qu'à versions égales. |
| Isolation | Niveau d'isolation du processus qui a lu le fichier, et les restrictions manquantes ([Utiliser l'outil](utiliser-l-outil.md), §9). |
| Preuves, Indices, Informations neutres | Les constats, un par article (§3). |
| Visualisations | Aides à la lecture (carte ELA, tableaux des versions d'un PDF), chacune sous son avertissement d'interprétation (§6). |
| Analyses non menées | Ce qui aurait pu s'appliquer au fichier et ne l'a pas été, avec la raison (§5). |
| Couverture | Techniques appliquées, partielles, non menées ou non applicables à chaque partie, avec leur version et leur fiche ; marquages recherchés et marquages connus non recherchés, avec la raison (§4). |
| Contrôle avant publication | Les données des métadonnées qui peuvent identifier la source si le fichier est publié tel quel, nommées sans leur valeur ; l'outil ne les retire pas ([ADR-0158](../decisions/ADR-0158-forme-du-controle-avant-publication.md)). |
| Données identifiantes | Pour chaque catégorie, masquée ou levée, et le nombre de données concernées. |
| Observations | Les données relevées dans le fichier, sans interprétation : valeur d'un champ, mesure. Ce sont elles que les constats citent. |
| Conservation des données | Ce que l'outil a gardé du fichier et du rapport ([Données et traces](donnees-et-traces.md)). |
| Glossaire | Les mots du rapport ; ils sont aussi au [glossaire de ce guide](glossaire.md). |

## 3. Un constat

Chaque constat est un article dont le titre est une phrase en langage courant, suivie de ses éléments :

| Élément | Sens |
| --- | --- |
| Catégorie | Preuve, indice ou information neutre (§3.1). |
| Direction | Hypothèse vers laquelle il pointe : origine IA, retouche, transformation, authenticité, ou rien de particulier ([ADR-0055](../decisions/ADR-0055-cinq-directions.md)). |
| Niveau | Pour un indice seulement : faible, modéré ou fort (§3.2). |
| Évaluation | Pour un indice : le taux de faux positifs mesuré de sa règle, avec son effectif et sa borne à 95 %, ou la mention « règle non évaluée ». |
| Fondement | Ce sur quoi il repose : vérification cryptographique, vérification déterministe, déclaration contenue dans le fichier, ou mesure (§3.3). |
| Règle | Identifiant (par exemple `R-C2PA-001`), version et titre de la règle du catalogue qui l'a tiré ; `vk --regle IDENTIFIANT` l'affiche en entier. |
| Données observées | Les observations qu'il cite, avec leur valeur (masquée si elle est identifiante). |
| Limites connues | Ce que la règle ne sait pas distinguer, écrit dans le catalogue. À lire avant de tirer quoi que ce soit d'un constat. |
| Partie, localisation | Où il a été observé : partie du fichier, et quand c'est possible page, zone d'image, plage d'octets ou chemin dans la structure. |

### 3.1. Preuve, indice, information neutre

- Une **preuve** est un fait établi par une vérification cryptographique ou déterministe, accompagné de l'énoncé exact de ce qu'il établit, et seulement cela ([ADR-0021](../decisions/ADR-0021-definition-de-la-preuve.md)). Un manifeste C2PA valide, signé par un signataire reconnu de la liste de confiance, établit qu'il a été signé par ce signataire et que le contenu n'a pas changé depuis ; il n'établit pas que ce qu'il déclare est vrai.
- Un **indice** est compatible avec une hypothèse sans l'établir : il peut apparaître sur un fichier authentique, et son absence ne prouve rien.
- Une **information neutre** n'a pas de valeur probante : absence de métadonnées, champ standard. Elle ne pointe vers aucune hypothèse.

### 3.2. Niveau d'un indice

Le niveau est une propriété fixe de la règle, non du fichier : il ne dit pas « combien » ce fichier est suspect. Il est fixé d'après le taux de faux positifs de la règle, mesuré sur la partie évaluation du [corpus de référence](../verification/corpus-de-reference.md) : la part des fichiers qui portaient l'indice sans être ce qu'il suggère ([ADR-0101](../decisions/ADR-0101-bornes-des-niveaux-et-cible.md), [ADR-0278](../decisions/ADR-0278-evaluation-et-niveau-des-indices-au-catalogue.md)).

| Niveau | Borne supérieure du taux de faux positifs, confiance de 95 % |
| --- | --- |
| fort | 1 % au plus |
| modéré | 5 % au plus |
| faible | au-delà, ou règle non évaluée |

Un indice fort est donc rarement apparu sur des fichiers authentiques **du corpus**. Cela ne dit rien d'un fichier fabriqué pour le porter : une déclaration s'écrit dans n'importe quel fichier ([Ce que l'outil ne peut pas affirmer](ce-que-l-outil-ne-peut-pas-affirmer.md), §3).

### 3.3. Fondement

| Fondement | Ce qu'il vaut |
| --- | --- |
| vérification cryptographique | Calcul sur une signature : faux si la clé du signataire est compromise, ou si le signataire n'est pas digne de confiance. |
| vérification déterministe | Contrôle de la structure du fichier, qui donne le même résultat partout. |
| déclaration contenue dans le fichier | Ce que le fichier dit de lui-même (métadonnées, manifeste non reconnu) : n'importe qui peut l'écrire ou l'effacer. |
| mesure | Grandeur calculée sur le contenu (compression, signal) : elle peut avoir d'autres causes que l'hypothèse. |

## 4. La couverture

La couverture borne la portée d'un résultat négatif ([ADR-0059](../decisions/ADR-0059-rapport-et-couverture.md), [ADR-0178](../decisions/ADR-0178-couverture-des-marquages.md)). « Aucun indice vers l'origine IA » ne vaut que pour les techniques appliquées et les marquages recherchés.

- **Techniques** : chacune est appliquée, partielle (une partie seulement du fichier, ou arrêtée en chemin), non menée (avec sa raison) ou non applicable au format. Les techniques hors de cette version sont listées : leur absence n'est pas un oubli.
- **Marquages** : manifeste C2PA, déclaration IPTC, filigrane dwtDct sont recherchés ; d'autres marquages connus ne le sont pas, avec leur raison : lecteur lui-même un réseau de neurones, que l'outil n'embarque pas ; aucun lecteur public ; clé secrète du fournisseur ([ADR-0177](../decisions/ADR-0177-marquages-non-recherches-au-rapport.md)). Un contenu marqué par SynthID, par exemple, ne laisse aucun constat.

## 5. Analyses non menées

Chaque analyse non menée porte une raison, prise dans une liste fermée ([ADR-0056](../decisions/ADR-0056-raisons-des-analyses-non-menees.md)) :

| Raison au rapport | Ce qu'elle veut dire pour vous |
| --- | --- |
| Technique non livrée dans cette version de l'outil. | La technique est prévue par le projet, mais pas livrée dans cette version. |
| Partie dans un format que l'outil reconnaît sans l'analyser. | Une partie du fichier (fichier polyglotte, par exemple) n'est pas lue. |
| Technique désactivée à la demande de l'utilisateur. | `--desactiver` a été employé. |
| Portion du fichier que l'outil ne sait pas lire. | Des octets échappent à l'analyse, par exemple après la fin logique du format : ils peuvent cacher autre chose. |
| Structure interrompue avant sa fin : fichier tronqué ou corrompu. | Le fichier est incomplet : téléchargement interrompu, ou altération. |
| Référence nécessaire non fournie (par exemple, des photos du même appareil). | La technique compare le fichier à une référence que vous n'avez pas fournie. |
| Vérification qui demande une requête réseau, désactivée. | L'outil ne fait aucune requête : la vérification n'est pas faite. |
| Page sans couche texte native, non lue : la lecture des documents numérisés est exclue. | Une page d'un PDF n'est qu'une image : son texte n'est pas lu ([ADR-0017](../decisions/ADR-0017-services-tiers-et-ocr.md)). |
| La technique a échoué sur ce fichier ; ses résultats sont écartés. | Erreur de la technique sur ce fichier : à signaler. |
| Une limite de l'outil (taille, décompression, nombre d'objets) a été atteinte ; la technique s'est arrêtée. | Limite comptée ([Utiliser l'outil](utiliser-l-outil.md), §6). |
| Mémoire épuisée : l'analyse a été interrompue. | Limite du système : résultats partiels, hors garantie. |
| Délai dépassé : l'analyse a été interrompue. | Idem ; relancer sur un poste moins chargé. |
| Le processus qui lisait le fichier s'est arrêté anormalement : l'analyse a été interrompue. | Idem ; à signaler s'il se répète. |
| Le processus qui lisait le fichier a envoyé un message non conforme : l'analyse a été interrompue. | Idem. |

Une **transformation** (recompression, messagerie, réseau social, capture d'écran) réduit la portée de toutes les autres techniques, qui ne voient que ce qu'elle a laissé ; le résumé le rappelle, et recommande d'obtenir le fichier original auprès de sa source.

## 6. Visualisations

Les visualisations (carte du niveau d'erreur de recompression d'une image, tableaux des versions et des objets d'un PDF) ne sont ni des preuves ni des indices : ce sont des aides à la lecture, sans seuil ni constat ([ADR-0200](../decisions/ADR-0200-visualisations-au-rapport.md)). Chacune s'affiche sous son avertissement d'interprétation, à lire avant elle. Une carte ELA ne désigne aucune zone retouchée, et ne distingue pas une image générée d'une photo.

L'image d'une carte montre le contenu du fichier, réduit : elle est masquée par défaut (catégorie `contenu`) ; `--reveler contenu` l'affiche.

## 7. Caractères écrits autrement

Un rapport cite des données tirées du fichier, qui peuvent contenir des caractères de contrôle ou invisibles. Ils sont écrits de façon visible, `⟨U+202E⟩` par exemple, au terminal et dans le rapport HTML, et en échappement `\u202e` dans le JSON ([ADR-0096](../decisions/ADR-0096-neutralisation-des-caracteres-invisibles.md)) : un texte du fichier ne peut ni se faire passer pour un texte de l'outil, ni masquer une partie de l'affichage.

## 8. Transmettre un rapport

- Un rapport masqué ne contient ni le nom du fichier, ni son empreinte, ni les données identifiantes. Un rapport dont le masquage a été levé l'annonce en tête : vérifiez à qui vous le transmettez.
- Le rapport cite ses versions : qui le reçoit peut refaire l'analyse avec les mêmes, et comparer les deux rapports JSON par `vk --comparer`.
- Un rapport ne prouve pas à lui seul qu'il n'a pas été modifié ; l'horodatage atteste son existence à une heure donnée ([Données et traces](donnees-et-traces.md), §5).

## 9. Historique

| Date | Version | Modification | Tâche |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T103 |

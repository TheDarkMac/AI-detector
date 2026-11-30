# ADR-0284 — Contournements publiés tels quels, corrigés à part

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; lieux de publication précisés par l'assistant
- **Tâche** : T102
- **Exigences liées** : §8 du cahier, NF-09, NF-19 ; ADR-0019, ADR-0280

## Contexte

ADR-0019 publie les limites connues, « y compris les contournements trouvés par l'équipe rouge ». Certains contournements sont faciles à fermer (une condition plus large, un champ de plus) ; d'autres tiennent à la nature de la technique (une déclaration non signée s'efface). Les fermer dans T102 changerait les règles juste après leur évaluation (T101) et en le faisant d'après les fichiers de l'attaque, comme ADR-0280 l'écarte pour la partie évaluation.

## Options envisagées

### Option A — Publier tels quels, corriger à part (recommandée)

Chaque contournement est publié dans les limites connues ; un défaut de l'outil devient un correctif ou une tâche à part, avec un erratum ; aucune règle n'est changée dans T102.

- Avantages : la publication dit l'outil tel qu'il est livré ; chaque correction est décidée, testée et évaluée pour elle-même.
- Inconvénients : des contournements faciles restent ouverts jusqu'à leur tâche.

### Option B — Corriger dans T102 les contournements faciles

- Avantages : moins de limites à publier ; catalogue 0.22.0.
- Inconvénients : règles changées sans nouvelle évaluation du corpus ; T102 mêlerait l'attaque et la défense.

## Décision

Option A. Lieux de publication, précisés par l'assistant :

- **Fiches** : chaque attaque contournée est citée par son identifiant dans la rubrique « Limites connues » de la fiche de chacun de ses modules, puis copiée dans le paquet (`python -m banc.fiches`) ;
- **Page** `docs/verification/equipe-rouge.md` : méthode, chaque attaque, son résultat, et si sa limite était déjà publiée ou est nouvelle ;
- **Catalogue** inchangé (0.21.0) : les limites des règles, lues au rapport à côté de chaque constat, ne sont pas récrites dans T102 ; les ajouts utiles sont listés au journal de T102 (« Reste à faire ») pour une tâche à part, qui changera la version du catalogue ;
- **Modèle de menace** révisé (§11) : résultats rattachés aux menaces qu'ils illustrent.

## Raisons

- Option A retenue : même principe qu'ADR-0280, une mesure ou une attaque publiée telle qu'elle a été faite.
- Option B écartée : fermer un contournement en regardant le fichier qui le montre ne dit pas si la correction tient ailleurs, ni ce qu'elle coûte en faux positifs sur le corpus.
- Catalogue inchangé : récrire les limites de 0.21.0 changerait son empreinte, celle que citent l'évaluation publiée et les fiches ; un texte de limite se change avec une version du catalogue, dans sa tâche.

## Conséquences

- Les limites nouvelles sont dans les fiches et la page, pas encore dans les règles : un rapport montre la limite de la règle, la fiche la complète.
- Chaque contournement que l'on décide de fermer devient une tâche ou un correctif, avec une nouvelle évaluation si un constat change (ADR-0280).

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

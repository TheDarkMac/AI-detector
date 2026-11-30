# ADR-0288 — Responsabilité en cas de faux positif : un constat factuel tiré de la licence, aucune clause propre au projet

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant
- **Tâche** : T103
- **Exigences liées** : livrable 6 du cahier (§9) ; §10, « Responsabilité en cas de faux positif aux conséquences lourdes et mentions d'avertissement » ; ADR-0018, ADR-0020

## Contexte

Le registre des arbitrages a reporté à T103 la responsabilité en cas de faux positif aux conséquences lourdes (accusation de fraude ou de triche) : question juridique, hors du ressort de l'assistant (ADR-0020). Le dépôt est publié sous licence Apache-2.0, dont les sections 7 (« Disclaimer of Warranty ») et 8 (« Limitation of Liability ») excluent garantie et responsabilité, sauf ce que la loi applicable impose.

## Options envisagées

### Option A — Constat factuel tiré de la licence (recommandée)

La mention dit que l'outil est fourni tel quel, sans garantie, selon les sections 7 et 8 de la licence ; que la décision et l'usage d'un rapport reviennent à l'utilisateur ; qu'elle résume la licence et n'est pas un avis juridique.

- Avantages : n'invente aucun engagement ; s'appuie sur un texte juridique déjà choisi (licence) ; vrai quel que soit le pays.
- Inconvénients : ne dit rien de la responsabilité de l'utilisateur envers les tiers, qui dépend de son droit et de sa situation.

### Option B — Clause de non-responsabilité propre au projet, à faire relire par un juriste

- Avantages : texte adapté à l'outil.
- Inconvénients : rédaction juridique hors du ressort de l'assistant ; sans relecture par un juriste, la clause pourrait être sans effet ou contraire au droit de la consommation ; elle ferait doublon avec la licence.

### Option C — Ne rien dire de la responsabilité

- Avantages : aucun risque de mal dire.
- Inconvénients : le point reste ouvert ; l'utilisateur n'est pas averti que la décision lui revient.

## Décision

Option A. Mention « Responsabilité » de `[mentions].enonce` (ADR-0287) : outil fourni « tel quel », sans garantie d'aucune sorte, selon la licence Apache-2.0 (sections 7 et 8) ; ses auteurs et contributeurs ne répondent pas des décisions prises à partir de ses rapports, sauf ce que la loi applicable impose ; la décision et l'usage d'un rapport reviennent à l'utilisateur ; résumé de la licence, non avis juridique, seul le texte de la licence fait foi. Un test vérifie que la licence livrée porte bien ces deux sections.

## Raisons

- Option A retenue : elle tranche le point du registre sans rédiger de droit ; la prévention du faux positif lourd reste assurée par l'outil lui-même (aucun verdict, ADR-0018 ; niveau et taux de chaque règle ; mise en garde au rapport, ADR-0287).
- Option B écartée : une clause juridique demande un juriste, que le projet n'a pas ; elle pourra être ajoutée par un nouvel ADR si un juriste la rédige.
- Option C écartée : le livrable 6 demande des mentions, et l'utilisateur doit savoir que la décision lui revient.

## Conséquences

- Registre des arbitrages : le point « Responsabilité en cas de faux positif, mentions » passe à « Tranché » (ADR-0288, ADR-0287).
- Changer de licence oblige à revoir la mention.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

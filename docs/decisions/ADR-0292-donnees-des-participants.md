# ADR-0292 — Données des participants : comptes rendus anonymisés au dépôt, consentement gardé hors du dépôt

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; durées, relecture et contrôle par test précisés par l'assistant
- **Tâche** : T105
- **Exigences liées** : §10 du cahier ; NF-13 (par analogie : le recueil n'est pas un traitement de l'outil) ; ADR-0020, ADR-0026

## Contexte

ADR-0026 demande de prévoir, pour le recueil, le consentement et la minimisation des données collectées. Le dépôt est public, et son historique garde tout ce qui y a été versé. Les participants viennent de petits milieux professionnels, où peu de détails suffisent à reconnaître quelqu'un.

## Options envisagées

### Option A — Anonymisé (recommandée)

Au dépôt : un identifiant `V-NN`, le profil parmi ceux d'ADR-0009, l'ancienneté par tranche, le mois de la séance, les observations et les réponses. Consentement écrit gardé par TheDarkMac hors du dépôt ; notes brutes détruites après la publication du compte rendu ; citations mot pour mot seulement avec accord exprès.

- Avantages : le dépôt ne contient rien qui désigne un participant ; le consentement peut être montré ; les avis restent traçables jusqu'aux décisions.
- Inconvénients : un avis ne peut pas être attribué à une personne reconnue, ce qui lui ôte un poids que certains lecteurs lui donneraient.

### Option B — Noms publiés avec accord

- Avantages : avis attribués, plus parlants.
- Inconvénients : une donnée personnelle de plus, publiée et gardée par l'historique de Git même après retrait ; pression sur le participant, qui s'exprime moins librement sous son nom.

### Option C — Synthèse seule

- Avantages : le moins de données publiées.
- Inconvénients : un ADR ne peut plus citer l'avis dont il découle ; la synthèse ne se vérifie pas.

## Décision

Option A, détaillée au §5 du [protocole](../verification/recueil-d-avis/README.md) et dans le [modèle d'information et de consentement](../verification/recueil-d-avis/consentement.md) :

- **au dépôt**, `docs/verification/recueil-d-avis/avis/V-NN.md`, d'après le [gabarit](../verification/recueil-d-avis/gabarit.md) ; ni nom, ni employeur, ni ville, ni détail rare ;
- **hors du dépôt**, chez TheDarkMac : le formulaire signé, tant que le compte rendu reste publié ; les coordonnées, jusqu'à la relecture ; les notes et le questionnaire rempli, détruits dès la publication ;
- aucun enregistrement sonore ou vidéo, aucune capture d'écran ;
- relecture du compte rendu par le participant avant publication, refus possible ;
- retrait possible à tout moment ; l'information dit que l'historique de Git garde les versions passées ;
- `tests/test_recueil.py` refuse un compte rendu qui porte une adresse électronique, un numéro de téléphone ou un profil hors de ceux d'ADR-0009.

## Raisons

- Option A retenue : elle garde ce dont les décisions ont besoin (qui, par profil, a dit quoi) et rien de plus (article 5, paragraphe 1, c du RGPD, minimisation).
- Option B écartée : une donnée publiée dans Git ne se retire pas vraiment ; le gain ne justifie pas ce risque.
- Option C écartée : les ADR de périmètre doivent pouvoir citer leurs sources.
- Le test ne remplace pas la relecture : il arrête les fuites les plus courantes (adresse, numéro), pas un détail qui désignerait quelqu'un.

## Conséquences

- TheDarkMac est seul à détenir les données nominatives du recueil ; leur garde et leur destruction lui reviennent.
- Ce choix ne qualifie pas juridiquement le recueil ni ne dispense d'un avis juridique (ADR-0020).
- L'analyse des traitements de l'outil (`docs/verification/donnees-personnelles.md`) ne couvre pas le recueil : elle le signale comme hors périmètre.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

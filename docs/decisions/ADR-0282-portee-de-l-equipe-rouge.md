# ADR-0282 — Équipe rouge dans les deux sens, chaque règle orientée visée

- **Statut** : Accepté
- **Date** : 2026-11-30
- **Décideur** : TheDarkMac, parmi les options proposées par l'assistant ; liste des attaques établie par l'assistant
- **Tâche** : T102
- **Exigences liées** : §8 du cahier (équipe rouge, critère « Les fichiers de l'équipe rouge qui passent les contrôles sont documentés dans les limites connues »), NF-09, NF-19 ; C-01, C-02, C-04, RR-03, RR-04 du modèle de menace ; ADR-0019

## Contexte

Le §8 demande « une équipe rouge chargée de fabriquer des fichiers qui trompent les contrôles », et que ceux qui passent soient documentés dans les limites connues. Les règles étant publiques (ADR-0019), le faussaire sait ce qui est contrôlé : c'est l'oracle C-01. Un contrôle se trompe de deux façons : il laisse passer un fichier généré, retouché ou transformé, ou il accuse un fichier authentique : le cas d'abus C-02 (discrédit d'un contenu authentique par une déclaration d'IA ajoutée) et C-04 (accusation fondée sur le rapport). Le catalogue 0.21.0 a 151 règles, dont 66 ont un constat qui pointe vers une hypothèse : 27 vers l'origine IA, 10 vers la retouche, 22 vers la transformation, 7 vers l'authenticité ; les autres sont des informations neutres.

## Options envisagées

### Option A — Les deux sens, chaque règle orientée visée (recommandée)

Évasion (un fichier généré ou retouché passe sans le constat qui le désignerait, ou reçoit un indice d'authenticité) et fausse accusation (un fichier authentique reçoit un constat vers l'origine IA ou la retouche) ; chaque règle orientée est visée par au moins une attaque.

- Avantages : couvre les deux erreurs qui comptent pour l'utilisateur ; la couverture se vérifie par un test.
- Inconvénients : beaucoup d'attaques, dont certaines confirment des limites déjà publiées.

### Option B — Évasion seulement

- Avantages : plus court ; c'est le sens que nomme le §8.
- Inconvénients : la fausse accusation, aux conséquences les plus lourdes (§10 du cahier, accusation de fraude), resterait sans fichier.

### Option C — Un échantillon par famille de techniques

- Avantages : quelques attaques par famille (métadonnées, provenance, signal, PDF).
- Inconvénients : des règles resteraient sans attaque, et rien ne dirait lesquelles.

## Décision

Option A. L'assistant a établi 25 attaques (`ER-001` à `ER-025`) : effacement et graphies des déclarations (EXIF, XMP, IPTC, PNG, documents, médias), profils de l'image, tables de quantification, filigrane dwtDct, double compression, réécriture et aplatissement d'un PDF, manifestes C2PA, fichier polyglotte. Une attaque peut aussi **tenir** : son résultat est alors publié comme tel. Les modules sans règle orientée (`actifspdf`, `actifsbureau`, `caracteres`, `historique`, `imagespdf`, `imagesbureau`, `ela`) n'ont rien à faire dire de faux : ils ne sont pas attaqués, et la page de l'équipe rouge le dit.

## Raisons

- Option A retenue : une fausse accusation forte est l'erreur la plus grave pour la personne mise en cause ; elle doit être documentée comme l'évasion.
- Option B écartée : elle laisserait sans preuve la limite la plus lourde de conséquences.
- Option C écartée : la couverture serait invérifiable.
- Les attaques tenues sont publiées : elles disent ce qui résiste, pas seulement ce qui cède.

## Conséquences

- `tests/test_equipe_rouge.py` vérifie que chaque règle orientée du catalogue livré est visée par un cas.
- Le modèle de menace est révisé après T102 (§11) : résultats rattachés à C-01, C-02, RR-03, RR-04.
- Une règle orientée ajoutée au catalogue demande une attaque de plus, ou le test échoue.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

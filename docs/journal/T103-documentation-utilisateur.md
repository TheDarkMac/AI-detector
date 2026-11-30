# T103 — Documentation utilisateur et mentions d'avertissement

- **Branche** : `tache/T103-documentation-utilisateur`
- **Dates** : 2026-11-30
- **Exigences couvertes** : livrables 3 et 6 du cahier (§9) ; §10, « Responsabilité en cas de faux positif aux conséquences lourdes et mentions d'avertissement » ; NF-05 (énoncé repris), NF-11, NF-13, NF-14 ; H4, C-02, C-04, RR-02, RR-04, RR-05 du modèle de menace
- **Décisions** : ADR-0286 à ADR-0289
- **Errata** : aucun

## Objectif

Repris du [découpage](../00-plan/decoupage-taches.md) : « Documentation utilisateur et mentions d'avertissement », livrables 3 (lire un rapport, comprendre ce que l'outil ne peut pas affirmer) et 6 (mentions d'usage et d'avertissement). Demandé par TheDarkMac le 2026-11-30 (« T103 »).

## État initial

- PR [#52](https://github.com/TheDarkMac/AI-detector/pull/52) (T102) : les 16 vérifications vertes sur `578b30b` (CodeRabbit ignoré) ; mergée par l'assistant le 2026-11-30 à 08:51:50 UTC après le « Oui, merge si vert » puis le « Vérifie et merge » de TheDarkMac ; commit de merge `e69e121`. L'auto-merge de GitHub n'est pas permis sur le dépôt (essayé, refusé).
- Lancements de push sur `e69e121` : code 46385340730 et docs 46385340743 verts, vérifiés le 2026-11-30.
- Vingt-deux décisions et plusieurs journaux renvoyaient un point à T103 (codes de sortie, motifs de refus, isolation par système, `$OutputEncoding` de PowerShell, désactivation, limites, `vk --comparer`, journal, horodatage, traces hors de l'outil, glossaire utilisateur, mentions) ; NF-11, NF-13 et NF-14 étaient « partielles » en l'attendant. La responsabilité en cas de faux positif était « Reportée » au registre des arbitrages.
- Toujours en attente : voir le « Reste à faire » de T102 et des tâches qui le précèdent.

## Déroulé

1. Lecture des livrables 3 et 6 et du §6 du cahier, du registre des arbitrages, de chaque renvoi à T103 (décisions, journaux, matrice, modèle de menace, analyse des traitements, grille d'accessibilité), des textes du rapport (`textes.toml`), de l'aide de `vk`, des motifs de refus et des rapports d'évaluation et de l'équipe rouge.
2. Quatre questions à TheDarkMac, en un lot, toutes retenues sur recommandation : guide en pages Markdown dans `docs/utilisateur/` ([ADR-0286](../decisions/ADR-0286-guide-de-l-utilisateur-dans-docs.md)) ; mentions résumées au rapport, entières par `vk --mentions` ([ADR-0287](../decisions/ADR-0287-mentions-au-rapport-et-par-vk-mentions.md)) ; responsabilité par un constat tiré de la licence ([ADR-0288](../decisions/ADR-0288-responsabilite-par-la-licence.md)) ; aide en français, codes de sortie compris, erreurs de syntaxe d'argparse en anglais ([ADR-0289](../decisions/ADR-0289-aide-de-la-ligne-de-commande-en-francais.md)).
3. Branche `tache/T103-documentation-utilisateur` créée depuis `detector` à jour (`e69e121`).
4. Faits propres aux systèmes, vérifiés sur les pages officielles lues le 2026-11-30 : `$OutputEncoding` vaut par défaut un encodage UTF-8 sous PowerShell 7 et ASCII sous Windows PowerShell 5.1 (about_Preference_Variables, versions 7.6 et 5.1) ; la page about_Character_Encoding ne dit pas quel encodage PowerShell emploie pour relire la sortie d'un programme externe, laissé non vérifié ; fichier d'historique et `-HistorySaveStyle SaveNothing` de PSReadLine (Set-PSReadLineOption, about_PSReadLine) ; `HIST_IGNORE_SPACE` de zsh (page des options). Le manuel de Bash en ligne a répondu 429 (trop de requêtes) ; `HISTCONTROL` et `HISTFILE` pris dans la page de manuel de Bash 5.2.37 installée sur le poste. Options `-verify`, `-CAfile` et `-untrusted` d'`openssl ts` lues dans la page de manuel d'OpenSSL 3.5.9.
5. `textes.toml` : deux phrases ajoutées à l'avertissement ; tables `[aide]` et `[mentions]`. `cli.py` : groupes titrés en français, `-h` et `--version` ajoutés à la main, formateur `RawDescriptionHelpFormatter` au préfixe « utilisation : », `error` préfixée en français, épilogue des codes de sortie, option `--mentions`, seule.
6. Guide de l'utilisateur, sept pages : sommaire, mentions (générées depuis `textes.toml`), utiliser l'outil, lire un rapport, ce que l'outil ne peut pas affirmer, données et traces (énoncé de la conservation repris depuis `textes.toml`), glossaire (termes du rapport repris avec leur définition, autres termes). Chaque lien vers une décision vérifié ; neuf noms de fichiers d'ADR écrits de mémoire corrigés avant tout commit.
7. `tests/test_documentation_utilisateur.py` : mentions affichées, seules, contenu attendu, page identique ; licence livrée ; avertissement au rapport HTML et au terminal ; aide en français, codes de sortie, préfixe d'erreur ; pages, liens relatifs, options citées et décrites, codes, motifs de refus, raisons d'analyse non menée, restrictions manquantes, énoncé de la conservation, glossaire du rapport ; aucune tournure de certitude dans le guide et le `README.md`. `tests/test_cli.py` : « usage: » devient « utilisation : ».
8. `README.md` du dépôt récrit : ce que fait l'outil aujourd'hui (vingt-cinq techniques), renvois au guide et aux mentions, installation depuis le dépôt.
9. Documents tenus à jour : registre des arbitrages v1.16 (responsabilité tranchée), index des décisions, découpage v0.50, matrice (NF-05, NF-11, NF-13, NF-14), glossaire du projet v1.23, modèle de menace v1.7, analyse des traitements v1.1, grille d'accessibilité v1.1, `docs/README.md`, historique des vingt-deux décisions qui renvoyaient à T103.
10. Suite complète sous coverage, en 18 minutes 40 : 3 739 tests verts, 4 ignorés (lanceur de l'environnement virtuel, cjpeg de mozjpeg absent) ; couverture de tout le paquet et du banc à 100 % ; Ruff, mypy et markdownlint sans erreur ; matrice régénérée.
11. PR [#53](https://github.com/TheDarkMac/AI-detector/pull/53) ouverte vers `detector` (commits `aeae016`, `856c098`, `92c2fb5`, `6bde3b0`).

## Problèmes rencontrés

| Problème | Cause | Résolution |
| --- | --- | --- |
| Échappement `\u202e` du guide devenu le caractère lui-même (forçage de droite à gauche) | Outil d'écriture de l'assistant (piège connu) | Relevé des caractères invisibles dans les pages et les textes, échappement rétabli |
| Titre « … ou qu'il est authentique » et phrase « … qu'un fichier est authentique » refusés par le test NF-14 | Tournures de certitude, même niées | Récrits (« Un verdict : généré, retouché ou authentique », « ne prouve pas l'authenticité ») |
| `--locked` signalé comme option inconnue | Option d'uv, citée pour l'installation | Liste des options étrangères au test |
| Espace en tête d'un bloc de code (lint MD038) | Exemple de commande précédée d'une espace pour l'historique du shell | Exemple récrit en phrase |
| Manuel de Bash en ligne inaccessible (429) | Limite de requêtes du site | Page de manuel installée sur le poste, version citée |

## Écarts par rapport au découpage

- T103 change l'outil : option `--mentions`, aide en français et deux phrases de l'avertissement du rapport (ADR-0287, ADR-0289). Le catalogue, les schémas et les modules ne changent pas.

## Résultat

- Guide de l'utilisateur dans `docs/utilisateur/`, mentions par `vk --mentions` et résumées à chaque rapport ; NF-11, NF-13 et NF-14 « réalisées ».

## Reste à faire

- Relecture par TheDarkMac, dans la PR, des mentions et des deux phrases de l'avertissement (ADR-0287).
- Encodage employé par PowerShell pour relire la sortie d'un programme externe : non vérifié ; à confirmer sur un poste Windows, ou par une page de Microsoft qui le donne (ADR-0238).
- Guide d'installation à récrire quand une version contenant l'analyse sera publiée sur PyPI (ADR-0286).
- Configuration de conteneur vérifiée, recommandée sous Windows (ADR-0035, ADR-0081) : aucune n'est fournie.
- Communication hors du dépôt (annonce, page PyPI d'une version future) : à relire au regard de NF-14 au moment de sa publication.

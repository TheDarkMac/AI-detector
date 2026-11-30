# Recueil d'avis : gabarit de compte rendu

> Statut : **v1.0**, proposée dans la PR de T105. Document vivant : toute modification est inscrite à l'historique (§1).

Un compte rendu par participant, dans `avis/V-NN.md`, rédigé par l'animateur dans les deux jours, relu par le participant avant publication ([protocole §5](README.md#5-données-sur-les-participants), [ADR-0292](../../decisions/ADR-0292-donnees-des-participants.md)). Copier le bloc ci-dessous et le compléter ; rien qui désigne la personne : ni nom, ni employeur, ni ville, ni détail rare de son parcours. `tests/test_recueil.py` refuse une adresse électronique, un numéro de téléphone, ou un profil autre que « journaliste », « vérificateur de faits » ou « juriste ou enquêteur ».

````markdown
# V-NN — Compte rendu de séance

- **Profil** : journaliste | vérificateur de faits | juriste ou enquêteur
- **Ancienneté** : moins de 2 ans | 2 à 5 ans | 5 à 10 ans | plus de 10 ans
- **Séance** : AAAA-MM, en présence | en visioconférence
- **Prototype** : commit `xxxxxxx`, roue SHA-256 `…`, trousse construite le AAAA-MM-JJ
- **Poste** : celui du participant (système) | celui de l'animateur
- **Citations mot pour mot** : autorisées | non autorisées (reformulées)
- **Relu par le participant** : AAAA-MM-JJ

## Installation

Ce qui s'est passé, difficultés, aide donnée.

## Tâches

| Fichier | Conclusion dite | Lecture juste | Aide donnée | Ce qu'il ferait ensuite, remarques |
| --- | --- | --- | --- | --- |
| `f01.jpg` | générée / retouchée / authentique / ne sait pas / autre | oui / non / en partie | non / oui : laquelle | … |
| `f02.jpg` | … | … | … | … |
| `f03.png` | … | … | … | … |
| `f04.jpg` | … | … | … | … |
| `f05.jpg` | … | … | … | … |
| `f06.pdf` | … | … | … | … |
| `f07.docx` | … | … | … | … |
| `f08.jpg` | … | … | … | … |

**Erreurs graves** (conclure « généré » ou « retouché » sur un fichier authentique, ADR-0026) : aucune | fichiers concernés, et ce qui y a conduit.

**Fichier du participant** (facultatif) : analysé ou non ; ce qu'il a dit de l'utilité du résultat. Ni le fichier ni le rapport ne sont décrits.

## Questionnaire

Réponses résumées, par rubrique du questionnaire (profil exclu, déjà en tête) : fichiers reçus, lecture du rapport (notes de 1 à 5), ce qui manque (trois choix), l'outil, libre.

## Demandes et constats

| Demande ou constat | Rubrique du protocole (§1) | Suite proposée |
| --- | --- | --- |
| … | besoin / lecture / périmètre / usage | ADR à prendre / texte à corriger / aucune |
````

## 1. Historique

| Date | Version | Modification | Origine |
| --- | --- | --- | --- |
| 2026-11-30 | 1.0 | Création | T105 |

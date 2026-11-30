# ERR-0018 — T105 sautée dans l'ordre de la V1, puis T103 annoncée comme la dernière tâche

- **Date de constat** : 2026-11-30
- **Tâche en cours** : T105 (constat fait après le merge de T103)
- **Document ou élément touché** : ordre d'exécution du §4 du [découpage](../00-plan/decoupage-taches.md) ; journaux de T31 à T103 ; message de l'assistant à TheDarkMac du 2026-11-30
- **Nature** : exécution

## Ce qui était écrit ou fait

Le §4 du découpage place T105 dans la V1, « dans l'ordre », juste après T30 : « … T30 ; T105 ; T31 ; … ». Le journal de T30 l'a noté (« T105 : recueil d'avis sur prototype, désormais possible (ADR-0026) »). Les tâches suivantes sont pourtant passées directement de T30 à T31, et aucune n'a mené T105. Après le merge de T103, l'assistant a dit à TheDarkMac que T103 était la dernière tâche de la V1.

## Ce qui est juste

T105 restait à faire ; elle est menée maintenant, après T103, en deux temps ([ADR-0290](../decisions/ADR-0290-recueil-d-avis-en-deux-temps.md)). Le périmètre V1 était provisoire depuis ADR-0012 et l'est resté : les tâches menées entre T31 et T103 l'ont été sans l'avis de vérificateurs que l'ordre prévoyait de recueillir avant elles.

## Comment l'erreur a été trouvée

Relecture du §4 du découpage par l'assistant, après le merge de T103, en cherchant la tâche suivante.

## Cause

Chaque journal citait les « prochaines tâches » d'après la liste des tâches de code qui restaient, sans relire la ligne du §4. T105 ne produit pas de code de l'outil : elle n'apparaissait dans aucune de ces listes. Rien ne vérifiait que chaque tâche V1 du §4 avait un journal.

## Correction appliquée

- T105 menée : protocole, documents et trousse (PR de T105) ; avis et décisions au complément de T105.
- Découpage v0.51 : T105 précisée, l'écart d'ordre noté au §4.

## Prévention

Avant d'annoncer la tâche suivante ou la fin d'une version, l'assistant relit la ligne « V1, dans l'ordre » du §4 et la compare à l'index du journal ; une tâche V1 sans entrée au journal est citée. Un test n'est pas ajouté : le §4 mêle tâches, compléments et plages (« T90 → T92 ») écrits en prose, qu'un test ne lirait qu'au prix d'un format imposé à ce paragraphe.

## Historique

| Date | Modification |
| --- | --- |
| 2026-11-30 | Création |

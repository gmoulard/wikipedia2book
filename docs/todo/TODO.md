# TODO

Feuille de route de Wikipedia2Book (spécifications : [fonctionnelle](../FunctionalSpec.fr.md), [technique](../TechnicalSpec.fr.md)).

**Priorité** (demande du 30/12/2026) : chercher et ajouter les livres existants des contributeurs passe avant la génération de livres par MCP. Leurs lots sont en tête du tableau « Lots » (les lots `[!]` sont sautés), devant les lots de génération par thème.

États : `[ ]` à faire ; `[~]` en cours (fait en partie, ou une vérification automatisable n'est pas encore passée) ; `[?]` à valider par une personne (tout ce qui est automatisable est passé, il reste un constat humain, décrit dans « Validation humaine attendue » de la fiche : ces actions sont déplacées dans [Actions à valider](Todo-a-valider.md) et passent dans [Actions réalisées](Todo-done.md) en `[x]` une fois le constat fait) ; `[!]` bloqué (attend une décision, un accès ou un matériel : la raison est dite) ; `[x]` réalisé et validé. Chaque action ouverte tient sur une ligne et dit de quoi elle dépend (« Dépend de : ») ; son détail et ses critères d'acceptation sont dans sa fiche `item/<identifiant>.md` (`h` à la place de `:` dans le nom du fichier). Elle n'est cochée `[x]` qu'une fois ses critères constatés, puis déplacée dans [Actions réalisées](Todo-done.md). Les tâches manuelles de l'utilisateur sont dans [todoManuel.md](todoManuel.md). Les actions `[~]` d'avant le 2026-12-22 peuvent encore attendre un constat humain : elles passent en `[?]` quand on les revoit.

> **Livres dans toutes les langues** : le blocage des livres non français du 30/12/2026 (« français seulement ») est levé le 30/12/2026 à la demande de l'utilisateur. **Livres générés (MCP)** : français et anglais ; dans chaque autre langue, 10 livres seulement (demande du 30/12/2026). L'espagnol, l'italien et l'allemand en ont déjà davantage : ne pas y en ajouter, même si une fiche demande 5 langues. Cette limite ne concerne pas les livres des contributeurs. **Ne supprimer aucun livre déjà généré**, dans aucune langue, même au-delà de cette limite ou en cas de doublon (demande du 30/12/2026).

## Lots

Groupes d'actions cohérents, réalisés chacun par le sous-agent `todo` (une action = un commit).

| Lot | Titre | Actions | Dépend de | État |
|-----|-------|---------|-----------|------|
| LOT-48 | Livres des contributeurs en français : recherche des livres restants | TODO-30dec26-10:03-930, TODO-30dec26-10:03-935, TODO-30dec26-10:03-674 | aucun | [ ] |
| LOT-29 | Bibliothèque des livres existants : anglais (en) | TODO-30dec26-09:54-961 | aucun | [~] claude/pensive-cray-1zau6l |
| LOT-30 | Bibliothèque des livres existants : espagnol (es) | TODO-30dec26-09:54-253 | LOT-29 | [?] claude/zealous-fermi-gzczyj |
| LOT-31 | Bibliothèque des livres existants : italien (it) | TODO-30dec26-09:54-283 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-32 | Bibliothèque des livres existants : allemand (de) | TODO-30dec26-09:54-235 | LOT-29 | [~] agent-lot32-de-b71 · claude/pensive-cray-1zau6l · 2026-12-30 17:11 |
| LOT-33 | Bibliothèque des livres existants : portugais (pt) | TODO-30dec26-09:54-994 | LOT-29 | [?] claude/zealous-fermi-gzczyj |
| LOT-34 | Bibliothèque des livres existants : néerlandais (nl) | TODO-30dec26-09:54-230 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-35 | Bibliothèque des livres existants : turc (tr) | TODO-30dec26-09:54-38 | LOT-29 | [~] agent-lot35-tr-b20 · claude/pensive-cray-1zau6l · 2026-12-31 16:25 |
| LOT-36 | Bibliothèque des livres existants : chinois (zh) | TODO-30dec26-09:54-494 | LOT-29 | [?] claude/zealous-fermi-gzczyj |
| LOT-37 | Bibliothèque des livres existants : japonais (ja) | TODO-30dec26-09:54-417 | LOT-29 | [~] agent-ja-lot37 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-38 | Bibliothèque des livres existants : arabe (ar) | TODO-30dec26-09:54-928 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-39 | Bibliothèque des livres existants : persan (fa) | TODO-30dec26-09:54-344 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-40 | Bibliothèque des livres existants : russe (ru) | TODO-30dec26-09:54-479 | LOT-29 | [?] claude/zealous-fermi-gzczyj |
| LOT-41 | Bibliothèque des livres existants : polonais (pl) | TODO-30dec26-09:54-789 | LOT-29 | [~] agent-lot41-pl-9b2 · claude/pensive-cray-1zau6l · 2026-12-31 16:25 |
| LOT-42 | Bibliothèque des livres existants : indonésien (id) | TODO-30dec26-09:54-881 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-43 | Bibliothèque des livres existants : tchèque (cs) | TODO-30dec26-09:54-892 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-44 | Bibliothèque des livres existants : coréen (ko) | TODO-30dec26-09:54-592 | LOT-29 | [~] agent-lot44-ko-7c3 · claude/pensive-cray-1zau6l · 2026-12-30 17:11 |
| LOT-45 | Bibliothèque des livres existants : vietnamien (vi) | TODO-30dec26-09:54-440 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-46 | Bibliothèque des livres existants : ukrainien (uk) | TODO-30dec26-09:54-482 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-47 | Bibliothèque des livres existants : hongrois (hu) | TODO-30dec26-09:54-316 | LOT-29 | [~] claude/pensive-cray-1zau6l |
| LOT-4 | Livres : Géographie et destinations | TODO-30dec26-00:25-511, TODO-30dec26-00:25-450, TODO-30dec26-00:25-337, TODO-30dec26-00:25-163, TODO-30dec26-00:25-159, TODO-30dec26-00:25-105, TODO-30dec26-00:25-861, TODO-30dec26-00:25-856, TODO-30dec26-00:25-903, TODO-30dec26-00:25-183, TODO-30dec26-00:25-270, TODO-30dec26-00:25-312, TODO-30dec26-00:25-247, TODO-30dec26-00:25-248, TODO-30dec26-00:25-975 | aucun | [~] agent-915-lot4 · claude/pensive-cray-1zau6l · 2026-12-30 09:59 |
| LOT-5 | Livres : Exploration et aventure | TODO-30dec26-00:25-573, TODO-30dec26-00:25-233, TODO-30dec26-00:25-99, TODO-30dec26-00:25-181, TODO-30dec26-00:25-636, TODO-30dec26-00:25-276, TODO-30dec26-00:25-649, TODO-30dec26-00:25-767, TODO-30dec26-00:25-532, TODO-30dec26-00:25-929, TODO-30dec26-00:25-438, TODO-30dec26-00:25-180, TODO-30dec26-00:25-898, TODO-30dec26-00:25-835, TODO-30dec26-00:25-565 | aucun | [~] agent-3179-lot5 · claude/pensive-cray-1zau6l · 2026-12-30 09:58 |
| LOT-6 | Livres : Mer et navigation | TODO-30dec26-00:25-633, TODO-30dec26-00:25-988, TODO-30dec26-00:25-174, TODO-30dec26-00:25-591, TODO-30dec26-00:25-634, TODO-30dec26-00:25-569, TODO-30dec26-00:25-519, TODO-30dec26-00:25-738, TODO-30dec26-00:25-216, TODO-30dec26-00:25-652, TODO-30dec26-00:25-103, TODO-30dec26-00:25-187, TODO-30dec26-00:25-928, TODO-30dec26-00:25-719, TODO-30dec26-00:25-944 | aucun | [~] agent-lot6-7c41 · claude/pensive-cray-1zau6l · 2026-12-30 09:58 |
| LOT-7 | Livres : Sports | TODO-30dec26-00:25-324, TODO-30dec26-00:25-881, TODO-30dec26-00:25-200, TODO-30dec26-00:25-535, TODO-30dec26-00:25-765, TODO-30dec26-00:25-443, TODO-30dec26-00:25-985, TODO-30dec26-00:25-475, TODO-30dec26-00:25-786, TODO-30dec26-00:25-733, TODO-30dec26-00:25-29, TODO-30dec26-00:25-579, TODO-30dec26-00:25-218, TODO-30dec26-00:25-434, TODO-30dec26-00:25-20, TODO-30dec26-01:28-236, TODO-30dec26-06:16-203, TODO-30dec26-06:16-686 | aucun | [~] session_01GwDBoWBNAFPDVsV5rYX6xu-lot7 · main · 2026-12-30 10:20 |
| LOT-8 | Livres : Physique et chimie | TODO-30dec26-00:25-137, TODO-30dec26-00:25-967, TODO-30dec26-00:25-562, TODO-30dec26-00:25-196, TODO-30dec26-00:25-127, TODO-30dec26-00:25-104, TODO-30dec26-00:25-354, TODO-30dec26-00:25-517, TODO-30dec26-00:25-958, TODO-30dec26-00:25-886, TODO-30dec26-00:25-515, TODO-30dec26-00:25-281, TODO-30dec26-00:25-244, TODO-30dec26-00:25-152, TODO-30dec26-00:25-326 | aucun | [~] session_01GwDBoWBNAFPDVsV5rYX6xu-lot8 · main · 2026-12-30 10:20 |
| LOT-9 | Livres : Terre, roches et climat | TODO-30dec26-00:25-397, TODO-30dec26-00:25-430, TODO-30dec26-00:25-102, TODO-30dec26-00:25-966, TODO-30dec26-00:25-109, TODO-30dec26-00:25-756, TODO-30dec26-00:25-776, TODO-30dec26-00:25-393, TODO-30dec26-00:25-883, TODO-30dec26-00:25-868, TODO-30dec26-00:25-908, TODO-30dec26-00:25-616, TODO-30dec26-00:25-22, TODO-30dec26-00:25-882, TODO-30dec26-00:25-972 | aucun | [~] session_01GwDBoWBNAFPDVsV5rYX6xu-lot9 · main · 2026-12-30 10:20 |
| LOT-10 | Livres : Animaux | TODO-30dec26-00:25-39, TODO-30dec26-00:25-969, TODO-30dec26-00:25-40, TODO-30dec26-00:25-15, TODO-30dec26-00:25-921, TODO-30dec26-00:25-826, TODO-30dec26-00:25-360, TODO-30dec26-00:25-618, TODO-30dec26-00:25-86, TODO-30dec26-00:25-889, TODO-30dec26-00:25-16, TODO-30dec26-00:25-644, TODO-30dec26-00:25-160, TODO-30dec26-00:25-841, TODO-30dec26-00:25-708 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-11 | Livres : Plantes et jardin | TODO-30dec26-00:25-287, TODO-30dec26-00:25-571, TODO-30dec26-00:25-793, TODO-30dec26-00:25-463, TODO-30dec26-00:25-931, TODO-30dec26-00:25-621, TODO-30dec26-00:25-101, TODO-30dec26-00:25-158, TODO-30dec26-00:25-7, TODO-30dec26-00:25-265, TODO-30dec26-00:25-501, TODO-30dec26-00:25-332, TODO-30dec26-00:25-728, TODO-30dec26-00:25-994, TODO-30dec26-00:25-552 | aucun | [ ] |
| LOT-12 | Livres : Cuisine et boissons | TODO-30dec26-00:25-126, TODO-30dec26-00:25-291, TODO-30dec26-00:25-954, TODO-30dec26-00:25-782, TODO-30dec26-00:25-150, TODO-30dec26-00:25-436, TODO-30dec26-00:25-572, TODO-30dec26-00:25-959, TODO-30dec26-00:25-432, TODO-30dec26-00:25-638, TODO-30dec26-00:25-697, TODO-30dec26-00:25-254, TODO-30dec26-00:25-509, TODO-30dec26-00:25-770, TODO-30dec26-00:25-309 | aucun | [ ] |
| LOT-13 | Livres : Santé et corps | TODO-30dec26-00:25-505, TODO-30dec26-00:25-732, TODO-30dec26-00:25-133, TODO-30dec26-00:25-114, TODO-30dec26-00:25-906, TODO-30dec26-00:25-382, TODO-30dec26-00:25-731, TODO-30dec26-00:25-987, TODO-30dec26-00:25-107, TODO-30dec26-00:25-220, TODO-30dec26-00:25-942, TODO-30dec26-00:25-198, TODO-30dec26-00:25-414, TODO-30dec26-00:25-497, TODO-30dec26-00:25-420 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-14 | Livres : Techniques et ingénierie | TODO-30dec26-00:25-620, TODO-30dec26-00:25-56, TODO-30dec26-00:25-79, TODO-30dec26-00:25-208, TODO-30dec26-00:25-880, TODO-30dec26-00:25-557, TODO-30dec26-00:25-162, TODO-30dec26-00:25-957, TODO-30dec26-00:25-444, TODO-30dec26-00:25-4, TODO-30dec26-00:25-524, TODO-30dec26-00:25-372, TODO-30dec26-00:25-720, TODO-30dec26-00:25-941, TODO-30dec26-00:25-585 | aucun | [ ] |
| LOT-15 | Livres : Numérique | TODO-30dec26-00:25-787, TODO-30dec26-00:25-365, TODO-30dec26-00:25-631, TODO-30dec26-00:25-580, TODO-30dec26-00:25-386, TODO-30dec26-00:25-493, TODO-30dec26-00:25-484, TODO-30dec26-00:25-619, TODO-30dec26-00:25-534, TODO-30dec26-00:25-872, TODO-30dec26-00:25-255, TODO-30dec26-00:25-219, TODO-30dec26-00:25-920, TODO-30dec26-00:25-695, TODO-30dec26-00:25-189 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-16 | Livres : Arts visuels et architecture | TODO-30dec26-00:25-0, TODO-30dec26-00:25-85, TODO-30dec26-00:25-135, TODO-30dec26-00:25-488, TODO-30dec26-00:25-428, TODO-30dec26-00:25-702, TODO-30dec26-00:25-426, TODO-30dec26-00:25-710, TODO-30dec26-00:25-343, TODO-30dec26-00:25-245, TODO-30dec26-00:25-753, TODO-30dec26-00:25-668, TODO-30dec26-00:25-977, TODO-30dec26-00:25-286, TODO-30dec26-00:25-927 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-17 | Livres : Musique et spectacle | TODO-30dec26-00:25-918, TODO-30dec26-00:25-582, TODO-30dec26-00:25-836, TODO-30dec26-00:25-120, TODO-30dec26-00:25-849, TODO-30dec26-00:25-650, TODO-30dec26-00:25-833, TODO-30dec26-00:25-395, TODO-30dec26-00:25-709, TODO-30dec26-00:25-318, TODO-30dec26-00:25-760, TODO-30dec26-00:25-543, TODO-30dec26-00:25-70, TODO-30dec26-00:25-472, TODO-30dec26-00:25-408 | aucun | [ ] |
| LOT-18 | Livres : Littérature et langues | TODO-30dec26-00:25-805, TODO-30dec26-00:25-239, TODO-30dec26-00:25-73, TODO-30dec26-00:25-774, TODO-30dec26-00:25-246, TODO-30dec26-00:25-955, TODO-30dec26-00:25-604, TODO-30dec26-00:25-584, TODO-30dec26-00:25-829, TODO-30dec26-00:25-507, TODO-30dec26-00:25-249, TODO-30dec26-00:25-632, TODO-30dec26-00:25-250, TODO-30dec26-00:25-190, TODO-30dec26-00:25-660 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-19 | Livres : Société, droit et idées | TODO-30dec26-00:25-602, TODO-30dec26-00:25-696, TODO-30dec26-00:25-89, TODO-30dec26-00:25-92, TODO-30dec26-00:25-268, TODO-30dec26-00:25-19, TODO-30dec26-00:25-651, TODO-30dec26-00:25-761, TODO-30dec26-00:25-10, TODO-30dec26-00:25-8, TODO-30dec26-00:25-81, TODO-30dec26-00:25-264, TODO-30dec26-00:25-379, TODO-30dec26-00:25-503, TODO-30dec26-00:25-838 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-20 | Livres : Loisirs et collections | TODO-30dec26-00:25-300, TODO-30dec26-00:25-362, TODO-30dec26-00:25-807, TODO-30dec26-00:25-726, TODO-30dec26-00:25-284, TODO-30dec26-00:25-422, TODO-30dec26-00:25-808, TODO-30dec26-00:25-294, TODO-30dec26-00:25-762, TODO-30dec26-00:25-134, TODO-30dec26-00:25-789, TODO-30dec26-00:25-892, TODO-30dec26-00:25-206, TODO-30dec26-00:25-646, TODO-30dec26-00:25-993 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-21 | Livres : Personnages marquants | TODO-30dec26-00:25-666, TODO-30dec26-00:25-568, TODO-30dec26-00:25-474, TODO-30dec26-00:25-758, TODO-30dec26-00:25-396, TODO-30dec26-00:25-53, TODO-30dec26-00:25-273, TODO-30dec26-00:25-413, TODO-30dec26-00:25-186, TODO-30dec26-00:25-949, TODO-30dec26-00:25-188, TODO-30dec26-00:25-371, TODO-30dec26-00:25-217, TODO-30dec26-00:25-184, TODO-30dec26-00:25-207 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-22 | Livres : Métiers et savoir-faire | TODO-30dec26-00:25-523, TODO-30dec26-00:25-844, TODO-30dec26-00:25-357, TODO-30dec26-00:25-999, TODO-30dec26-00:25-558, TODO-30dec26-00:25-387, TODO-30dec26-00:25-915, TODO-30dec26-00:25-873, TODO-30dec26-00:25-117, TODO-30dec26-00:25-442, TODO-30dec26-00:25-446, TODO-30dec26-00:25-667, TODO-30dec26-00:25-108, TODO-30dec26-00:25-76, TODO-30dec26-00:25-74 | aucun | [ ] |
| LOT-24 | Livres : Sexualité et érotisme (adultes) | TODO-30dec26-00:26-562, TODO-30dec26-00:26-316, TODO-30dec26-00:26-21, TODO-30dec26-09:40-200 | aucun | [~] ouverture depuis le site publié à vérifier |
| LOT-25 | Livres : plan de lecture et doublons (1/4) | TODO-30dec26-06:49-182, TODO-30dec26-06:49-850, TODO-30dec26-06:49-343, TODO-30dec26-06:49-193, TODO-30dec26-06:49-504, TODO-30dec26-06:49-567, TODO-30dec26-06:49-378 | aucun | [~] claude/sharp-bell-xprhl5 |
| LOT-26 | Livres : plan de lecture et doublons (2/4) | TODO-30dec26-06:49-158, TODO-30dec26-06:49-167, TODO-30dec26-06:49-273, TODO-30dec26-06:49-849, TODO-30dec26-06:49-728, TODO-30dec26-06:49-814, TODO-30dec26-06:49-20 | aucun | [~] claude/sharp-bell-xprhl5 |
| LOT-27 | Livres : plan de lecture et doublons (3/4) | TODO-30dec26-06:49-114, TODO-30dec26-06:49-177, TODO-30dec26-06:49-46, TODO-30dec26-06:49-815, TODO-30dec26-06:49-68, TODO-30dec26-06:49-963, TODO-30dec26-06:49-224 | aucun | [~] claude/sharp-bell-xprhl5 |
| LOT-28 | Livres : plan de lecture et doublons (4/4) | TODO-30dec26-06:49-485, TODO-30dec26-06:49-201, TODO-30dec26-06:49-42, TODO-30dec26-06:49-469, TODO-30dec26-06:49-234, TODO-30dec26-06:49-880 | aucun | [~] claude/sharp-bell-xprhl5 |
| LOT-50 | Livres générés (MCP) en portugais : 10 livres (pt) | TODO-30dec26-16:50-170 | LOT-49, LOT-33 | [?] claude/zealous-fermi-gzczyj |
| LOT-51 | Livres générés (MCP) en néerlandais : 10 livres (nl) | TODO-30dec26-16:50-583 | LOT-49, LOT-34 | [?] claude/zealous-fermi-gzczyj |
| LOT-52 | Livres générés (MCP) en turc : 10 livres (tr) | TODO-30dec26-16:50-607 | LOT-49, LOT-35 | [ ] |
| LOT-53 | Livres générés (MCP) en chinois : 10 livres (zh) | TODO-30dec26-16:50-7 | LOT-49, LOT-36 | [?] claude/zealous-fermi-gzczyj |
| LOT-54 | Livres générés (MCP) en japonais : 10 livres (ja) | TODO-30dec26-16:50-350 | LOT-49, LOT-37 | [?] claude/zealous-fermi-gzczyj |
| LOT-55 | Livres générés (MCP) en arabe : 10 livres (ar) | TODO-30dec26-16:50-178 | LOT-49, LOT-38 | [?] claude/zealous-fermi-gzczyj |
| LOT-56 | Livres générés (MCP) en persan : 10 livres (fa) | TODO-30dec26-16:50-646 | LOT-49, LOT-39 | [?] claude/zealous-fermi-gzczyj |
| LOT-57 | Livres générés (MCP) en russe : 10 livres (ru) | TODO-30dec26-16:50-624 | LOT-49, LOT-40 | [?] claude/zealous-fermi-gzczyj |
| LOT-58 | Livres générés (MCP) en polonais : 10 livres (pl) | TODO-30dec26-16:50-148 | LOT-49, LOT-41 | [ ] |
| LOT-59 | Livres générés (MCP) en indonésien : 10 livres (id) | TODO-30dec26-16:50-773 | LOT-49, LOT-42 | [?] claude/zealous-fermi-gzczyj |
| LOT-60 | Livres générés (MCP) en tchèque : 10 livres (cs) | TODO-30dec26-16:50-633 | LOT-49, LOT-43 | [?] claude/zealous-fermi-gzczyj |
| LOT-61 | Livres générés (MCP) en coréen : 10 livres (ko) | TODO-30dec26-16:50-810 | LOT-49, LOT-44 | [?] claude/zealous-fermi-gzczyj |
| LOT-62 | Livres générés (MCP) en vietnamien : 10 livres (vi) | TODO-30dec26-16:50-304 | LOT-49, LOT-45 | [ ] |
| LOT-63 | Livres générés (MCP) en ukrainien : 10 livres (uk) | TODO-30dec26-16:50-44 | LOT-49, LOT-46 | [?] claude/zealous-fermi-gzczyj |
| LOT-64 | Livres générés (MCP) en hongrois : 10 livres (hu) | TODO-30dec26-16:50-268 | LOT-49, LOT-47 | [?] claude/zealous-fermi-gzczyj |

## 0. Suivi et statistiques

Tout est réalisé : voir [Actions réalisées](Todo-done.md).

## 1. Nouvelles fonctionnalités

- [~] **[TODO-30dec26-10:03-935](item/TODO-30dec26-10h03-935.md)**: Bibliothèque en français : d'autres livres des pages personnelles de contributeurs (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié (210 livres ajoutés).
- [~] **[TODO-30dec26-10:03-674](item/TODO-30dec26-10h03-674.md)**: Bibliothèque en français : photos manquantes des livres des contributeurs (demande du 30/12/2026). Dépend de : aucune. Reste : photo de 8 livres (255 changées).
- [~] **[TODO-30dec26-00:25-105](item/TODO-30dec26-00h25-105.md)**: Livre « L'Islande » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-861](item/TODO-30dec26-00h25-861.md)**: Livre « La Norvège » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-856](item/TODO-30dec26-00h25-856.md)**: Livre « L'Écosse » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-903](item/TODO-30dec26-00h25-903.md)**: Livre « La Grèce d'aujourd'hui » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-183](item/TODO-30dec26-00h25-183.md)**: Livre « Le Maroc » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-270](item/TODO-30dec26-00h25-270.md)**: Livre « Le Québec » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-312](item/TODO-30dec26-00h25-312.md)**: Livre « Madagascar » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-247](item/TODO-30dec26-00h25-247.md)**: Livre « La Nouvelle-Zélande » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-248](item/TODO-30dec26-00h25-248.md)**: Livre « L'Antarctique » dans la bibliothèque des livres (demande du 30/12/2026) : français fait, anglais à faire. Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-975](item/TODO-30dec26-00h25-975.md)**: Livre « La Méditerranée » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-767](item/TODO-30dec26-00h25-767.md)**: Livre « Les navigateurs solitaires » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-898](item/TODO-30dec26-00h25-898.md)**: Livre « Les trésors engloutis » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-633](item/TODO-30dec26-00h25-633.md)**: Livre « La météo marine » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-174](item/TODO-30dec26-00h25-174.md)**: Livre « Les nœuds et le matelotage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-591](item/TODO-30dec26-00h25-591.md)**: Livre « La navigation astronomique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-569](item/TODO-30dec26-00h25-569.md)**: Livre « La course au large » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-519](item/TODO-30dec26-00h25-519.md)**: Livre « La marine marchande » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-216](item/TODO-30dec26-00h25-216.md)**: Livre « La construction navale » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-652](item/TODO-30dec26-00h25-652.md)**: Livre « Les vieux gréements » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-719](item/TODO-30dec26-00h25-719.md)**: Livre « Le sauvetage en mer » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-515](item/TODO-30dec26-00h25-515.md)**: Livre « La météorologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-39](item/TODO-30dec26-00h25-39.md)**: Livre « Les chevaux » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-969](item/TODO-30dec26-00h25-969.md)**: Livre « Les insectes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-40](item/TODO-30dec26-00h25-40.md)**: Livre « Les araignées » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-15](item/TODO-30dec26-00h25-15.md)**: Livre « Les serpents » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-921](item/TODO-30dec26-00h25-921.md)**: Livre « Les tortues, lézards et grenouilles » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-826](item/TODO-30dec26-00h25-826.md)**: Livre « Les poissons d'eau douce » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-360](item/TODO-30dec26-00h25-360.md)**: Livre « Les loups » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-618](item/TODO-30dec26-00h25-618.md)**: Livre « Les ours » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-86](item/TODO-30dec26-00h25-86.md)**: Livre « Les grands félins » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-889](item/TODO-30dec26-00h25-889.md)**: Livre « Les primates » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-16](item/TODO-30dec26-00h25-16.md)**: Livre « Les éléphants » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-644](item/TODO-30dec26-00h25-644.md)**: Livre « Les rapaces » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-160](item/TODO-30dec26-00h25-160.md)**: Livre « Les animaux de la ferme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-841](item/TODO-30dec26-00h25-841.md)**: Livre « Les fourmis et les termites » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-708](item/TODO-30dec26-00h25-708.md)**: Livre « La vie des abysses » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-287](item/TODO-30dec26-00h25-287.md)**: Livre « Les plantes médicinales » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-571](item/TODO-30dec26-00h25-571.md)**: Livre « Le potager » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-793](item/TODO-30dec26-00h25-793.md)**: Livre « Les arbres fruitiers » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-463](item/TODO-30dec26-00h25-463.md)**: Livre « Les roses » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-931](item/TODO-30dec26-00h25-931.md)**: Livre « Les orchidées » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-621](item/TODO-30dec26-00h25-621.md)**: Livre « Les bonsaïs » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-101](item/TODO-30dec26-00h25-101.md)**: Livre « Les plantes carnivores » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-158](item/TODO-30dec26-00h25-158.md)**: Livre « Les fougères et les mousses » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-7](item/TODO-30dec26-00h25-7.md)**: Livre « Les plantes toxiques » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-265](item/TODO-30dec26-00h25-265.md)**: Livre « La permaculture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-501](item/TODO-30dec26-00h25-501.md)**: Livre « Les céréales » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-332](item/TODO-30dec26-00h25-332.md)**: Livre « Les algues » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-728](item/TODO-30dec26-00h25-728.md)**: Livre « Les jardins remarquables » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-994](item/TODO-30dec26-00h25-994.md)**: Livre « La cueillette sauvage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-552](item/TODO-30dec26-00h25-552.md)**: Livre « L'apiculture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-126](item/TODO-30dec26-00h25-126.md)**: Livre « La cuisine italienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-291](item/TODO-30dec26-00h25-291.md)**: Livre « La cuisine chinoise » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-954](item/TODO-30dec26-00h25-954.md)**: Livre « La cuisine indienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-782](item/TODO-30dec26-00h25-782.md)**: Livre « La cuisine libanaise » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-150](item/TODO-30dec26-00h25-150.md)**: Livre « La cuisine mexicaine » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-436](item/TODO-30dec26-00h25-436.md)**: Livre « La cuisine végétarienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-572](item/TODO-30dec26-00h25-572.md)**: Livre « La bière » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-770](item/TODO-30dec26-00h25-770.md)**: Livre « L'huile d'olive » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-505](item/TODO-30dec26-00h25-505.md)**: Livre « Le cerveau et les neurosciences » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-732](item/TODO-30dec26-00h25-732.md)**: Livre « La nutrition » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-133](item/TODO-30dec26-00h25-133.md)**: Livre « Le sommeil » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-114](item/TODO-30dec26-00h25-114.md)**: Livre « Les vaccins » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-906](item/TODO-30dec26-00h25-906.md)**: Livre « Les épidémies » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-484](item/TODO-30dec26-00h25-484.md)**: Livre « Wikipédia et les communs » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-85](item/TODO-30dec26-00h25-85.md)**: Livre « L'art moderne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-135](item/TODO-30dec26-00h25-135.md)**: Livre « La sculpture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-246](item/TODO-30dec26-00h25-246.md)**: Livre « Les contes et légendes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-379](item/TODO-30dec26-00h25-379.md)**: Livre « Les migrations humaines » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-807](item/TODO-30dec26-00h25-807.md)**: Livre « Les jeux de cartes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:25-949](item/TODO-30dec26-00h25-949.md)**: Livre « Les femmes scientifiques » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:26-562](item/TODO-30dec26-00h26-562.md)**: Livre « La sexualité » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:26-316](item/TODO-30dec26-00h26-316.md)**: Livre « Le BDSM » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-00:26-21](item/TODO-30dec26-00h26-21.md)**: Livre « La littérature érotique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-09:40-200](item/TODO-30dec26-09h40-200.md)**: Livre « Le libertinage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié.
- [~] **[TODO-30dec26-09:54-961](item/TODO-30dec26-09h54-961.md)**: Bibliothèque en anglais : les livres existants des contributeurs (en) (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-09:54-253](item/TODO-30dec26-09h54-253.md)**: Bibliothèque en espagnol : les livres existants des contributeurs (es) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-09:54-283](item/TODO-30dec26-09h54-283.md)**: Bibliothèque en italien : les livres existants des contributeurs (it) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-235](item/TODO-30dec26-09h54-235.md)**: Bibliothèque en allemand : les livres existants des contributeurs (de) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-994](item/TODO-30dec26-09h54-994.md)**: Bibliothèque en portugais : les livres existants des contributeurs (pt) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-230](item/TODO-30dec26-09h54-230.md)**: Bibliothèque en néerlandais : les livres existants des contributeurs (nl) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-38](item/TODO-30dec26-09h54-38.md)**: Bibliothèque en turc : les livres existants des contributeurs (tr) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-494](item/TODO-30dec26-09h54-494.md)**: Bibliothèque en chinois : les livres existants des contributeurs (zh) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-417](item/TODO-30dec26-09h54-417.md)**: Bibliothèque en japonais : les livres existants des contributeurs (ja) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-344](item/TODO-30dec26-09h54-344.md)**: Bibliothèque en persan : les livres existants des contributeurs (fa) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-479](item/TODO-30dec26-09h54-479.md)**: Bibliothèque en russe : les livres existants des contributeurs (ru) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-789](item/TODO-30dec26-09h54-789.md)**: Bibliothèque en polonais : les livres existants des contributeurs (pl) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-881](item/TODO-30dec26-09h54-881.md)**: Bibliothèque en indonésien : les livres existants des contributeurs (id) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-09:54-892](item/TODO-30dec26-09h54-892.md)**: Bibliothèque en tchèque : les livres existants des contributeurs (cs) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-592](item/TODO-30dec26-09h54-592.md)**: Bibliothèque en coréen : les livres existants des contributeurs (ko) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-09:54-440](item/TODO-30dec26-09h54-440.md)**: Bibliothèque en vietnamien : les livres existants des contributeurs (vi) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-482](item/TODO-30dec26-09h54-482.md)**: Bibliothèque en ukrainien : les livres existants des contributeurs (uk) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-09:54-316](item/TODO-30dec26-09h54-316.md)**: Bibliothèque en hongrois : les livres existants des contributeurs (hu) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-16:50-583](item/TODO-30dec26-16h50-583.md)**: Livres générés (MCP) en néerlandais : 10 livres (nl) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-230.
- [ ] **[TODO-30dec26-16:50-607](item/TODO-30dec26-16h50-607.md)**: Livres générés (MCP) en turc : 10 livres (tr) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-38.
- [ ] **[TODO-30dec26-16:50-178](item/TODO-30dec26-16h50-178.md)**: Livres générés (MCP) en arabe : 10 livres (ar) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-928.
- [ ] **[TODO-30dec26-16:50-646](item/TODO-30dec26-16h50-646.md)**: Livres générés (MCP) en persan : 10 livres (fa) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-344.
- [ ] **[TODO-30dec26-16:50-148](item/TODO-30dec26-16h50-148.md)**: Livres générés (MCP) en polonais : 10 livres (pl) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-789.
- [ ] **[TODO-30dec26-16:50-773](item/TODO-30dec26-16h50-773.md)**: Livres générés (MCP) en indonésien : 10 livres (id) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-881.
- [ ] **[TODO-30dec26-16:50-633](item/TODO-30dec26-16h50-633.md)**: Livres générés (MCP) en tchèque : 10 livres (cs) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-892.
- [ ] **[TODO-30dec26-16:50-810](item/TODO-30dec26-16h50-810.md)**: Livres générés (MCP) en coréen : 10 livres (ko) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-592.
- [ ] **[TODO-30dec26-16:50-304](item/TODO-30dec26-16h50-304.md)**: Livres générés (MCP) en vietnamien : 10 livres (vi) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-440.
- [ ] **[TODO-30dec26-16:50-44](item/TODO-30dec26-16h50-44.md)**: Livres générés (MCP) en ukrainien : 10 livres (uk) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-482.
- [ ] **[TODO-30dec26-16:50-268](item/TODO-30dec26-16h50-268.md)**: Livres générés (MCP) en hongrois : 10 livres (hu) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-316.

## 2. Améliorations possibles

- [ ] **[TODO-30dec26-06:49-182](item/TODO-30dec26-06h49-182.md)**: Plan de lecture du livre « Le kayak » en anglais, espagnol, italien et allemand, sans doublons (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-850](item/TODO-30dec26-06h49-850.md)**: Plan de lecture et doublons des livres des départements (`docs/books/france/`) et des fleuves (`docs/books/fleuves/`) (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-343](item/TODO-30dec26-06h49-343.md)**: Plan de lecture en chapitres et doublons des livres du thème « Sports et jeux » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-193](item/TODO-30dec26-06h49-193.md)**: Plan de lecture en chapitres et doublons des livres du thème « Histoire » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-504](item/TODO-30dec26-06h49-504.md)**: Plan de lecture en chapitres et doublons des livres du thème « Cuisine et boissons » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-567](item/TODO-30dec26-06h49-567.md)**: Plan de lecture en chapitres et doublons des livres du thème « Mer et eau » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-378](item/TODO-30dec26-06h49-378.md)**: Plan de lecture en chapitres et doublons des livres du thème « Régions de France » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-158](item/TODO-30dec26-06h49-158.md)**: Plan de lecture en chapitres et doublons des livres du thème « Politique et société » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-167](item/TODO-30dec26-06h49-167.md)**: Plan de lecture en chapitres et doublons des livres du thème « Plantes et jardins » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-273](item/TODO-30dec26-06h49-273.md)**: Plan de lecture en chapitres et doublons des livres du thème « Techniques et ingénierie » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-849](item/TODO-30dec26-06h49-849.md)**: Plan de lecture en chapitres et doublons des livres du thème « Transports » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-728](item/TODO-30dec26-06h49-728.md)**: Plan de lecture en chapitres et doublons des livres du thème « Exploration et aventure » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-814](item/TODO-30dec26-06h49-814.md)**: Plan de lecture en chapitres et doublons des livres du thème « Loisirs et collections » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-20](item/TODO-30dec26-06h49-20.md)**: Plan de lecture en chapitres et doublons des livres du thème « Animaux » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-114](item/TODO-30dec26-06h49-114.md)**: Plan de lecture en chapitres et doublons des livres du thème « Monde et peuples » (bibliothèque des livres). Dépend de : aucune.
- [~] **[TODO-30dec26-06:49-177](item/TODO-30dec26-06h49-177.md)**: Plan de lecture en chapitres et doublons des livres du thème « Antiquité et mythes » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-46](item/TODO-30dec26-06h49-46.md)**: Plan de lecture en chapitres et doublons des livres du thème « Arts » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-815](item/TODO-30dec26-06h49-815.md)**: Plan de lecture en chapitres et doublons des livres du thème « Terre et environnement » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-68](item/TODO-30dec26-06h49-68.md)**: Plan de lecture en chapitres et doublons des livres du thème « Littérature et langues » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-963](item/TODO-30dec26-06h49-963.md)**: Plan de lecture en chapitres et doublons des livres du thème « Santé et corps » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-224](item/TODO-30dec26-06h49-224.md)**: Plan de lecture en chapitres et doublons des livres du thème « Numérique et électronique » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-485](item/TODO-30dec26-06h49-485.md)**: Plan de lecture en chapitres et doublons des livres du thème « Espace » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-201](item/TODO-30dec26-06h49-201.md)**: Plan de lecture en chapitres et doublons des livres du thème « Sciences » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-42](item/TODO-30dec26-06h49-42.md)**: Plan de lecture en chapitres et doublons des livres du thème « Musique et arts de la scène » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-469](item/TODO-30dec26-06h49-469.md)**: Plan de lecture en chapitres et doublons des livres du thème « Marine de guerre » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-234](item/TODO-30dec26-06h49-234.md)**: Plan de lecture en chapitres et doublons des livres du thème « Idées et croyances » (bibliothèque des livres). Dépend de : aucune.
- [ ] **[TODO-30dec26-06:49-880](item/TODO-30dec26-06h49-880.md)**: Plan de lecture en chapitres et doublons des livres du thème « Inventions, artisanat et métiers » (bibliothèque des livres). Dépend de : aucune.

## 3. Problèmes et bugs

Tout est réalisé : voir [Actions réalisées](Todo-done.md).

# TODO

Feuille de route de Wikipedia2Book (spécifications : [fonctionnelle](../FunctionalSpec.fr.md), [technique](../TechnicalSpec.fr.md)).

**Priorité** (demande du 30/12/2026) : chercher et ajouter les livres existants des contributeurs passe avant la génération de livres par MCP. Leurs lots sont en tête du tableau « Lots » (les lots `[!]` sont sautés), devant les lots de génération par thème.

États : `[ ]` à faire ; `[~]` en cours (fait en partie, ou une vérification automatisable n'est pas encore passée) ; `[?]` à valider par une personne (tout ce qui est automatisable est passé, il reste un constat humain, décrit dans « Validation humaine attendue » de la fiche : ces actions sont déplacées dans [Actions à valider](Todo-a-valider.md) et passent dans [Actions réalisées](Todo-done.md) en `[x]` une fois le constat fait) ; `[!]` bloqué (attend une décision, un accès ou un matériel : la raison est dite) ; `[x]` réalisé et validé. Chaque action ouverte tient sur une ligne et dit de quoi elle dépend (« Dépend de : ») ; son détail et ses critères d'acceptation sont dans sa fiche `item/<identifiant>.md` (`h` à la place de `:` dans le nom du fichier). Elle n'est cochée `[x]` qu'une fois ses critères constatés, puis déplacée dans [Actions réalisées](Todo-done.md). Les tâches manuelles de l'utilisateur sont dans [todoManuel.md](todoManuel.md). Les actions `[~]` d'avant le 2026-12-22 peuvent encore attendre un constat humain : elles passent en `[?]` quand on les revoit.

> **Livres dans toutes les langues** : le blocage des livres non français du 30/12/2026 (« français seulement ») est levé le 30/12/2026 à la demande de l'utilisateur.
>
> **Nombre de livres générés (MCP)** (demande du 30/12/2026) : 10 livres par langue hors français et anglais. L'espagnol, l'italien et l'allemand en ont déjà 301 : ils sont gardés, sans en ajouter ; les livres restants des lots par thème se font en français et en anglais seulement, même si leur fiche cite cinq langues.
>
> **Livres dans toutes les langues** : le blocage des livres non français du 30/12/2026 (« français seulement ») est levé le 30/12/2026 à la demande de l'utilisateur. **Livres générés (MCP)** : français et anglais ; dans chaque autre langue, 10 livres seulement (demande du 30/12/2026). L'espagnol, l'italien et l'allemand en ont déjà davantage : ne pas y en ajouter, même si une fiche demande 5 langues. Cette limite ne concerne pas les livres des contributeurs. **Ne supprimer aucun livre déjà généré**, dans aucune langue, même au-delà de cette limite ou en cas de doublon (demande du 30/12/2026).

## Lots

Groupes d'actions cohérents, réalisés chacun par le sous-agent `todo` (une action = un commit).

| Lot | Titre | Actions | Dépend de | État |
|-----|-------|---------|-----------|------|
| LOT-48 | Livres des contributeurs en français : recherche des livres restants | TODO-30dec26-10:03-930, TODO-30dec26-10:03-935, TODO-30dec26-10:03-674 | aucun | [~] session_014quUWUwgmZkTbHMyLzWDEL-lot48 · claude/dazzling-mayer-6txz2a · 2026-12-30 12:01 |
| LOT-29 | Bibliothèque des livres existants : anglais (en) | TODO-30dec26-09:54-961 | aucun | [~] agent-lot29-en-5d2 · claude/pensive-cray-1zau6l · 2026-12-30 16:29 |
| LOT-30 | Bibliothèque des livres existants : espagnol (es) | TODO-30dec26-09:54-253 | LOT-29 | [~] session_014quUWVnwgU6ejBMbjU1EPP-lot30 · claude/zealous-fermi-gzczyj · 2026-12-30 16:40 |
| LOT-31 | Bibliothèque des livres existants : italien (it) | TODO-30dec26-09:54-283 | LOT-29 | [~] agent-lot31-it-d45 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-32 | Bibliothèque des livres existants : allemand (de) | TODO-30dec26-09:54-235 | LOT-29 | [~] agent-lot32-de-b71 · claude/pensive-cray-1zau6l · 2026-12-30 17:11 |
| LOT-33 | Bibliothèque des livres existants : portugais (pt) | TODO-30dec26-09:54-994 | LOT-29 | [~] session_014quUWVnwgU6ejBMbjU1EPP-lot33 · claude/zealous-fermi-gzczyj · 2026-12-30 16:38 |
| LOT-34 | Bibliothèque des livres existants : néerlandais (nl) | TODO-30dec26-09:54-230 | LOT-29 | [~] agent-lot34-nl-7c1 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-35 | Bibliothèque des livres existants : turc (tr) | TODO-30dec26-09:54-38 | LOT-29 | [~] agent-lot35-tr-7k3 · claude/pensive-cray-1zau6l · 2026-12-30 17:11 |
| LOT-36 | Bibliothèque des livres existants : chinois (zh) | TODO-30dec26-09:54-494 | LOT-29 | [~] session_014quUWVnwgU6ejBMbjU1EPP-lot36 · claude/zealous-fermi-gzczyj · 2026-12-30 16:38 |
| LOT-37 | Bibliothèque des livres existants : japonais (ja) | TODO-30dec26-09:54-417 | LOT-29 | [~] agent-ja-lot37 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-38 | Bibliothèque des livres existants : arabe (ar) | TODO-30dec26-09:54-928 | LOT-29 | [~] agent-ar-38 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-39 | Bibliothèque des livres existants : persan (fa) | TODO-30dec26-09:54-344 | LOT-29 | [~] agent-lot39-fa-b7e · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-40 | Bibliothèque des livres existants : russe (ru) | TODO-30dec26-09:54-479 | LOT-29 | [~] session_014quUWVnwgU6ejBMbjU1EPP-lot40 · claude/zealous-fermi-gzczyj · 2026-12-30 16:39 |
| LOT-41 | Bibliothèque des livres existants : polonais (pl) | TODO-30dec26-09:54-789 | LOT-29 | [~] agent-lot41-pl-7c3 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-42 | Bibliothèque des livres existants : indonésien (id) | TODO-30dec26-09:54-881 | LOT-29 | [~] agent-lot42-id-7b3 · claude/pensive-cray-1zau6l · 2026-12-30 17:11 |
| LOT-43 | Bibliothèque des livres existants : tchèque (cs) | TODO-30dec26-09:54-892 | LOT-29 | [~] agent-lot43-cs-7f1 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-44 | Bibliothèque des livres existants : coréen (ko) | TODO-30dec26-09:54-592 | LOT-29 | [~] agent-lot44-ko-7c3 · claude/pensive-cray-1zau6l · 2026-12-30 17:11 |
| LOT-45 | Bibliothèque des livres existants : vietnamien (vi) | TODO-30dec26-09:54-440 | LOT-29 | [~] agent-lot45-vi-9c3 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-46 | Bibliothèque des livres existants : ukrainien (uk) | TODO-30dec26-09:54-482 | LOT-29 | [~] agent-lot46-uk-7b3 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-47 | Bibliothèque des livres existants : hongrois (hu) | TODO-30dec26-09:54-316 | LOT-29 | [~] agent-lot47-hu-8c3 · claude/pensive-cray-1zau6l · 2026-12-30 17:10 |
| LOT-4 | Livres : Géographie et destinations | TODO-30dec26-00:25-511, TODO-30dec26-00:25-450, TODO-30dec26-00:25-337, TODO-30dec26-00:25-163, TODO-30dec26-00:25-159, TODO-30dec26-00:25-105, TODO-30dec26-00:25-861, TODO-30dec26-00:25-856, TODO-30dec26-00:25-903, TODO-30dec26-00:25-183, TODO-30dec26-00:25-270, TODO-30dec26-00:25-312, TODO-30dec26-00:25-247, TODO-30dec26-00:25-248, TODO-30dec26-00:25-975 | aucun | [~] agent-915-lot4 · claude/pensive-cray-1zau6l · 2026-12-30 09:59 |
| LOT-5 | Livres : Exploration et aventure | TODO-30dec26-00:25-573, TODO-30dec26-00:25-233, TODO-30dec26-00:25-99, TODO-30dec26-00:25-181, TODO-30dec26-00:25-636, TODO-30dec26-00:25-276, TODO-30dec26-00:25-649, TODO-30dec26-00:25-767, TODO-30dec26-00:25-532, TODO-30dec26-00:25-929, TODO-30dec26-00:25-438, TODO-30dec26-00:25-180, TODO-30dec26-00:25-898, TODO-30dec26-00:25-835, TODO-30dec26-00:25-565 | aucun | [~] agent-3179-lot5 · claude/pensive-cray-1zau6l · 2026-12-30 09:58 |
| LOT-6 | Livres : Mer et navigation | TODO-30dec26-00:25-633, TODO-30dec26-00:25-988, TODO-30dec26-00:25-174, TODO-30dec26-00:25-591, TODO-30dec26-00:25-634, TODO-30dec26-00:25-569, TODO-30dec26-00:25-519, TODO-30dec26-00:25-738, TODO-30dec26-00:25-216, TODO-30dec26-00:25-652, TODO-30dec26-00:25-103, TODO-30dec26-00:25-187, TODO-30dec26-00:25-928, TODO-30dec26-00:25-719, TODO-30dec26-00:25-944 | aucun | [~] agent-lot6-7c41 · claude/pensive-cray-1zau6l · 2026-12-30 09:58 |
| LOT-7 | Livres : Sports | TODO-30dec26-00:25-324, TODO-30dec26-00:25-881, TODO-30dec26-00:25-200, TODO-30dec26-00:25-535, TODO-30dec26-00:25-765, TODO-30dec26-00:25-443, TODO-30dec26-00:25-985, TODO-30dec26-00:25-475, TODO-30dec26-00:25-786, TODO-30dec26-00:25-733, TODO-30dec26-00:25-29, TODO-30dec26-00:25-579, TODO-30dec26-00:25-218, TODO-30dec26-00:25-434, TODO-30dec26-00:25-20, TODO-30dec26-01:28-236, TODO-30dec26-06:16-203, TODO-30dec26-06:16-686 | aucun | [~] session_01GwDBoWBNAFPDVsV5rYX6xu-lot7 · main · 2026-12-30 10:20 |
| LOT-8 | Livres : Physique et chimie | TODO-30dec26-00:25-137, TODO-30dec26-00:25-967, TODO-30dec26-00:25-562, TODO-30dec26-00:25-196, TODO-30dec26-00:25-127, TODO-30dec26-00:25-104, TODO-30dec26-00:25-354, TODO-30dec26-00:25-517, TODO-30dec26-00:25-958, TODO-30dec26-00:25-886, TODO-30dec26-00:25-515, TODO-30dec26-00:25-281, TODO-30dec26-00:25-244, TODO-30dec26-00:25-152, TODO-30dec26-00:25-326 | aucun | [~] session_01GwDBoWBNAFPDVsV5rYX6xu-lot8 · main · 2026-12-30 10:20 |
| LOT-9 | Livres : Terre, roches et climat | TODO-30dec26-00:25-397, TODO-30dec26-00:25-430, TODO-30dec26-00:25-102, TODO-30dec26-00:25-966, TODO-30dec26-00:25-109, TODO-30dec26-00:25-756, TODO-30dec26-00:25-776, TODO-30dec26-00:25-393, TODO-30dec26-00:25-883, TODO-30dec26-00:25-868, TODO-30dec26-00:25-908, TODO-30dec26-00:25-616, TODO-30dec26-00:25-22, TODO-30dec26-00:25-882, TODO-30dec26-00:25-972 | aucun | [~] session_01GwDBoWBNAFPDVsV5rYX6xu-lot9 · main · 2026-12-30 10:20 |
| LOT-10 | Livres : Animaux | TODO-30dec26-00:25-39, TODO-30dec26-00:25-969, TODO-30dec26-00:25-40, TODO-30dec26-00:25-15, TODO-30dec26-00:25-921, TODO-30dec26-00:25-826, TODO-30dec26-00:25-360, TODO-30dec26-00:25-618, TODO-30dec26-00:25-86, TODO-30dec26-00:25-889, TODO-30dec26-00:25-16, TODO-30dec26-00:25-644, TODO-30dec26-00:25-160, TODO-30dec26-00:25-841, TODO-30dec26-00:25-708 | aucun | [~] session_014quUWUwgmZkTbHMyLzWDEL-lot10 · claude/dazzling-mayer-6txz2a · 2026-12-30 16:50 |
| LOT-11 | Livres : Plantes et jardin | TODO-30dec26-00:25-287, TODO-30dec26-00:25-571, TODO-30dec26-00:25-793, TODO-30dec26-00:25-463, TODO-30dec26-00:25-931, TODO-30dec26-00:25-621, TODO-30dec26-00:25-101, TODO-30dec26-00:25-158, TODO-30dec26-00:25-7, TODO-30dec26-00:25-265, TODO-30dec26-00:25-501, TODO-30dec26-00:25-332, TODO-30dec26-00:25-728, TODO-30dec26-00:25-994, TODO-30dec26-00:25-552 | aucun | [~] session_014quUWUwgmZkTbHMyLzWDEL-lot11 · claude/dazzling-mayer-6txz2a · 2026-12-30 16:50 |
| LOT-12 | Livres : Cuisine et boissons | TODO-30dec26-00:25-126, TODO-30dec26-00:25-291, TODO-30dec26-00:25-954, TODO-30dec26-00:25-782, TODO-30dec26-00:25-150, TODO-30dec26-00:25-436, TODO-30dec26-00:25-572, TODO-30dec26-00:25-959, TODO-30dec26-00:25-432, TODO-30dec26-00:25-638, TODO-30dec26-00:25-697, TODO-30dec26-00:25-254, TODO-30dec26-00:25-509, TODO-30dec26-00:25-770, TODO-30dec26-00:25-309 | aucun | [~] session_014quUWUwgmZkTbHMyLzWDEL-lot12 · claude/dazzling-mayer-6txz2a · 2026-12-30 14:06 |
| LOT-13 | Livres : Santé et corps | TODO-30dec26-00:25-505, TODO-30dec26-00:25-732, TODO-30dec26-00:25-133, TODO-30dec26-00:25-114, TODO-30dec26-00:25-906, TODO-30dec26-00:25-382, TODO-30dec26-00:25-731, TODO-30dec26-00:25-987, TODO-30dec26-00:25-107, TODO-30dec26-00:25-220, TODO-30dec26-00:25-942, TODO-30dec26-00:25-198, TODO-30dec26-00:25-414, TODO-30dec26-00:25-497, TODO-30dec26-00:25-420 | aucun | [~] session_014quUWUwgmZkTbHMyLzWDEL-lot13 · claude/dazzling-mayer-6txz2a · 2026-12-30 15:03 |
| LOT-14 | Livres : Techniques et ingénierie | TODO-30dec26-00:25-620, TODO-30dec26-00:25-56, TODO-30dec26-00:25-79, TODO-30dec26-00:25-208, TODO-30dec26-00:25-880, TODO-30dec26-00:25-557, TODO-30dec26-00:25-162, TODO-30dec26-00:25-957, TODO-30dec26-00:25-444, TODO-30dec26-00:25-4, TODO-30dec26-00:25-524, TODO-30dec26-00:25-372, TODO-30dec26-00:25-720, TODO-30dec26-00:25-941, TODO-30dec26-00:25-585 | aucun | [ ] |
| LOT-15 | Livres : Numérique | TODO-30dec26-00:25-787, TODO-30dec26-00:25-365, TODO-30dec26-00:25-631, TODO-30dec26-00:25-580, TODO-30dec26-00:25-386, TODO-30dec26-00:25-493, TODO-30dec26-00:25-484, TODO-30dec26-00:25-619, TODO-30dec26-00:25-534, TODO-30dec26-00:25-872, TODO-30dec26-00:25-255, TODO-30dec26-00:25-219, TODO-30dec26-00:25-920, TODO-30dec26-00:25-695, TODO-30dec26-00:25-189 | aucun | [ ] |
| LOT-16 | Livres : Arts visuels et architecture | TODO-30dec26-00:25-0, TODO-30dec26-00:25-85, TODO-30dec26-00:25-135, TODO-30dec26-00:25-488, TODO-30dec26-00:25-428, TODO-30dec26-00:25-702, TODO-30dec26-00:25-426, TODO-30dec26-00:25-710, TODO-30dec26-00:25-343, TODO-30dec26-00:25-245, TODO-30dec26-00:25-753, TODO-30dec26-00:25-668, TODO-30dec26-00:25-977, TODO-30dec26-00:25-286, TODO-30dec26-00:25-927 | aucun | [ ] |
| LOT-17 | Livres : Musique et spectacle | TODO-30dec26-00:25-918, TODO-30dec26-00:25-582, TODO-30dec26-00:25-836, TODO-30dec26-00:25-120, TODO-30dec26-00:25-849, TODO-30dec26-00:25-650, TODO-30dec26-00:25-833, TODO-30dec26-00:25-395, TODO-30dec26-00:25-709, TODO-30dec26-00:25-318, TODO-30dec26-00:25-760, TODO-30dec26-00:25-543, TODO-30dec26-00:25-70, TODO-30dec26-00:25-472, TODO-30dec26-00:25-408 | aucun | [ ] |
| LOT-18 | Livres : Littérature et langues | TODO-30dec26-00:25-805, TODO-30dec26-00:25-239, TODO-30dec26-00:25-73, TODO-30dec26-00:25-774, TODO-30dec26-00:25-246, TODO-30dec26-00:25-955, TODO-30dec26-00:25-604, TODO-30dec26-00:25-584, TODO-30dec26-00:25-829, TODO-30dec26-00:25-507, TODO-30dec26-00:25-249, TODO-30dec26-00:25-632, TODO-30dec26-00:25-250, TODO-30dec26-00:25-190, TODO-30dec26-00:25-660 | aucun | [ ] |
| LOT-19 | Livres : Société, droit et idées | TODO-30dec26-00:25-602, TODO-30dec26-00:25-696, TODO-30dec26-00:25-89, TODO-30dec26-00:25-92, TODO-30dec26-00:25-268, TODO-30dec26-00:25-19, TODO-30dec26-00:25-651, TODO-30dec26-00:25-761, TODO-30dec26-00:25-10, TODO-30dec26-00:25-8, TODO-30dec26-00:25-81, TODO-30dec26-00:25-264, TODO-30dec26-00:25-379, TODO-30dec26-00:25-503, TODO-30dec26-00:25-838 | aucun | [ ] |
| LOT-20 | Livres : Loisirs et collections | TODO-30dec26-00:25-300, TODO-30dec26-00:25-362, TODO-30dec26-00:25-807, TODO-30dec26-00:25-726, TODO-30dec26-00:25-284, TODO-30dec26-00:25-422, TODO-30dec26-00:25-808, TODO-30dec26-00:25-294, TODO-30dec26-00:25-762, TODO-30dec26-00:25-134, TODO-30dec26-00:25-789, TODO-30dec26-00:25-892, TODO-30dec26-00:25-206, TODO-30dec26-00:25-646, TODO-30dec26-00:25-993 | aucun | [ ] |
| LOT-21 | Livres : Personnages marquants | TODO-30dec26-00:25-666, TODO-30dec26-00:25-568, TODO-30dec26-00:25-474, TODO-30dec26-00:25-758, TODO-30dec26-00:25-396, TODO-30dec26-00:25-53, TODO-30dec26-00:25-273, TODO-30dec26-00:25-413, TODO-30dec26-00:25-186, TODO-30dec26-00:25-949, TODO-30dec26-00:25-188, TODO-30dec26-00:25-371, TODO-30dec26-00:25-217, TODO-30dec26-00:25-184, TODO-30dec26-00:25-207 | aucun | [ ] |
| LOT-22 | Livres : Métiers et savoir-faire | TODO-30dec26-00:25-523, TODO-30dec26-00:25-844, TODO-30dec26-00:25-357, TODO-30dec26-00:25-999, TODO-30dec26-00:25-558, TODO-30dec26-00:25-387, TODO-30dec26-00:25-915, TODO-30dec26-00:25-873, TODO-30dec26-00:25-117, TODO-30dec26-00:25-442, TODO-30dec26-00:25-446, TODO-30dec26-00:25-667, TODO-30dec26-00:25-108, TODO-30dec26-00:25-76, TODO-30dec26-00:25-74 | aucun | [ ] |
| LOT-24 | Livres : Sexualité et érotisme (adultes) | TODO-30dec26-00:26-562, TODO-30dec26-00:26-316, TODO-30dec26-00:26-21, TODO-30dec26-09:40-200 | aucun | [ ] |
| LOT-25 | Livres : plan de lecture et doublons (1/4) | TODO-30dec26-06:49-182, TODO-30dec26-06:49-850, TODO-30dec26-06:49-343, TODO-30dec26-06:49-193, TODO-30dec26-06:49-504, TODO-30dec26-06:49-567, TODO-30dec26-06:49-378 | aucun | [~] session_01GwDBoYAWsWtLJZ64Mqwi3X-lot25 · claude/sharp-bell-xprhl5 · 2026-12-30 09:38 |
| LOT-26 | Livres : plan de lecture et doublons (2/4) | TODO-30dec26-06:49-158, TODO-30dec26-06:49-167, TODO-30dec26-06:49-273, TODO-30dec26-06:49-849, TODO-30dec26-06:49-728, TODO-30dec26-06:49-814, TODO-30dec26-06:49-20 | aucun | [~] claude/sharp-bell-xprhl5 |
| LOT-27 | Livres : plan de lecture et doublons (3/4) | TODO-30dec26-06:49-114, TODO-30dec26-06:49-177, TODO-30dec26-06:49-46, TODO-30dec26-06:49-815, TODO-30dec26-06:49-68, TODO-30dec26-06:49-963, TODO-30dec26-06:49-224 | aucun | [~] claude/sharp-bell-xprhl5 |
| LOT-28 | Livres : plan de lecture et doublons (4/4) | TODO-30dec26-06:49-485, TODO-30dec26-06:49-201, TODO-30dec26-06:49-42, TODO-30dec26-06:49-469, TODO-30dec26-06:49-234, TODO-30dec26-06:49-880 | aucun | [~] claude/sharp-bell-xprhl5 |
| LOT-49 | Outils des livres générés : 20 langues et adaptation d'un livre français existant | TODO-30dec26-16:50-975 | aucun | [~] session_014quUWVnwgU6ejBMbjU1EPP-lot49 · claude/zealous-fermi-gzczyj · 2026-12-30 16:51 |
| LOT-50 | Livres générés (MCP) en portugais : 10 livres (pt) | TODO-30dec26-16:50-170 | LOT-49, LOT-33 | [ ] |
| LOT-51 | Livres générés (MCP) en néerlandais : 10 livres (nl) | TODO-30dec26-16:50-583 | LOT-49, LOT-34 | [ ] |
| LOT-52 | Livres générés (MCP) en turc : 10 livres (tr) | TODO-30dec26-16:50-607 | LOT-49, LOT-35 | [ ] |
| LOT-53 | Livres générés (MCP) en chinois : 10 livres (zh) | TODO-30dec26-16:50-7 | LOT-49, LOT-36 | [ ] |
| LOT-54 | Livres générés (MCP) en japonais : 10 livres (ja) | TODO-30dec26-16:50-350 | LOT-49, LOT-37 | [ ] |
| LOT-55 | Livres générés (MCP) en arabe : 10 livres (ar) | TODO-30dec26-16:50-178 | LOT-49, LOT-38 | [ ] |
| LOT-56 | Livres générés (MCP) en persan : 10 livres (fa) | TODO-30dec26-16:50-646 | LOT-49, LOT-39 | [ ] |
| LOT-57 | Livres générés (MCP) en russe : 10 livres (ru) | TODO-30dec26-16:50-624 | LOT-49, LOT-40 | [ ] |
| LOT-58 | Livres générés (MCP) en polonais : 10 livres (pl) | TODO-30dec26-16:50-148 | LOT-49, LOT-41 | [ ] |
| LOT-59 | Livres générés (MCP) en indonésien : 10 livres (id) | TODO-30dec26-16:50-773 | LOT-49, LOT-42 | [ ] |
| LOT-60 | Livres générés (MCP) en tchèque : 10 livres (cs) | TODO-30dec26-16:50-633 | LOT-49, LOT-43 | [ ] |
| LOT-61 | Livres générés (MCP) en coréen : 10 livres (ko) | TODO-30dec26-16:50-810 | LOT-49, LOT-44 | [ ] |
| LOT-62 | Livres générés (MCP) en vietnamien : 10 livres (vi) | TODO-30dec26-16:50-304 | LOT-49, LOT-45 | [ ] |
| LOT-63 | Livres générés (MCP) en ukrainien : 10 livres (uk) | TODO-30dec26-16:50-44 | LOT-49, LOT-46 | [ ] |
| LOT-64 | Livres générés (MCP) en hongrois : 10 livres (hu) | TODO-30dec26-16:50-268 | LOT-49, LOT-47 | [ ] |

## 0. Suivi et statistiques

Tout est réalisé : voir [Actions réalisées](Todo-done.md).

## 1. Nouvelles fonctionnalités

- [ ] **[TODO-30dec26-10:03-935](item/TODO-30dec26-10h03-935.md)**: Bibliothèque en français : d'autres livres des pages personnelles de contributeurs (demande du 30/12/2026). Dépend de : aucune.
- [~] **[TODO-30dec26-10:03-674](item/TODO-30dec26-10h03-674.md)**: Bibliothèque en français : photos manquantes des livres des contributeurs (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-105](item/TODO-30dec26-00h25-105.md)**: Livre « L'Islande » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-861](item/TODO-30dec26-00h25-861.md)**: Livre « La Norvège » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-856](item/TODO-30dec26-00h25-856.md)**: Livre « L'Écosse » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-903](item/TODO-30dec26-00h25-903.md)**: Livre « La Grèce d'aujourd'hui » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-183](item/TODO-30dec26-00h25-183.md)**: Livre « Le Maroc » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-270](item/TODO-30dec26-00h25-270.md)**: Livre « Le Québec » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-312](item/TODO-30dec26-00h25-312.md)**: Livre « Madagascar » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-247](item/TODO-30dec26-00h25-247.md)**: Livre « La Nouvelle-Zélande » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-248](item/TODO-30dec26-00h25-248.md)**: Livre « L'Antarctique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-975](item/TODO-30dec26-00h25-975.md)**: Livre « La Méditerranée » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-573](item/TODO-30dec26-00h25-573.md)**: Livre « Les expéditions polaires » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-233](item/TODO-30dec26-00h25-233.md)**: Livre « La conquête de l'Everest » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-99](item/TODO-30dec26-00h25-99.md)**: Livre « L'alpinisme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-181](item/TODO-30dec26-00h25-181.md)**: Livre « La spéléologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-636](item/TODO-30dec26-00h25-636.md)**: Livre « L'escalade » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-276](item/TODO-30dec26-00h25-276.md)**: Livre « La route de la soie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-649](item/TODO-30dec26-00h25-649.md)**: Livre « Les explorateurs de l'Afrique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-767](item/TODO-30dec26-00h25-767.md)**: Livre « Les navigateurs solitaires » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-532](item/TODO-30dec26-00h25-532.md)**: Livre « La survie en milieu naturel » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-929](item/TODO-30dec26-00h25-929.md)**: Livre « Les montgolfières et dirigeables » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-438](item/TODO-30dec26-00h25-438.md)**: Livre « Le camping et le bivouac » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-180](item/TODO-30dec26-00h25-180.md)**: Livre « La course d'orientation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-898](item/TODO-30dec26-00h25-898.md)**: Livre « Les trésors engloutis » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-835](item/TODO-30dec26-00h25-835.md)**: Livre « La course au pôle Nord » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-565](item/TODO-30dec26-00h25-565.md)**: Livre « Les grands pèlerinages » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-633](item/TODO-30dec26-00h25-633.md)**: Livre « La météo marine » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-988](item/TODO-30dec26-00h25-988.md)**: Livre « Les marées et les courants » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-174](item/TODO-30dec26-00h25-174.md)**: Livre « Les nœuds et le matelotage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-591](item/TODO-30dec26-00h25-591.md)**: Livre « La navigation astronomique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-634](item/TODO-30dec26-00h25-634.md)**: Livre « Les ports de France » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-569](item/TODO-30dec26-00h25-569.md)**: Livre « La course au large » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-519](item/TODO-30dec26-00h25-519.md)**: Livre « La marine marchande » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-216](item/TODO-30dec26-00h25-216.md)**: Livre « La construction navale » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-652](item/TODO-30dec26-00h25-652.md)**: Livre « Les vieux gréements » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-103](item/TODO-30dec26-00h25-103.md)**: Livre « Les canaux et la navigation fluviale » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-187](item/TODO-30dec26-00h25-187.md)**: Livre « Le surf et la glisse sur l'eau » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-928](item/TODO-30dec26-00h25-928.md)**: Livre « L'aviron » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-719](item/TODO-30dec26-00h25-719.md)**: Livre « Le sauvetage en mer » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-944](item/TODO-30dec26-00h25-944.md)**: Livre « L'ostréiculture et la conchyliculture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-200](item/TODO-30dec26-00h25-200.md)**: Livre « Le volley-ball » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-535](item/TODO-30dec26-00h25-535.md)**: Livre « La natation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-765](item/TODO-30dec26-00h25-765.md)**: Livre « L'athlétisme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-443](item/TODO-30dec26-00h25-443.md)**: Livre « Le golf » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-985](item/TODO-30dec26-00h25-985.md)**: Livre « Les arts martiaux » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-475](item/TODO-30dec26-00h25-475.md)**: Livre « La boxe » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-786](item/TODO-30dec26-00h25-786.md)**: Livre « L'escrime » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-733](item/TODO-30dec26-00h25-733.md)**: Livre « L'équitation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-29](item/TODO-30dec26-00h25-29.md)**: Livre « La Formule 1 » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-579](item/TODO-30dec26-00h25-579.md)**: Livre « La moto » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-218](item/TODO-30dec26-00h25-218.md)**: Livre « La pétanque et les jeux de boules » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-434](item/TODO-30dec26-00h25-434.md)**: Livre « Le patinage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-20](item/TODO-30dec26-00h25-20.md)**: Livre « Le parapente et le vol libre » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-01:28-236](item/TODO-30dec26-01h28-236.md)**: Livre « Le skateboard » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-137](item/TODO-30dec26-00h25-137.md)**: Livre « La physique quantique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-967](item/TODO-30dec26-00h25-967.md)**: Livre « La relativité » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-562](item/TODO-30dec26-00h25-562.md)**: Livre « La chimie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-196](item/TODO-30dec26-00h25-196.md)**: Livre « Le tableau périodique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-127](item/TODO-30dec26-00h25-127.md)**: Livre « La lumière et l'optique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-104](item/TODO-30dec26-00h25-104.md)**: Livre « L'énergie nucléaire » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-354](item/TODO-30dec26-00h25-354.md)**: Livre « L'acoustique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-517](item/TODO-30dec26-00h25-517.md)**: Livre « La thermodynamique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-958](item/TODO-30dec26-00h25-958.md)**: Livre « Le magnétisme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-886](item/TODO-30dec26-00h25-886.md)**: Livre « La mesure et les unités » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-515](item/TODO-30dec26-00h25-515.md)**: Livre « La météorologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-281](item/TODO-30dec26-00h25-281.md)**: Livre « La cristallographie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-244](item/TODO-30dec26-00h25-244.md)**: Livre « La mécanique des fluides » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-152](item/TODO-30dec26-00h25-152.md)**: Livre « La cosmologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-326](item/TODO-30dec26-00h25-326.md)**: Livre « Les prix Nobel scientifiques » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-397](item/TODO-30dec26-00h25-397.md)**: Livre « La géologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-430](item/TODO-30dec26-00h25-430.md)**: Livre « Les minéraux et pierres précieuses » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-102](item/TODO-30dec26-00h25-102.md)**: Livre « Les séismes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-966](item/TODO-30dec26-00h25-966.md)**: Livre « La tectonique des plaques » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-109](item/TODO-30dec26-00h25-109.md)**: Livre « Les glaciers » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-756](item/TODO-30dec26-00h25-756.md)**: Livre « Les fossiles » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-776](item/TODO-30dec26-00h25-776.md)**: Livre « Les grottes et le karst » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-393](item/TODO-30dec26-00h25-393.md)**: Livre « Les tempêtes et cyclones » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-883](item/TODO-30dec26-00h25-883.md)**: Livre « L'eau potable » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-868](item/TODO-30dec26-00h25-868.md)**: Livre « Les sols » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-908](item/TODO-30dec26-00h25-908.md)**: Livre « Les forêts » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-616](item/TODO-30dec26-00h25-616.md)**: Livre « Les zones humides » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-22](item/TODO-30dec26-00h25-22.md)**: Livre « Le littoral » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-882](item/TODO-30dec26-00h25-882.md)**: Livre « Les parcs nationaux » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-972](item/TODO-30dec26-00h25-972.md)**: Livre « La biodiversité » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-39](item/TODO-30dec26-00h25-39.md)**: Livre « Les chevaux » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-969](item/TODO-30dec26-00h25-969.md)**: Livre « Les insectes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-40](item/TODO-30dec26-00h25-40.md)**: Livre « Les araignées » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-15](item/TODO-30dec26-00h25-15.md)**: Livre « Les serpents » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-921](item/TODO-30dec26-00h25-921.md)**: Livre « Les tortues, lézards et grenouilles » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-826](item/TODO-30dec26-00h25-826.md)**: Livre « Les poissons d'eau douce » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-360](item/TODO-30dec26-00h25-360.md)**: Livre « Les loups » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-618](item/TODO-30dec26-00h25-618.md)**: Livre « Les ours » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-86](item/TODO-30dec26-00h25-86.md)**: Livre « Les grands félins » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-889](item/TODO-30dec26-00h25-889.md)**: Livre « Les primates » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-16](item/TODO-30dec26-00h25-16.md)**: Livre « Les éléphants » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-644](item/TODO-30dec26-00h25-644.md)**: Livre « Les rapaces » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-160](item/TODO-30dec26-00h25-160.md)**: Livre « Les animaux de la ferme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-841](item/TODO-30dec26-00h25-841.md)**: Livre « Les fourmis et les termites » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-708](item/TODO-30dec26-00h25-708.md)**: Livre « La vie des abysses » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-287](item/TODO-30dec26-00h25-287.md)**: Livre « Les plantes médicinales » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-571](item/TODO-30dec26-00h25-571.md)**: Livre « Le potager » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-793](item/TODO-30dec26-00h25-793.md)**: Livre « Les arbres fruitiers » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-463](item/TODO-30dec26-00h25-463.md)**: Livre « Les roses » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-931](item/TODO-30dec26-00h25-931.md)**: Livre « Les orchidées » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-621](item/TODO-30dec26-00h25-621.md)**: Livre « Les bonsaïs » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-101](item/TODO-30dec26-00h25-101.md)**: Livre « Les plantes carnivores » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-158](item/TODO-30dec26-00h25-158.md)**: Livre « Les fougères et les mousses » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-7](item/TODO-30dec26-00h25-7.md)**: Livre « Les plantes toxiques » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-265](item/TODO-30dec26-00h25-265.md)**: Livre « La permaculture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-501](item/TODO-30dec26-00h25-501.md)**: Livre « Les céréales » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-332](item/TODO-30dec26-00h25-332.md)**: Livre « Les algues » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-728](item/TODO-30dec26-00h25-728.md)**: Livre « Les jardins remarquables » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-994](item/TODO-30dec26-00h25-994.md)**: Livre « La cueillette sauvage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-552](item/TODO-30dec26-00h25-552.md)**: Livre « L'apiculture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-126](item/TODO-30dec26-00h25-126.md)**: Livre « La cuisine italienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-291](item/TODO-30dec26-00h25-291.md)**: Livre « La cuisine chinoise » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-954](item/TODO-30dec26-00h25-954.md)**: Livre « La cuisine indienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-782](item/TODO-30dec26-00h25-782.md)**: Livre « La cuisine libanaise » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-150](item/TODO-30dec26-00h25-150.md)**: Livre « La cuisine mexicaine » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-436](item/TODO-30dec26-00h25-436.md)**: Livre « La cuisine végétarienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-572](item/TODO-30dec26-00h25-572.md)**: Livre « La bière » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [ ] **[TODO-30dec26-00:25-959](item/TODO-30dec26-00h25-959.md)**: Livre « Les spiritueux » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-432](item/TODO-30dec26-00h25-432.md)**: Livre « La charcuterie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-638](item/TODO-30dec26-00h25-638.md)**: Livre « Les poissons et fruits de mer en cuisine » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-697](item/TODO-30dec26-00h25-697.md)**: Livre « La fermentation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-254](item/TODO-30dec26-00h25-254.md)**: Livre « Les glaces et sorbets » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-509](item/TODO-30dec26-00h25-509.md)**: Livre « Le miel et la confiserie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-770](item/TODO-30dec26-00h25-770.md)**: Livre « L'huile d'olive » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-309](item/TODO-30dec26-00h25-309.md)**: Livre « La gastronomie et les grands chefs » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [~] **[TODO-30dec26-00:25-505](item/TODO-30dec26-00h25-505.md)**: Livre « Le cerveau et les neurosciences » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-732](item/TODO-30dec26-00h25-732.md)**: Livre « La nutrition » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-133](item/TODO-30dec26-00h25-133.md)**: Livre « Le sommeil » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-114](item/TODO-30dec26-00h25-114.md)**: Livre « Les vaccins » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [~] **[TODO-30dec26-00:25-906](item/TODO-30dec26-00h25-906.md)**: Livre « Les épidémies » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune. Reste : anglais (français fait).
- [ ] **[TODO-30dec26-00:25-382](item/TODO-30dec26-00h25-382.md)**: Livre « Les premiers secours » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-731](item/TODO-30dec26-00h25-731.md)**: Livre « L'histoire de la chirurgie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-987](item/TODO-30dec26-00h25-987.md)**: Livre « Les cinq sens » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-107](item/TODO-30dec26-00h25-107.md)**: Livre « Le cœur et la circulation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-220](item/TODO-30dec26-00h25-220.md)**: Livre « L'immunologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-942](item/TODO-30dec26-00h25-942.md)**: Livre « Les médicaments » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-198](item/TODO-30dec26-00h25-198.md)**: Livre « La santé mentale » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-414](item/TODO-30dec26-00h25-414.md)**: Livre « La santé au travail » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-497](item/TODO-30dec26-00h25-497.md)**: Livre « Le handicap » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-420](item/TODO-30dec26-00h25-420.md)**: Livre « La médecine vétérinaire » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-620](item/TODO-30dec26-00h25-620.md)**: Livre « Les tunnels » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-56](item/TODO-30dec26-00h25-56.md)**: Livre « Les barrages » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-79](item/TODO-30dec26-00h25-79.md)**: Livre « Les gratte-ciel » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-208](item/TODO-30dec26-00h25-208.md)**: Livre « La menuiserie et le bois » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-880](item/TODO-30dec26-00h25-880.md)**: Livre « La métallurgie et la forge » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-557](item/TODO-30dec26-00h25-557.md)**: Livre « La soudure et l'usinage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-162](item/TODO-30dec26-00h25-162.md)**: Livre « La plomberie et le chauffage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-957](item/TODO-30dec26-00h25-957.md)**: Livre « La construction écologique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-444](item/TODO-30dec26-00h25-444.md)**: Livre « L'impression 3D » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-4](item/TODO-30dec26-00h25-4.md)**: Livre « La radio amateur » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-524](item/TODO-30dec26-00h25-524.md)**: Livre « Les moteurs électriques et les batteries » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-372](item/TODO-30dec26-00h25-372.md)**: Livre « Les machines agricoles » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-720](item/TODO-30dec26-00h25-720.md)**: Livre « Les drones » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-941](item/TODO-30dec26-00h25-941.md)**: Livre « Les hélicoptères » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-585](item/TODO-30dec26-00h25-585.md)**: Livre « Le métro et le tramway » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-787](item/TODO-30dec26-00h25-787.md)**: Livre « Internet » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-365](item/TODO-30dec26-00h25-365.md)**: Livre « La programmation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-631](item/TODO-30dec26-00h25-631.md)**: Livre « Linux et les logiciels libres » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-580](item/TODO-30dec26-00h25-580.md)**: Livre « La cryptographie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-386](item/TODO-30dec26-00h25-386.md)**: Livre « La cybersécurité » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-493](item/TODO-30dec26-00h25-493.md)**: Livre « Les jeux vidéo » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-484](item/TODO-30dec26-00h25-484.md)**: Livre « Wikipédia et les communs » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-619](item/TODO-30dec26-00h25-619.md)**: Livre « L'histoire de l'ordinateur » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-534](item/TODO-30dec26-00h25-534.md)**: Livre « Les bases de données » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-872](item/TODO-30dec26-00h25-872.md)**: Livre « La réalité virtuelle » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-255](item/TODO-30dec26-00h25-255.md)**: Livre « Les cryptomonnaies » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-219](item/TODO-30dec26-00h25-219.md)**: Livre « La vie privée numérique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-920](item/TODO-30dec26-00h25-920.md)**: Livre « Le rétrogaming » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-695](item/TODO-30dec26-00h25-695.md)**: Livre « La typographie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-189](item/TODO-30dec26-00h25-189.md)**: Livre « Les pionnières de l'informatique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-0](item/TODO-30dec26-00h25-0.md)**: Livre « La peinture de la Renaissance italienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-85](item/TODO-30dec26-00h25-85.md)**: Livre « L'art moderne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-135](item/TODO-30dec26-00h25-135.md)**: Livre « La sculpture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-488](item/TODO-30dec26-00h25-488.md)**: Livre « L'Art nouveau et l'Art déco » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-428](item/TODO-30dec26-00h25-428.md)**: Livre « L'art roman » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-702](item/TODO-30dec26-00h25-702.md)**: Livre « Les châteaux forts » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-426](item/TODO-30dec26-00h25-426.md)**: Livre « Les châteaux de la Loire » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-710](item/TODO-30dec26-00h25-710.md)**: Livre « Les grands musées » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-343](item/TODO-30dec26-00h25-343.md)**: Livre « L'art préhistorique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-245](item/TODO-30dec26-00h25-245.md)**: Livre « Le street art » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-753](item/TODO-30dec26-00h25-753.md)**: Livre « La céramique et le verre » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-668](item/TODO-30dec26-00h25-668.md)**: Livre « La calligraphie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-977](item/TODO-30dec26-00h25-977.md)**: Livre « L'estampe japonaise » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-286](item/TODO-30dec26-00h25-286.md)**: Livre « L'architecture contemporaine » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-927](item/TODO-30dec26-00h25-927.md)**: Livre « Le patrimoine mondial de l'UNESCO » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-918](item/TODO-30dec26-00h25-918.md)**: Livre « L'opéra » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-582](item/TODO-30dec26-00h25-582.md)**: Livre « Le rock » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-836](item/TODO-30dec26-00h25-836.md)**: Livre « La chanson française » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-120](item/TODO-30dec26-00h25-120.md)**: Livre « Le hip-hop » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-849](item/TODO-30dec26-00h25-849.md)**: Livre « Le reggae et les musiques des Caraïbes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-650](item/TODO-30dec26-00h25-650.md)**: Livre « La musique électronique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-833](item/TODO-30dec26-00h25-833.md)**: Livre « Les instruments de musique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-395](item/TODO-30dec26-00h25-395.md)**: Livre « Le piano » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-709](item/TODO-30dec26-00h25-709.md)**: Livre « La guitare » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-318](item/TODO-30dec26-00h25-318.md)**: Livre « Le théâtre » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-760](item/TODO-30dec26-00h25-760.md)**: Livre « Le cirque » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-543](item/TODO-30dec26-00h25-543.md)**: Livre « La magie et l'illusion » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-70](item/TODO-30dec26-00h25-70.md)**: Livre « La marionnette » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-472](item/TODO-30dec26-00h25-472.md)**: Livre « Le cinéma d'animation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-408](item/TODO-30dec26-00h25-408.md)**: Livre « Les séries télévisées » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-805](item/TODO-30dec26-00h25-805.md)**: Livre « La science-fiction » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-239](item/TODO-30dec26-00h25-239.md)**: Livre « Le roman policier » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-73](item/TODO-30dec26-00h25-73.md)**: Livre « La fantasy » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-774](item/TODO-30dec26-00h25-774.md)**: Livre « La poésie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-246](item/TODO-30dec26-00h25-246.md)**: Livre « Les contes et légendes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-955](item/TODO-30dec26-00h25-955.md)**: Livre « La littérature jeunesse » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-604](item/TODO-30dec26-00h25-604.md)**: Livre « Les prix Nobel de littérature » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-584](item/TODO-30dec26-00h25-584.md)**: Livre « La littérature anglaise » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-829](item/TODO-30dec26-00h25-829.md)**: Livre « La littérature russe » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-507](item/TODO-30dec26-00h25-507.md)**: Livre « L'histoire de la langue française » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-249](item/TODO-30dec26-00h25-249.md)**: Livre « Les langues régionales de France » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-632](item/TODO-30dec26-00h25-632.md)**: Livre « L'espéranto et les langues construites » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-250](item/TODO-30dec26-00h25-250.md)**: Livre « La presse et le journalisme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-190](item/TODO-30dec26-00h25-190.md)**: Livre « Les bibliothèques et les archives » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-660](item/TODO-30dec26-00h25-660.md)**: Livre « La légende arthurienne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-602](item/TODO-30dec26-00h25-602.md)**: Livre « Les droits de l'homme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-696](item/TODO-30dec26-00h25-696.md)**: Livre « Le droit français » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-89](item/TODO-30dec26-00h25-89.md)**: Livre « L'ONU et les organisations internationales » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-92](item/TODO-30dec26-00h25-92.md)**: Livre « L'éducation et les pédagogies » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-268](item/TODO-30dec26-00h25-268.md)**: Livre « La sociologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-19](item/TODO-30dec26-00h25-19.md)**: Livre « L'anthropologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-651](item/TODO-30dec26-00h25-651.md)**: Livre « L'archéologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-761](item/TODO-30dec26-00h25-761.md)**: Livre « La monnaie et la bourse » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-10](item/TODO-30dec26-00h25-10.md)**: Livre « Les coopératives et l'économie sociale » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-8](item/TODO-30dec26-00h25-8.md)**: Livre « Le syndicalisme et les mouvements sociaux » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-81](item/TODO-30dec26-00h25-81.md)**: Livre « La laïcité » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-264](item/TODO-30dec26-00h25-264.md)**: Livre « La logique et l'argumentation » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-379](item/TODO-30dec26-00h25-379.md)**: Livre « Les migrations humaines » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-503](item/TODO-30dec26-00h25-503.md)**: Livre « L'urbanisme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-838](item/TODO-30dec26-00h25-838.md)**: Livre « L'espionnage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-300](item/TODO-30dec26-00h25-300.md)**: Livre « Les jeux de société » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-362](item/TODO-30dec26-00h25-362.md)**: Livre « Le jeu de go » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-807](item/TODO-30dec26-00h25-807.md)**: Livre « Les jeux de cartes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-726](item/TODO-30dec26-00h25-726.md)**: Livre « La philatélie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-284](item/TODO-30dec26-00h25-284.md)**: Livre « La numismatique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-422](item/TODO-30dec26-00h25-422.md)**: Livre « Le modélisme » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-808](item/TODO-30dec26-00h25-808.md)**: Livre « La couture » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-294](item/TODO-30dec26-00h25-294.md)**: Livre « Le tricot et la broderie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-762](item/TODO-30dec26-00h25-762.md)**: Livre « Les parfums » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-134](item/TODO-30dec26-00h25-134.md)**: Livre « Les casse-tête et énigmes » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-789](item/TODO-30dec26-00h25-789.md)**: Livre « L'origami » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-892](item/TODO-30dec26-00h25-892.md)**: Livre « La généalogie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-206](item/TODO-30dec26-00h25-206.md)**: Livre « L'héraldique et les drapeaux » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-646](item/TODO-30dec26-00h25-646.md)**: Livre « Les fêtes et traditions » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-993](item/TODO-30dec26-00h25-993.md)**: Livre « Les calendriers et la mesure du temps » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-666](item/TODO-30dec26-00h25-666.md)**: Livre « Léonard de Vinci » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-568](item/TODO-30dec26-00h25-568.md)**: Livre « Marie Curie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-474](item/TODO-30dec26-00h25-474.md)**: Livre « Charles Darwin » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-758](item/TODO-30dec26-00h25-758.md)**: Livre « Jules Verne » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-396](item/TODO-30dec26-00h25-396.md)**: Livre « Jeanne d'Arc » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-53](item/TODO-30dec26-00h25-53.md)**: Livre « Cléopâtre » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-273](item/TODO-30dec26-00h25-273.md)**: Livre « Gandhi » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-413](item/TODO-30dec26-00h25-413.md)**: Livre « Nelson Mandela » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-186](item/TODO-30dec26-00h25-186.md)**: Livre « Victor Schœlcher et les abolitions » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-949](item/TODO-30dec26-00h25-949.md)**: Livre « Les femmes scientifiques » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-188](item/TODO-30dec26-00h25-188.md)**: Livre « Galilée et la révolution scientifique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-371](item/TODO-30dec26-00h25-371.md)**: Livre « Mozart » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-217](item/TODO-30dec26-00h25-217.md)**: Livre « Vincent van Gogh » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-184](item/TODO-30dec26-00h25-184.md)**: Livre « Antoine de Saint-Exupéry » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-207](item/TODO-30dec26-00h25-207.md)**: Livre « Les grands explorateurs bretons » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-523](item/TODO-30dec26-00h25-523.md)**: Livre « La boulangerie et la meunerie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-844](item/TODO-30dec26-00h25-844.md)**: Livre « Les sapeurs-pompiers » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-357](item/TODO-30dec26-00h25-357.md)**: Livre « La sylviculture et les métiers du bois » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-999](item/TODO-30dec26-00h25-999.md)**: Livre « L'élevage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-558](item/TODO-30dec26-00h25-558.md)**: Livre « La viticulture et l'œnologie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-387](item/TODO-30dec26-00h25-387.md)**: Livre « La maçonnerie et la taille de pierre » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-915](item/TODO-30dec26-00h25-915.md)**: Livre « La tapisserie et le textile » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-873](item/TODO-30dec26-00h25-873.md)**: Livre « La cordonnerie et le travail du cuir » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-117](item/TODO-30dec26-00h25-117.md)**: Livre « La lutherie et la facture d'instruments » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-442](item/TODO-30dec26-00h25-442.md)**: Livre « La joaillerie et l'orfèvrerie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-446](item/TODO-30dec26-00h25-446.md)**: Livre « L'imprimerie et la reliure » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-667](item/TODO-30dec26-00h25-667.md)**: Livre « La coutellerie » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-108](item/TODO-30dec26-00h25-108.md)**: Livre « La vannerie et les fibres végétales » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-76](item/TODO-30dec26-00h25-76.md)**: Livre « Les métiers de la justice » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:25-74](item/TODO-30dec26-00h25-74.md)**: Livre « Les métiers du spectacle » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:26-562](item/TODO-30dec26-00h26-562.md)**: Livre « La sexualité » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:26-316](item/TODO-30dec26-00h26-316.md)**: Livre « Le BDSM » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-00:26-21](item/TODO-30dec26-00h26-21.md)**: Livre « La littérature érotique » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-09:40-200](item/TODO-30dec26-09h40-200.md)**: Livre « Le libertinage » dans la bibliothèque des livres (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-09:54-961](item/TODO-30dec26-09h54-961.md)**: Bibliothèque en anglais : les livres existants des contributeurs (en) (demande du 30/12/2026). Dépend de : aucune.
- [ ] **[TODO-30dec26-09:54-253](item/TODO-30dec26-09h54-253.md)**: Bibliothèque en espagnol : les livres existants des contributeurs (es) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-283](item/TODO-30dec26-09h54-283.md)**: Bibliothèque en italien : les livres existants des contributeurs (it) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-235](item/TODO-30dec26-09h54-235.md)**: Bibliothèque en allemand : les livres existants des contributeurs (de) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-994](item/TODO-30dec26-09h54-994.md)**: Bibliothèque en portugais : les livres existants des contributeurs (pt) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-230](item/TODO-30dec26-09h54-230.md)**: Bibliothèque en néerlandais : les livres existants des contributeurs (nl) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-38](item/TODO-30dec26-09h54-38.md)**: Bibliothèque en turc : les livres existants des contributeurs (tr) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-494](item/TODO-30dec26-09h54-494.md)**: Bibliothèque en chinois : les livres existants des contributeurs (zh) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-417](item/TODO-30dec26-09h54-417.md)**: Bibliothèque en japonais : les livres existants des contributeurs (ja) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-928](item/TODO-30dec26-09h54-928.md)**: Bibliothèque en arabe : les livres existants des contributeurs (ar) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-344](item/TODO-30dec26-09h54-344.md)**: Bibliothèque en persan : les livres existants des contributeurs (fa) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-479](item/TODO-30dec26-09h54-479.md)**: Bibliothèque en russe : les livres existants des contributeurs (ru) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-789](item/TODO-30dec26-09h54-789.md)**: Bibliothèque en polonais : les livres existants des contributeurs (pl) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-881](item/TODO-30dec26-09h54-881.md)**: Bibliothèque en indonésien : les livres existants des contributeurs (id) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-892](item/TODO-30dec26-09h54-892.md)**: Bibliothèque en tchèque : les livres existants des contributeurs (cs) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-592](item/TODO-30dec26-09h54-592.md)**: Bibliothèque en coréen : les livres existants des contributeurs (ko) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-440](item/TODO-30dec26-09h54-440.md)**: Bibliothèque en vietnamien : les livres existants des contributeurs (vi) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-482](item/TODO-30dec26-09h54-482.md)**: Bibliothèque en ukrainien : les livres existants des contributeurs (uk) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-316](item/TODO-30dec26-09h54-316.md)**: Bibliothèque en hongrois : les livres existants des contributeurs (hu) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-16:50-170](item/TODO-30dec26-16h50-170.md)**: Livres générés (MCP) en portugais : 10 livres (pt) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-994.
- [ ] **[TODO-30dec26-16:50-583](item/TODO-30dec26-16h50-583.md)**: Livres générés (MCP) en néerlandais : 10 livres (nl) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-230.
- [ ] **[TODO-30dec26-16:50-607](item/TODO-30dec26-16h50-607.md)**: Livres générés (MCP) en turc : 10 livres (tr) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-38.
- [ ] **[TODO-30dec26-16:50-7](item/TODO-30dec26-16h50-7.md)**: Livres générés (MCP) en chinois : 10 livres (zh) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-494.
- [ ] **[TODO-30dec26-16:50-350](item/TODO-30dec26-16h50-350.md)**: Livres générés (MCP) en japonais : 10 livres (ja) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-417.
- [ ] **[TODO-30dec26-16:50-178](item/TODO-30dec26-16h50-178.md)**: Livres générés (MCP) en arabe : 10 livres (ar) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-928.
- [ ] **[TODO-30dec26-16:50-646](item/TODO-30dec26-16h50-646.md)**: Livres générés (MCP) en persan : 10 livres (fa) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-344.
- [ ] **[TODO-30dec26-16:50-624](item/TODO-30dec26-16h50-624.md)**: Livres générés (MCP) en russe : 10 livres (ru) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-479.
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

# TODO

Feuille de route de Wikipedia2Book (spécifications : [fonctionnelle](../FunctionalSpec.fr.md), [technique](../TechnicalSpec.fr.md)).

**Priorité** (demande du 30/12/2026) : chercher et ajouter les livres existants des contributeurs passe avant la génération de livres par MCP. Leurs lots sont en tête du tableau « Lots » (les lots `[!]` sont sautés), devant les lots de génération par thème.

États : `[ ]` à faire ; `[~]` en cours (fait en partie, ou une vérification automatisable n'est pas encore passée) ; `[?]` à valider par une personne (tout ce qui est automatisable est passé, il reste un constat humain, décrit dans « Validation humaine attendue » de la fiche : ces actions sont déplacées dans [Actions à valider](Todo-a-valider.md) et passent dans [Actions réalisées](Todo-done.md) en `[x]` une fois le constat fait) ; `[!]` bloqué (attend une décision, un accès ou un matériel : la raison est dite) ; `[x]` réalisé et validé. Chaque action ouverte tient sur une ligne et dit de quoi elle dépend (« Dépend de : ») ; son détail et ses critères d'acceptation sont dans sa fiche `item/<identifiant>.md` (`h` à la place de `:` dans le nom du fichier). Elle n'est cochée `[x]` qu'une fois ses critères constatés, puis déplacée dans [Actions réalisées](Todo-done.md). Les tâches manuelles de l'utilisateur sont dans [todoManuel.md](todoManuel.md). Les actions `[~]` d'avant le 2026-12-22 peuvent encore attendre un constat humain : elles passent en `[?]` quand on les revoit.

> **Livres dans toutes les langues** : le blocage des livres non français du 30/12/2026 (« français seulement ») est levé le 30/12/2026 à la demande de l'utilisateur. **Livres générés (MCP)** : français et anglais ; dans chaque autre langue, 10 livres seulement (demande du 30/12/2026). L'espagnol, l'italien et l'allemand en ont déjà davantage : ne pas y en ajouter, même si une fiche demande 5 langues. Cette limite ne concerne pas les livres des contributeurs. **Ne supprimer aucun livre déjà généré**, dans aucune langue, même au-delà de cette limite ou en cas de doublon (demande du 30/12/2026).

## Lots

Groupes d'actions cohérents, réalisés chacun par le sous-agent `todo` (une action = un commit).

| Lot | Titre | Actions | Dépend de | État |
|-----|-------|---------|-----------|------|
| LOT-48 | Livres des contributeurs en français : recherche des livres restants | TODO-30dec26-10:03-930, TODO-30dec26-10:03-935, TODO-30dec26-10:03-674 | aucun | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot48 · main · 2027-01-02 15:18 |
| LOT-29 | Bibliothèque des livres existants : anglais (en) | TODO-30dec26-09:54-961 | aucun | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot29 · main · 2027-01-02 15:13 |
| LOT-30 | Bibliothèque des livres existants : espagnol (es) | TODO-30dec26-09:54-253 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot30 · main · 2027-01-02 15:13 |
| LOT-31 | Bibliothèque des livres existants : italien (it) | TODO-30dec26-09:54-283 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot31 · main · 2027-01-02 15:13 |
| LOT-32 | Bibliothèque des livres existants : allemand (de) | TODO-30dec26-09:54-235 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot32 · main · 2027-01-02 15:13 |
| LOT-33 | Bibliothèque des livres existants : portugais (pt) | TODO-30dec26-09:54-994 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot33 · main · 2027-01-02 15:13 |
| LOT-34 | Bibliothèque des livres existants : néerlandais (nl) | TODO-30dec26-09:54-230 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot34 · main · 2027-01-02 15:13 |
| LOT-35 | Bibliothèque des livres existants : turc (tr) | TODO-30dec26-09:54-38 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot35 · main · 2027-01-02 15:13 |
| LOT-36 | Bibliothèque des livres existants : chinois (zh) | TODO-30dec26-09:54-494 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot36 · main · 2027-01-02 15:13 |
| LOT-37 | Bibliothèque des livres existants : japonais (ja) | TODO-30dec26-09:54-417 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot37 · main · 2027-01-02 15:13 |
| LOT-38 | Bibliothèque des livres existants : arabe (ar) | TODO-30dec26-09:54-928 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot38 · main · 2027-01-02 15:13 |
| LOT-39 | Bibliothèque des livres existants : persan (fa) | TODO-30dec26-09:54-344 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot39 · main · 2027-01-02 15:13 |
| LOT-40 | Bibliothèque des livres existants : russe (ru) | TODO-30dec26-09:54-479 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot40 · main · 2027-01-02 15:13 |
| LOT-41 | Bibliothèque des livres existants : polonais (pl) | TODO-30dec26-09:54-789 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot41 · main · 2027-01-02 15:13 |
| LOT-42 | Bibliothèque des livres existants : indonésien (id) | TODO-30dec26-09:54-881 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot42 · main · 2027-01-02 15:13 |
| LOT-43 | Bibliothèque des livres existants : tchèque (cs) | TODO-30dec26-09:54-892 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot43 · main · 2027-01-02 15:13 |
| LOT-44 | Bibliothèque des livres existants : coréen (ko) | TODO-30dec26-09:54-592 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot44 · main · 2027-01-02 15:13 |
| LOT-45 | Bibliothèque des livres existants : vietnamien (vi) | TODO-30dec26-09:54-440 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot45 · main · 2027-01-02 15:13 |
| LOT-46 | Bibliothèque des livres existants : ukrainien (uk) | TODO-30dec26-09:54-482 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot46 · main · 2027-01-02 15:13 |
| LOT-47 | Bibliothèque des livres existants : hongrois (hu) | TODO-30dec26-09:54-316 | LOT-29 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot47 · main · 2027-01-02 15:13 |
| LOT-25 | Livres : plan de lecture et doublons (1/4) | TODO-30dec26-06:49-182, TODO-30dec26-06:49-850, TODO-30dec26-06:49-343, TODO-30dec26-06:49-193, TODO-30dec26-06:49-504, TODO-30dec26-06:49-567, TODO-30dec26-06:49-378 | aucun | [?] claude/sharp-bell-xprhl5 |
| LOT-26 | Livres : plan de lecture et doublons (2/4) | TODO-30dec26-06:49-158, TODO-30dec26-06:49-167, TODO-30dec26-06:49-273, TODO-30dec26-06:49-849, TODO-30dec26-06:49-728, TODO-30dec26-06:49-814, TODO-30dec26-06:49-20 | aucun | [?] claude/sharp-bell-xprhl5 |
| LOT-27 | Livres : plan de lecture et doublons (3/4) | TODO-30dec26-06:49-114, TODO-30dec26-06:49-177, TODO-30dec26-06:49-46, TODO-30dec26-06:49-815, TODO-30dec26-06:49-68, TODO-30dec26-06:49-963, TODO-30dec26-06:49-224 | aucun | [?] claude/sharp-bell-xprhl5 |
| LOT-28 | Livres : plan de lecture et doublons (4/4) | TODO-30dec26-06:49-485, TODO-30dec26-06:49-201, TODO-30dec26-06:49-42, TODO-30dec26-06:49-469, TODO-30dec26-06:49-234, TODO-30dec26-06:49-880 | aucun | [?] claude/sharp-bell-xprhl5 |
| LOT-50 | Livres générés (MCP) en portugais : 10 livres (pt) | TODO-30dec26-16:50-170 | LOT-49, LOT-33 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot50 · main · 2027-01-02 15:13 |
| LOT-51 | Livres générés (MCP) en néerlandais : 10 livres (nl) | TODO-30dec26-16:50-583 | LOT-49, LOT-34 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot51 · main · 2027-01-02 15:13 |
| LOT-52 | Livres générés (MCP) en turc : 10 livres (tr) | TODO-30dec26-16:50-607 | LOT-49, LOT-35 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot52 · main · 2027-01-02 15:13 |
| LOT-53 | Livres générés (MCP) en chinois : 10 livres (zh) | TODO-30dec26-16:50-7 | LOT-49, LOT-36 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot53 · main · 2027-01-02 15:13 |
| LOT-54 | Livres générés (MCP) en japonais : 10 livres (ja) | TODO-30dec26-16:50-350 | LOT-49, LOT-37 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot54 · main · 2027-01-02 15:13 |
| LOT-55 | Livres générés (MCP) en arabe : 10 livres (ar) | TODO-30dec26-16:50-178 | LOT-49, LOT-38 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot55 · main · 2027-01-02 15:13 |
| LOT-56 | Livres générés (MCP) en persan : 10 livres (fa) | TODO-30dec26-16:50-646 | LOT-49, LOT-39 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot56 · main · 2027-01-02 15:13 |
| LOT-57 | Livres générés (MCP) en russe : 10 livres (ru) | TODO-30dec26-16:50-624 | LOT-49, LOT-40 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot57 · main · 2027-01-02 15:13 |
| LOT-58 | Livres générés (MCP) en polonais : 10 livres (pl) | TODO-30dec26-16:50-148 | LOT-49, LOT-41 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot58 · main · 2027-01-02 15:13 |
| LOT-59 | Livres générés (MCP) en indonésien : 10 livres (id) | TODO-30dec26-16:50-773 | LOT-49, LOT-42 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot59 · main · 2027-01-02 15:13 |
| LOT-60 | Livres générés (MCP) en tchèque : 10 livres (cs) | TODO-30dec26-16:50-633 | LOT-49, LOT-43 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot60 · main · 2027-01-02 15:13 |
| LOT-61 | Livres générés (MCP) en coréen : 10 livres (ko) | TODO-30dec26-16:50-810 | LOT-49, LOT-44 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot61 · main · 2027-01-02 15:13 |
| LOT-62 | Livres générés (MCP) en vietnamien : 10 livres (vi) | TODO-30dec26-16:50-304 | LOT-49, LOT-45 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot62 · main · 2027-01-02 15:13 |
| LOT-63 | Livres générés (MCP) en ukrainien : 10 livres (uk) | TODO-30dec26-16:50-44 | LOT-49, LOT-46 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot63 · main · 2027-01-02 15:13 |
| LOT-64 | Livres générés (MCP) en hongrois : 10 livres (hu) | TODO-30dec26-16:50-268 | LOT-49, LOT-47 | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot64 · main · 2027-01-02 15:13 |
| LOT-65 | Lien Wikipedia2Book dans les modèles de livre des wikis | TODO-1jan27-17:08-851, TODO-1jan27-17:08-198, TODO-1jan27-17:08-706, TODO-1jan27-17:08-698, TODO-1jan27-17:08-395, TODO-1jan27-17:08-696, TODO-1jan27-17:08-460 | aucun | [~] session_01GwDBoYyWMTRSNzkUnsc1wA-lot65 · main · 2027-01-02 15:18 |
| LOT-66 | Page d'accueil : informations et régénération des livres | TODO-2jan27-07:28-816, TODO-2jan27-07:31-686 | aucun | [~] premier passage de nuit à constater (prévu le 03/01/2027 à 01:23 UTC) |
| LOT-67 | Ouverture des livres de contributeurs : contrôle de fichier dans le navigateur | TODO-2jan27-15:46-324 | aucun | [ ] |
| LOT-68 | Livres générés : suites du tri du 30/12/2026 et couvertures | TODO-2jan27-15:49-1, TODO-2jan27-15:50-621 | aucun | [!] deux décisions de l'utilisateur |

## 0. Suivi et statistiques

Tout est réalisé : voir [Actions réalisées](Todo-done.md).

## 1. Nouvelles fonctionnalités

- [!] **[TODO-2jan27-15:49-1](item/TODO-2jan27-15h49-1.md)**: Livres retirés du TODO le 30/12/2026 : 68 faits en français seulement, 139 sans livre (décision : faire l'anglais ? abandonner les autres ?). Dépend de : décision de l'utilisateur.
- [~] **[TODO-30dec26-10:03-935](item/TODO-30dec26-10h03-935.md)**: Bibliothèque en français : d'autres livres des pages personnelles de contributeurs (demande du 30/12/2026). Dépend de : aucune. Reste : ouverture depuis le site publié (217 livres ajoutés).
- [~] **[TODO-30dec26-10:03-674](item/TODO-30dec26-10h03-674.md)**: Bibliothèque en français : photos manquantes des livres des contributeurs (demande du 30/12/2026). Dépend de : aucune. Reste : photo de 8 livres (255 changées) ; Commons non joignable depuis la session du 31/12/2026.
- [~] **[TODO-30dec26-09:54-961](item/TODO-30dec26-09h54-961.md)**: Bibliothèque en anglais : les livres existants des contributeurs (en) (demande du 30/12/2026). Dépend de : aucune.
- [~] **[TODO-30dec26-09:54-283](item/TODO-30dec26-09h54-283.md)**: Bibliothèque en italien : les livres existants des contributeurs (it) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-235](item/TODO-30dec26-09h54-235.md)**: Bibliothèque en allemand : les livres existants des contributeurs (de) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-230](item/TODO-30dec26-09h54-230.md)**: Bibliothèque en néerlandais : les livres existants des contributeurs (nl) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-09:54-38](item/TODO-30dec26-09h54-38.md)**: Bibliothèque en turc : les livres existants des contributeurs (tr) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-417](item/TODO-30dec26-09h54-417.md)**: Bibliothèque en japonais : les livres existants des contributeurs (ja) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-344](item/TODO-30dec26-09h54-344.md)**: Bibliothèque en persan : les livres existants des contributeurs (fa) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-789](item/TODO-30dec26-09h54-789.md)**: Bibliothèque en polonais : les livres existants des contributeurs (pl) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-881](item/TODO-30dec26-09h54-881.md)**: Bibliothèque en indonésien : les livres existants des contributeurs (id) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-09:54-892](item/TODO-30dec26-09h54-892.md)**: Bibliothèque en tchèque : les livres existants des contributeurs (cs) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-592](item/TODO-30dec26-09h54-592.md)**: Bibliothèque en coréen : les livres existants des contributeurs (ko) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-440](item/TODO-30dec26-09h54-440.md)**: Bibliothèque en vietnamien : les livres existants des contributeurs (vi) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [ ] **[TODO-30dec26-09:54-482](item/TODO-30dec26-09h54-482.md)**: Bibliothèque en ukrainien : les livres existants des contributeurs (uk) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-09:54-316](item/TODO-30dec26-09h54-316.md)**: Bibliothèque en hongrois : les livres existants des contributeurs (hu) (demande du 30/12/2026). Dépend de : TODO-30dec26-09:54-961.
- [~] **[TODO-30dec26-16:50-607](item/TODO-30dec26-16h50-607.md)**: Livres générés (MCP) en turc : 10 livres (tr) (demande du 30/12/2026). Dépend de : TODO-30dec26-16:50-975, TODO-30dec26-09:54-38.
- [~] **[TODO-1jan27-17:08-851](item/TODO-1jan27-17h08-851.md)**: Lien Wikipedia2Book dans les modèles de livre : relevé par langue et contrôle des wikis non joignables (demande du 01/01/2027). Dépend de : aucune.
- [ ] **[TODO-1jan27-17:08-198](item/TODO-1jan27-17h08-198.md)**: Lien Wikipedia2Book dans le modèle de livre italien (it) : proposition en page de discussion (demande du 01/01/2027). Dépend de : aucune.
- [ ] **[TODO-1jan27-17:08-706](item/TODO-1jan27-17h08-706.md)**: Lien Wikipedia2Book dans le modèle de livre allemand (de) : demande en page de discussion (demande du 01/01/2027). Dépend de : aucune.
- [ ] **[TODO-1jan27-17:08-698](item/TODO-1jan27-17h08-698.md)**: Lien Wikipedia2Book dans les modèles de livre portugais, néerlandais, tchèque et indonésien (pt, nl, cs, id) (demande du 01/01/2027). Dépend de : aucune.
- [ ] **[TODO-1jan27-17:08-395](item/TODO-1jan27-17h08-395.md)**: Lien Wikipedia2Book dans les modèles de livre russe, turc, hongrois, ukrainien, polonais et vietnamien (ru, tr, hu, uk, pl, vi) (demande du 01/01/2027). Dépend de : aucune.
- [ ] **[TODO-1jan27-17:08-696](item/TODO-1jan27-17h08-696.md)**: Lien Wikipedia2Book dans les modèles de livre arabe et persan (ar, fa) (demande du 01/01/2027). Dépend de : aucune.
- [ ] **[TODO-1jan27-17:08-460](item/TODO-1jan27-17h08-460.md)**: Lien Wikipedia2Book dans les modèles de livre des autres Wikipédias et des projets frères (demande du 01/01/2027). Dépend de : TODO-1jan27-17:08-698, TODO-1jan27-17:08-395, TODO-1jan27-17:08-696.

## 2. Améliorations possibles

- [~] **[TODO-2jan27-07:31-686](item/TODO-2jan27-07h31-686.md)**: Livres de la page d'accueil : régénérer une langue par nuit (section 1.6 de la spécification technique). Dépend de : aucune.

## 3. Problèmes et bugs

- [!] **[TODO-2jan27-15:50-621](item/TODO-2jan27-15h50-621.md)**: Introductions qui décrivent une ancienne couverture, remplacée par les vignettes automatiques (88 fichiers YAML en français). Dépend de : décision de l'utilisateur.
- [ ] **[TODO-2jan27-15:46-324](item/TODO-2jan27-15h46-324.md)**: Ouverture d'un livre de contributeur impossible quand Wikimédia limite l'adresse du visiteur (HTTP 429). Dépend de : aucune.

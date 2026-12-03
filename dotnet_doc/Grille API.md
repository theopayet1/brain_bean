---
tags:
  - projet/csharp
  - type/reference
  - techno/csharp
  - techno/dotnet
  - sujet/evaluation
  - statut/a-jour
aliases:
  - Grille d'évaluation API
  - Checklist du rendu API
cree: 2026-10-26
maj: 2026-10-26
---

# Grille d'évaluation API — où réviser

> [!abstract] En une phrase
> Les **6 critères** de la grille d'évaluation (P2028 DI2 API, créée le 14 octobre 2026), avec pour chacun **ce qu'il faut pour 15 et pour 20** et **la note à relire**, puis la **checklist du rendu**.

> [!info] Le barème
> Chaque critère est noté **Non réalisé (0)**, **Non acquis (5)**, **En cours d'acquisition (9)**, **Acquis (15)** ou **Maîtrisé (20)**.

---

## 📋 Les 6 critères

| Code | Sujet | Acquis (15) | Maîtrisé (20) | À relire |
|---|---|---|---|---|
| **API-01** | Modèle de données | Cohérent et **normalisé** | **Optimisé**, **indexé**, **justifié** | [[04 Concevoir le modèle de données]] |
| **API-02** | Endpoints REST | Clairs et conformes (verbes, codes HTTP) | **Cohérente**, **versionnée**, pensée pour l'**évolution** | [[05 Concevoir des endpoints REST]] |
| **API-03** | Auth & sécurité | Authentification (**annuaire**) + contrôle des accès | **Rôles**, **jetons**, **moindre privilège** | [[06 Authentification et autorisation]] |
| **API-04** | Service externe | Intégration **fiable** | **Cache** + **résilience aux pannes** | [[00 API tierces]], [[01 Cache et résilience]] |
| **API-05** | Qualité & tests | Code propre + tests **automatisés** | **Couverture significative**, code **exemplaire** | [[02 Tests d'intégration et couverture]] |
| **API-06** | Documentation | Claire et **à jour** | **Complète**, **exemples**, **contrat partagé** | [[07 Documenter l'API (OpenAPI)]] |

> [!warning] Le piège d'API-05
> Des tests **manuels** (Swagger, Postman) plafonnent à **9**. Il faut des tests qui tournent avec `dotnet test`.

### Les compétences du référentiel

| Compétence | Critères |
|---|---|
| **B.02.C.02** Préparer l'intégrité du code | API-03 |
| **B.02.C.04** Piloter le développement back-end | API-01, API-02, API-04, API-05 |
| **B.03.C.06** Organiser la documentation technique | API-06 |

---

## ✅ Checklist du rendu

### API-01 — Modèle de données

- [ ] Un **schéma** (diagramme entité-relation) du modèle
- [ ] Aucune information en double (**3FN**), ou une copie **voulue et justifiée**
- [ ] Les **relations** et leur `OnDelete` choisis exprès
- [ ] Des **index** sur les colonnes recherchées ou triées, un index **unique** pour chaque règle d'unicité
- [ ] Un **tableau de justification** des choix

### API-02 — Endpoints REST

- [ ] Ressources au **pluriel**, **aucun verbe** dans les URL
- [ ] Les bons **codes HTTP** (`201` + `Location` à la création, `204`, `404`, `409`…)
- [ ] Un seul format d'erreur : **ProblemDetails**
- [ ] Une **version** dans l'URL (`/api/v1/…`)
- [ ] Les listes **paginées**

### API-03 — Authentification & sécurité

- [ ] Connexion par l'**annuaire** (LDAPS), aucun mot de passe en base
- [ ] **JWT** court + **refresh token** (haché, rotation)
- [ ] **Rôles** sur les routes, et une **fallback policy** (tout fermé par défaut)
- [ ] **Moindre privilège** : compte de service en lecture, token Zabbix en lecture, utilisateur de base dédié
- [ ] **Limite de tentatives** sur le login, secrets hors du repo

### API-04 — Service externe

- [ ] Client HTTP **typé** dans un projet-feuille
- [ ] **Résilience** : `AddStandardResilienceHandler` (retry, circuit breaker, timeouts)
- [ ] **Cache** des données stables, et la **dernière valeur connue** en cas de panne
- [ ] Une panne du service donne un **`503`** propre

### API-05 — Qualité & tests

- [ ] Tests **unitaires** sur la couche `Application`
- [ ] Tests **d'intégration** (`WebApplicationFactory`) sur les routes et les droits
- [ ] Un **rapport de couverture**, et la couverture visible en **CI**
- [ ] Conventions écrites, **0 warning**

### API-06 — Documentation

- [ ] Commentaires `///` sur **chaque route** et **chaque DTO**, `[ProducesResponseType]` pour chaque code
- [ ] Des **exemples** (`<example>`) dans les DTO
- [ ] Le fichier **`openapi.json` versionné** dans le repo et partagé avec l'app
- [ ] Un **README** (français et anglais) avec les diagrammes

---

## 🔗 Liens

- [[csharp]] — accueil du vault
- [[Grille P1 Mobile]] — la grille du module Android *(lien valable dans brain_bean)*

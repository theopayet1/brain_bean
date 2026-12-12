---
tags:
  - projet/vue
  - type/index
  - techno/vue
  - sujet/navigation
  - statut/a-jour
aliases:
  - Router — section Vue
  - Vue Router
cree: 2026-12-10
maj: 2026-12-10
---

# Le router Vue

> [!abstract] En une phrase
> **Vue Router** associe une URL à un écran, charge chaque écran **seulement quand on y va**, et peut **bloquer** une route. Lire [[00 Les composables]] avant.

---

## 🧭 Dans quel ordre lire

```mermaid
flowchart TD
    A["01 Déclarer les routes"] --> B["02 Le lazy loading"]
    B --> C["03 Les meta de route"]
    C --> D["04 Les guards"]
```

| Note | Rôle | Équivalent Angular |
|---|---|---|
| [[01 Déclarer les routes]] | Le router et les `routes.ts` des fonctionnalités | `AppRoutingModule`, `XxxRoutingModule` |
| [[02 Le lazy loading]] | Charger un écran à la demande | `loadChildren` |
| [[03 Les meta de route]] | Attacher des infos à une route, typées | `data` |
| [[04 Les guards]] | Autoriser, refuser ou rediriger | `CanActivate` |

---

## 🔗 Liens

- [[vue]] — le sommaire du vault
- [[00 Architecture d'un projet Vue]] — la section suivante

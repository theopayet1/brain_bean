---
tags:
  - projet/vue
  - type/index
  - techno/vue
  - sujet/ui
  - statut/a-jour
aliases:
  - Composants — section Vue
cree: 2026-12-10
maj: 2026-12-11
---

# Les composants Vue

> [!abstract] En une phrase
> Tout ce qu'il faut pour écrire **un composant** : le fichier `.vue`, les données qui redessinent l'écran, le template, les entrées / sorties et le cycle de vie. Lire [[00 La base de Vue]] avant.

---

## 🧭 Dans quel ordre lire

```mermaid
flowchart TD
    A["01 Le fichier vue (SFC)"] --> B["02 La réactivité"]
    B --> C["03 Le template"]
    C --> D["04 Props et emits"]
    D --> E["05 Le cycle de vie"]
    E --> F["06 Les slots"]
    F --> G["07 Les composants de base"]
```

| Note | Rôle |
|---|---|
| [[01 Le fichier vue (SFC)]] | Les trois blocs d'un fichier `.vue` |
| [[02 La réactivité (ref et computed)]] | Les données qui mettent l'écran à jour toutes seules |
| [[03 Le template]] | `v-if`, `v-for`, `:prop`, `@event`, `v-model` |
| [[04 Props et emits]] | Ce qui entre dans un composant et ce qui en sort |
| [[05 Le cycle de vie d'un composant]] | `onMounted`, `onUnmounted` |
| [[06 Les slots]] | Laisser le parent remplir un trou (`<ng-content>`) |
| [[07 Les composants de base]] | `BaseField`, `BaseButton`… : `inheritAttrs`, `$attrs`, `defineModel`, attributs transmis |

---

## 🔗 Liens

- [[vue]] — le sommaire du vault
- [[00 Les composables]] — la section suivante : sortir la logique des composants

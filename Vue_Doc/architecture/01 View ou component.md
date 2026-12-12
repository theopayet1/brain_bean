---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - sujet/architecture
  - statut/a-jour
aliases:
  - View vs component
  - Page ou composant Vue
cree: 2026-12-10
maj: 2026-12-10
---

# View ou component — qu'est-ce qui fait une page

> [!abstract] En une phrase
> Techniquement tout est un composant. On appelle **view** celui que le **router** affiche, et **component** tous les autres. Lire [[00 Architecture d'un projet Vue]] avant.

---

## 🧩 La règle

| | View | Component |
|---|---|---|
| Définition | Composant **déclaré dans une route** | Composant **sans route** |
| Nom | Se termine par `View` : `UsersView.vue` | Nom métier : `UserTable.vue`, `BaseButton.vue` |
| Rôle | Assemble l'écran, charge les données | Affiche une partie, reçoit des props |

> [!info] La taille ne compte pas
> Un tableau complet de 300 lignes reste un **component** s'il n'a pas de route. Ce qui fait une view, c'est **la route**, pas la taille.

> [!example] Métaphore
> La view, c'est **la pièce** d'une maison, qui a une porte (l'URL). Les components sont **les meubles** : on peut les déplacer d'une pièce à l'autre.

---

## 🔁 Qui fait quoi

```mermaid
flowchart TD
    R["Router : /users"] --> V["UsersView.vue : charge les données"]
    V -->|"props"| T["UserTable.vue : affiche"]
    T -->|"emit remove"| V
```

> [!success] À faire
> La view **charge** les données et les passe aux components. Les components **affichent** et **émettent** des événements. Ils restent réutilisables et faciles à tester.

---

## 🔗 Liens

- [[02 Ranger par fonctionnalité]] — où ranger views et components
- [[04 Props et emits]] — le lien entre view et component

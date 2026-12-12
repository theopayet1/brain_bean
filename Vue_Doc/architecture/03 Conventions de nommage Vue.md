---
tags:
  - projet/vue
  - type/reference
  - techno/vue
  - sujet/architecture
  - sujet/conventions
  - statut/a-jour
aliases:
  - Style Guide Vue
  - Nommage Vue
cree: 2026-12-10
maj: 2026-12-11
---

# Conventions de nommage Vue — ce que dit le Style Guide

> [!abstract] En une phrase
> Le **Style Guide** officiel de Vue ne parle pas de dossiers, seulement de **noms**. Ces règles évitent les conflits avec le HTML et rendent le rôle d'un fichier visible. Lire [[02 Ranger par fonctionnalité]] avant.

---

## 🧩 Les règles officielles

| Règle | Exemple ✅ | Exemple ❌ | Pourquoi |
|---|---|---|---|
| Composants en **PascalCase** | `UserTable.vue` | `user-table.vue` | On reconnaît un composant au premier coup d'œil |
| Noms en **plusieurs mots** | `SignInView.vue`, `TodoItem.vue` | `Login.vue`, `Item.vue` | Évite les conflits avec les balises HTML actuelles et futures |
| Composants de base préfixés `Base` | `BaseButton.vue`, `BaseInput.vue` | `Button.vue` | Ils se rangent ensemble et se distinguent des composants métier |
| Composants uniques préfixés `The` ou `App` | `AppHeader.vue` | `Header.vue` | Il n'en existe qu'un dans l'app |
| Enfant étroitement lié : préfixé du parent | `UserTableRow.vue` | `Row.vue` | On voit à quel parent il appartient |

---

## 🔁 Les conventions courantes en plus

| Élément | Convention | Exemple |
|---|---|---|
| Dossiers | minuscules, en kebab-case si plusieurs mots | `users/`, `user-settings/` |
| Fichier `.vue` avec une route | Suffixe `View` | `UsersView.vue` |
| Pièce d'une seule page | Préfixe de la page | `SignInBrandPanel.vue` dans `signin/components/` |
| Brique d'interface réutilisable | Préfixe `Base` | `BaseField.vue`, `BaseAlert.vue` |
| Icône | Préfixe `Icon`, une par fichier | `icons/IconLock.vue` |
| Fichier `.ts` (fonctions) | camelCase, **jamais** PascalCase | `loginApi.ts`, `routes.ts`, `http.ts` |
| Balise d'un composant dans un template | PascalCase, auto-fermante si vide | `<SignInBrandPanel />`, pas `<sign-in-brand-panel>` |
| Composable | Préfixe `use` | `useCurrentUser.ts` |
| Props dans le script / dans le template | camelCase / kebab-case | `isAdmin` / `:is-admin` |
| Tests | `__tests__/xxx.spec.ts` | `__tests__/usersApi.spec.ts` |

---

## 🔗 Liens

- [[00 Architecture d'un projet Vue]] — le sommaire de la section
- [Style Guide Vue](https://vuejs.org/style-guide/) — la source officielle

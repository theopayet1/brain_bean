---
tags:
  - projet/vue
  - type/guide
  - techno/vue
  - sujet/architecture
  - statut/a-jour
aliases:
  - Arborescence Vue
  - View ou component
cree: 2026-12-10
maj: 2026-12-10
---

# Organiser un projet Vue — dossiers par fonctionnalité

> [!abstract] En une phrase
> Vue n'impose **aucune** arborescence : on range **par fonctionnalité**, et on distingue une **view** (a une route) d'un **component** (n'en a pas). Lire [[04 Vue Router]] avant.

---

## 🧩 Ce que dit la doc officielle

Vue ne fixe **pas** de structure de dossiers. Son **Style Guide** ne parle que des **noms** :

| Règle | Exemple |
|---|---|
| Fichiers de composants en **PascalCase** | `UserTable.vue` |
| Noms en **plusieurs mots** (évite les conflits avec les balises HTML) | `SignInView.vue`, pas `Login.vue` |
| Composants de base préfixés | `BaseButton.vue`, `AppHeader.vue` |

Le dossier `views/` du projet créé par `npm create vue` n'est **qu'un exemple** du modèle de départ.

---

## 🔁 View ou component ?

| | View | Component |
|---|---|---|
| Définition | Composant **déclaré dans le router** | Composant **sans route** |
| Nom | `…View.vue` | Nom métier : `UserTable.vue` |
| Exemple | `UsersView.vue` sur `/users` | Le tableau des utilisateurs, même gros |

> [!info] La taille ne compte pas
> Un tableau complet reste un **component** s'il n'a pas de route. Ce qui fait une view, c'est **la route**, pas la taille.

---

## 🗂️ Par fonctionnalité, pas par type

Plutôt que `views/`, `services/`, `components/` qui mélangent tout, on regroupe **ce qui change ensemble**. C'est l'équivalent d'un `FeatureModule` Angular, sans le fichier module.

```text
src/
├── main.ts
├── App.vue
├── router/index.ts          # assemble les routes des fonctionnalités
├── shared/                  # code commun (wrapper HTTP, utilitaires)
├── components/              # composants de base réutilisables (BaseButton…)
├── assets/styles/           # tokens et styles globaux
└── users/                   # une fonctionnalité
    ├── routes.ts            # = UsersRoutingModule
    ├── list/                # un sous-dossier par parcours / écran
    │   ├── UsersView.vue
    │   ├── UserTable.vue
    │   └── usersApi.ts
    └── edit/
        └── UserEditView.vue
```

| Question | Réponse |
|---|---|
| Faut-il un fichier « module » ? | **Non**, le dossier suffit |
| Faut-il un `routes.ts` par fonctionnalité ? | Oui dès qu'elle a plusieurs routes, ça garde `router/index.ts` court |
| Sous-dossier ou fichier à la racine de la fonctionnalité ? | **Sous-dossier** dès qu'un écran a plusieurs fichiers à lui (view + composants + appels API) |
| Deux fonctionnalités partagent du code ? | Il monte dans `shared/`. Elles ne s'importent **pas** l'une l'autre |
| Où vont les tests ? | À côté du code, dans `__tests__/xxx.spec.ts` |

> [!success] À faire
> Dossiers en minuscules, `.vue` en PascalCase, fichiers `.ts` en camelCase.

> [!failure] À éviter
> Un dossier `services/` géant ou un `views/` qui mélange toutes les fonctionnalités.

---

## 🔗 Liens

- [[04 Vue Router]] — le `routes.ts` de chaque fonctionnalité
- [[01 Vue pour un dev Angular]] — `FeatureModule` → dossier
- [Style Guide Vue](https://vuejs.org/style-guide/) — les règles de nommage

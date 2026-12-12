---
tags:
  - projet/vue
  - type/index
  - techno/vue
  - statut/a-jour
aliases:
  - Vue — MOC
  - Accueil Vue
cree: 2026-12-10
maj: 2026-12-11
---

# 🗂️ Vue — MOC

> [!abstract] Map of Content
> Page d'accueil de la doc **Vue 3** : un framework pour construire des écrans qui se mettent à jour tout seuls quand les données changent. Tout est expliqué **en partant d'Angular** (version avec `NgModule`).

---

## 🧭 Comment les sections s'emboîtent

```mermaid
flowchart TD
    B["La base : Angular → Vue, projet, TypeScript"] --> C["Composants : un écran"]
    C --> L["Composables : la logique partagée"]
    L --> R["Router : naviguer entre les écrans"]
    R --> A["Architecture : ranger le projet"]
    A --> H["HTTP : appeler une API"]
    H --> S["SCSS : le style et le design system"]
```

---

## 🧱 La base

- [[00 La base de Vue]] — sommaire de la section
  - [[01 Vue pour un dev Angular]] — la table de correspondance, **à lire en premier**
  - [[02 Créer et lancer un projet Vue]] — `npm create vue`, `main.ts`, les commandes
  - [[03 TypeScript dans Vue]] — ce qui active les types, et qui les vérifie

## 🧩 Les composants

- [[00 Les composants Vue]] — sommaire de la section
  - [[01 Le fichier vue (SFC)]] — script, template, style dans un seul fichier
  - [[02 La réactivité (ref et computed)]] — les données qui redessinent l'écran
  - [[03 Le template]] — `v-if`, `v-for`, `:prop`, `@event`, `v-model`
  - [[04 Props et emits]] — `@Input()` et `@Output()` en Vue
  - [[05 Le cycle de vie d'un composant]] — `onMounted`, `onUnmounted`
  - [[06 Les slots]] — laisser le parent remplir un trou (`<ng-content>`)
  - [[07 Les composants de base]] — `BaseField`, `BaseButton`… : `inheritAttrs`, `$attrs`, `defineModel`

## 🔧 Les composables

- [[00 Les composables]] — sommaire de la section
  - [[01 Les composables]] — ce qui remplace les services
  - [[02 Partager un état]] — singleton ou Pinia

## 🧭 Le router

- [[00 Le router Vue]] — sommaire de la section
  - [[01 Déclarer les routes]] — un router, des `routes.ts` par fonctionnalité, le spread `...`
  - [[02 Le lazy loading]] — charger un écran à la demande, et ce qui le casse
  - [[03 Les meta de route]] — `meta` et `RouteMeta` typé
  - [[04 Les guards]] — `beforeEach`, l'équivalent de `CanActivate`

## 🏗️ L'architecture

- [[00 Architecture d'un projet Vue]] — sommaire de la section
  - [[01 View ou component]] — ce qui fait une page
  - [[02 Ranger par fonctionnalité]] — les dossiers, `api/` et `components/` dans une fonctionnalité
  - [[03 Conventions de nommage Vue]] — Style Guide, `Base…`, `Icon…`, `loginApi.ts`

## 🌐 Appeler une API

- [[00 Appeler une API dans Vue]] — sommaire de la section : vue → module API → client du rôle → `HttpClient`
  - [[01 Le client HTTP commun]] — `get` / `post` / `put` / `delete` sur un seul `send`, erreurs typées
  - [[02 Un client HTTP par rôle]] — hériter de `HttpClient` : cookies et CSRF, ou jeton Bearer
  - [[03 Les modules API et les type guards]] — `loginApi.ts`, `usersApi.ts`, vérifier au lieu de caster
  - [[04 Tester un client HTTP]] — un faux `fetch` partagé dans Vitest

## 🎨 SCSS et design system

- [[00 SCSS dans Vue]] — sommaire de la section
  - [[01 Écrire du SCSS dans Vue]] — installer Sass, `scoped`, BEM avec `&__`
  - [[02 Les tokens en maps]] — maps, `@each`, variables CSS générées, `sass:color`
  - [[03 Fonctions et mixins SCSS]] — `color()`, `@include text()`, `@error`, `@content`
  - [[04 Organiser les fichiers SCSS]] — partials, `@use` / `@forward`, `_tools.scss`
  - [[05 Les icônes SVG]] — `BaseIcon`, `currentColor`, lire un `path`
  - [[06 Pièges CSS fréquents]] — `height: 100%`, marges fantômes, spécificité
  - [[07 Comparer les architectures CSS]] — CSS, SCSS, BEM, Modules, Tailwind : justifier son choix

---

## 🔗 Liens

- [Doc officielle Vue](https://vuejs.org/guide/introduction.html) — la référence
- [[00 Vite]] — l'outil qui lance et construit un projet Vue *(lien valable dans brain_bean)*
- [[00 TypeScript]] — le langage des scripts *(lien valable dans brain_bean)*

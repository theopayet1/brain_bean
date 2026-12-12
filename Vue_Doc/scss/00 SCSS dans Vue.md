---
tags:
  - projet/vue
  - type/index
  - techno/vue
  - techno/scss
  - sujet/design-system
  - statut/a-jour
aliases:
  - SCSS — section Vue
  - Sass dans Vue
cree: 2026-12-11
maj: 2026-12-11
---

# SCSS dans Vue

> [!abstract] En une phrase
> Écrire le style d'une app Vue en **SCSS pour de vrai** : pas du CSS avec des accolades imbriquées, mais des **tokens en maps**, des **fonctions**, des **mixins** et des fichiers bien découpés. Lire [[00 Les composants Vue]] avant.

---

## 🧭 Dans quel ordre lire

```mermaid
flowchart TD
    A["01 Écrire du SCSS dans Vue"] --> B["02 Les tokens en maps"]
    B --> C["03 Fonctions et mixins"]
    C --> D["04 Organiser les fichiers"]
    D --> E["05 Les icônes SVG"]
    E --> F["06 Pièges CSS fréquents"]
    F --> G["07 Comparer les architectures CSS"]
```

| Note | Rôle |
|---|---|
| [[01 Écrire du SCSS dans Vue]] | Installer Sass, `lang="scss"`, `scoped`, imbrication et BEM |
| [[02 Les tokens en maps]] | Les valeurs du design system, à un seul endroit, transformées en variables CSS |
| [[03 Fonctions et mixins SCSS]] | `color('primary')`, `@include text(…)`, `@include below('md')` |
| [[04 Organiser les fichiers SCSS]] | `_partials`, `@use` / `@forward`, le fichier `_tools` |
| [[05 Les icônes SVG]] | Une icône = un composant, `currentColor`, lire un `path` |
| [[06 Pièges CSS fréquents]] | `height: 100%` qui ne marche pas, marges fantômes, spécificité |
| [[07 Comparer les architectures CSS]] | CSS natif, SCSS, BEM, CSS Modules, utilitaires : de quoi argumenter à l'oral |

---

## 🗂️ Les fichiers

```text
src/assets/styles/
├── _tokens.scss       maps + fonctions        (ne génère aucun CSS)
├── _breakpoints.scss  map + mixin below()     (ne génère aucun CSS)
├── _mixins.scss       text(), button-reset, focus-ring
├── _tools.scss        @forward des 3 fichiers ← ce que chaque composant importe
└── main.scss          :root { --color-… } + reset, importé UNE fois dans main.ts
```

> [!example] Exemple réel
> Toute cette section vient du front **MUSC-FRONT** (Security Server Caltech), construit à partir de sa maquette de connexion.

---

## 🔗 Liens

- [[vue]] — le sommaire du vault
- [[00 CSS]] — le CSS lui-même *(lien valable dans brain_bean)*

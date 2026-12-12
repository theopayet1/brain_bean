---
tags:
  - projet/vue
  - type/guide
  - techno/scss
  - sujet/design-system
  - sujet/architecture
  - statut/a-jour
aliases:
  - "@use et @forward"
  - Partials Sass
  - _tools.scss
cree: 2026-12-11
maj: 2026-12-11
---

# Organiser les fichiers SCSS — `@use`, `@forward` et le fichier `_tools`

> [!abstract] En une phrase
> Les outils (tokens, mixins, points de rupture) sont des **partials** qui ne génèrent aucun CSS, rassemblés par `_tools.scss`. Le style global, lui, est dans `main.scss`, importé **une seule fois**. Lire [[03 Fonctions et mixins SCSS]] avant.

---

## 🧩 Deux sortes de fichiers

| Fichier | Génère du CSS ? | Importé par | Combien de fois |
|---|---|---|---|
| `_tokens.scss`, `_mixins.scss`, `_breakpoints.scss` | **Non** | `_tools.scss` | — |
| `_tools.scss` | **Non** | Chaque composant | Autant qu'on veut, ça ne coûte rien |
| `main.scss` | **Oui** (`:root`, reset, `body`) | `main.ts` | **Une** fois |

```mermaid
flowchart TD
    T["_tokens.scss"] --> TO["_tools.scss : @forward"]
    B["_breakpoints.scss"] --> TO
    M["_mixins.scss"] --> TO
    TO --> C["Chaque composant : @use 'tools' as *"]
    T --> MA["main.scss : :root + reset"]
    MA --> MT["main.ts : import './assets/styles/main.scss'"]
```

> [!info] Partial
> Un fichier qui commence par `_` est un **partial** : il est fait pour être importé, jamais compilé seul. On l'importe **sans** le `_` : `@use 'tokens'`.

---

## 🔁 `@use` et `@forward`

```scss
// _tools.scss : ne fait que transmettre
@forward 'tokens';
@forward 'breakpoints';
@forward 'mixins';
```

```scss
// Dans un composant
@use '@/assets/styles/tools' as *;
```

| Règle | Rôle |
|---|---|
| `@use 'tokens'` | Importe un fichier. Ses membres s'utilisent avec un préfixe : `tokens.$colors` |
| `@use '…' as *` | Sans préfixe : `color('primary')` au lieu de `tools.color('primary')` |
| `@forward 'tokens'` | **Transmet** les membres d'un fichier à celui qui importe `_tools`. C'est un « tout-en-un » |
| `@/assets/…` | L'alias `@` de Vite fonctionne aussi dans le SCSS |

> [!warning] Pas de `@import`
> `@import` est l'ancienne syntaxe, **dépréciée** par Sass. Elle mettait tout dans un espace global et dupliquait le CSS à chaque import. On utilise `@use` / `@forward`.

> [!tip] Vérifier qu'il n'y a pas de doublon
> Après `npm run build`, chercher `:root` dans `dist/assets/*.css` : il ne doit apparaître **qu'une fois**. S'il apparaît dans le fichier d'un écran, un partial génère du CSS qu'il ne devrait pas.

---

## 🧱 Le style global : le minimum

```scss
// main.scss
*, *::before, *::after { box-sizing: border-box; }

body {
  margin: 0;
  font-family: var(--font-family);
  color: var(--color-text);
}
```

> [!failure] À éviter
> Régler un problème **d'un seul composant** dans `main.scss` (par exemple remettre à zéro toutes les marges de `p`, `h1`…). Ça touche toutes les pages, présentes et futures. Le problème se règle dans le composant (voir [[06 Pièges CSS fréquents]]).

---

## 🔗 Liens

- [[05 Les icônes SVG]] — la suite
- [[02 Créer et lancer un projet Vue]] — retirer `main.css` du modèle de départ

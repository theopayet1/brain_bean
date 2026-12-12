---
tags:
  - projet/vue
  - type/setup
  - techno/vue
  - techno/vite
  - sujet/build
  - statut/a-jour
aliases:
  - npm create vue
  - main.ts Vue
cree: 2026-12-10
maj: 2026-12-11
---

# Créer et lancer un projet Vue

> [!abstract] En une phrase
> `npm create vue` génère le projet, `main.ts` le démarre, et trois commandes suffisent au quotidien. Lire [[01 Vue pour un dev Angular]] avant.

---

## 🧩 Créer le projet

```bash
npm create vue@latest
```

L'assistant pose des questions. Pour un projet sérieux, on répond **oui** à : **TypeScript**, **Vue Router**, **Vitest**, **ESLint**. Le reste peut s'ajouter plus tard.

> [!warning] Le modèle de départ n'est pas une architecture
> Le projet généré contient `views/`, `components/HelloWorld.vue` et une page `About`. **Ce sont des exemples** : on les supprime et on range à sa façon ([[02 Ranger par fonctionnalité]]).

---

## 🧹 Nettoyer le modèle de départ

Le modèle laisse des restes qui s'affichent **sur toutes les pages** tant qu'on ne les retire pas.

| Reste du modèle | Ce qu'on voit | Quoi faire |
|---|---|---|
| `App.vue` avec logo, `HelloWorld` et `<nav>` | « You did it! » au-dessus de chaque page | Ne garder que `<RouterView />` : chaque vue gère sa mise en page |
| `components/HelloWorld.vue`, `TheWelcome.vue`, `WelcomeItem.vue`, `icons/` | — | Supprimer |
| `assets/main.css` et `base.css` | `#app` limité à 1280 px, avec `padding: 2rem`, coupé en 2 colonnes dès 1024 px | Remplacer par son propre style global en SCSS ([[04 Organiser les fichiers SCSS]]) |

```vue
<!-- App.vue après nettoyage -->
<script setup lang="ts">
import { RouterView } from 'vue-router'
</script>

<template>
  <RouterView />
</template>
```

> [!info] `App.vue`, c'est ton `app.component.html`
> Il s'affiche sur **toutes** les pages. Ce qui est en dehors de `<RouterView />` apparaît partout.

> [!info] `<div id="app">`
> C'est la `div` de `index.html` où Vue monte l'app (`app.mount('#app')`). On ne la supprime pas, mais on retire le style qui la vise.

---

## 🚀 Le démarrage : `main.ts`

C'est l'équivalent du `bootstrap` de l'`AppModule`.

```ts
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

const app = createApp(App)
app.use(router)
app.mount('#app')
```

| Code | Pourquoi |
|---|---|
| `createApp(App)` | Crée l'application avec `App.vue` comme composant racine |
| `app.use(router)` | Branche un **plugin** (le router, Pinia…). C'est ce qui remplace les `imports: []` d'`AppModule` |
| `app.mount('#app')` | Affiche l'app dans la `<div id="app">` de `index.html` |

> [!tip] Le gestionnaire d'erreurs global
> `app.config.errorHandler = (err) => { … }` attrape les erreurs non gérées des composants, comme l'`ErrorHandler` d'Angular.

---

## ⌨️ Les commandes

| Commande | Rôle | Équivalent Angular |
|---|---|---|
| `npm run dev` | Lance le site en local, rechargé à chaque enregistrement | `ng serve` |
| `npm run build` | Vérifie les types **puis** construit les fichiers à mettre en ligne | `ng build` |
| `npm run type-check` | Vérifie seulement les types | — |
| `npx vitest run` | Lance les tests unitaires | `ng test` |

---

## 🔗 Liens

- [[03 TypeScript dans Vue]] — pourquoi `npm run dev` ne vérifie pas les types
- [[00 Vite]] — l'outil derrière `dev` et `build` *(lien valable dans brain_bean)*

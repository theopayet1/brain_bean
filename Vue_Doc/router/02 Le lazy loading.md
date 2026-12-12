---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/vite
  - sujet/navigation
  - sujet/performance
  - statut/a-jour
aliases:
  - Lazy loading Vue
  - Code splitting
cree: 2026-12-10
maj: 2026-12-11
---

# Le lazy loading — charger un écran seulement quand on y va

> [!abstract] En une phrase
> Avec `component: () => import('./XxxView.vue')`, l'écran est mis dans un **fichier JS à part**, téléchargé seulement quand on visite la route. C'est le `loadChildren` d'Angular, mais **écran par écran**. Lire [[01 Déclarer les routes]] avant.

---

## 🧩 Les deux façons d'écrire une route

```ts
import HomeView from './HomeView.vue'                    // chargé tout de suite

const routes = [
  { path: '/', component: HomeView },                     // dans le fichier principal
  { path: '/users', component: () => import('./UsersView.vue') }, // 👈 à la demande
]
```

| Écriture | Quand le code est téléchargé |
|---|---|
| `import X from …` en haut + `component: X` | Au chargement du site, **même si on ne va jamais sur la page** |
| `component: () => import(…)` | La **première fois** qu'on va sur la route |

Au `npm run build`, Vite crée un fichier JS par route lazy : c'est le **code splitting**.

```mermaid
flowchart TD
    B["npm run build"] --> I["index.js : App, router, pages directes"]
    B --> U["UsersView-xxxx.js"]
    B --> S["SettingsView-xxxx.js"]
```

---

## 🔁 Pourquoi un seul router suffit

En Angular, on sépare souvent des parties de l'app en **modules** pour ne pas tout charger. En Vue, le lazy loading le fait **déjà par écran** : deux parties de l'app ne se chargent pas l'une l'autre. Pas besoin de deux routers pour une même SPA.

> [!warning] Une séparation de chargement, pas de sécurité
> Le fichier d'un écran lazy reste **téléchargeable par n'importe qui**. Le lazy loading accélère le site, il ne cache rien.

---

## ⚠️ Un seul import direct casse tout

Le lazy loading ne marche que si **personne** n'importe l'écran directement. Un `import HomeView from '…'` en haut du router, ou un import du même code dans `main.ts`, le remet dans le fichier principal : il est alors téléchargé **sur toutes les pages**.

| Symptôme | Cause | Solution |
|---|---|---|
| Au `build`, l'écran n'a pas son propre fichier `XxxView-….js` | `import XxxView from …` dans le router | `component: () => import('./XxxView.vue')` |
| Le code d'une partie privée est chargé sur une page publique | `main.ts` importe un module de cette partie au démarrage | Déplacer l'appel là où il sert (un guard, la vue) |

> [!tip] Vérifier
> Lancer `npm run build` et lire la liste des fichiers produits : chaque écran lazy doit avoir le sien. Chercher un mot du module privé dans `dist/assets/*.js` montre dans quel fichier il a atterri.

> [!example] Exemple réel
> Dans MUSC-FRONT, `HomeView` était importé directement dans le router : le client OIDC de l'admin partait aussi sur la page de connexion. Le passer en `() => import(…)` l'a sorti dans `HomeView-….js`.

---

## 🔗 Liens

- [[03 Les meta de route]] — la suite
- [[00 Performance web]] — les budgets de taille *(lien valable dans brain_bean)*

---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/typescript
  - sujet/navigation
  - sujet/performance
  - statut/a-jour
aliases:
  - Router Vue
  - Routes et guards Vue
cree: 2026-12-10
maj: 2026-12-10
---

# Vue Router — routes, chargement à la demande, guards

> [!abstract] En une phrase
> **Vue Router** associe une URL à un composant, charge chaque écran **seulement quand on y va**, et peut **bloquer** une route avec un guard. Lire [[01 Vue pour un dev Angular]] avant.

---

## 🧩 Un seul router, des routes par fonctionnalité

En Angular, `AppRoutingModule` fait `loadChildren` vers un `XxxRoutingModule`. En Vue, il n'y a **qu'un router** (`router/index.ts`), et chaque fonctionnalité peut exporter **son tableau de routes** dans un `routes.ts`.

```mermaid
flowchart TD
    M["main.ts : app.use(router)"] --> R["router/index.ts"]
    R --> A["feature-a/routes.ts"]
    R --> B["feature-b/routes.ts"]
    A --> V1["() => import('./PageView.vue')"]
```

```ts
// feature-a/routes.ts
import type { RouteRecordRaw } from 'vue-router'

export const featureARoutes: RouteRecordRaw[] = [
  {
    path: '/page',
    name: 'page',
    component: () => import('./page/PageView.vue'), // 👈 chargé à la demande
  },
]
```

```ts
// router/index.ts
import { createRouter, createWebHistory } from 'vue-router'
import { featureARoutes } from '@/feature-a/routes'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [...featureARoutes],
})

export default router
```

| Code | Pourquoi |
|---|---|
| `component: () => import(…)` | **Lazy loading** : Vite met l'écran dans un fichier JS à part, téléchargé seulement quand on visite la route. C'est le `loadChildren` d'Angular, mais **par écran** |
| `RouteRecordRaw[]` | Le type d'une route, pour garder TypeScript strict |
| `...featureARoutes` | Le router **assemble** les routes des fonctionnalités, sans connaître leur contenu |
| `createWebHistory` | De vraies URL (`/page`), pas des `#/page` |

> [!info] Pas besoin de deux routers
> Comme chaque écran est chargé à la demande, deux parties de l'app ne se chargent **pas** l'une l'autre. Un seul router suffit pour une SPA.

---

## 🔁 `meta` et guards

`meta` est l'équivalent de `data` dans une route Angular : des infos libres que le guard lit.

```ts
{ path: '/admin', component: () => import('./AdminView.vue'), meta: { requiresAdmin: true } }
```

Pour que TypeScript connaisse `requiresAdmin`, on **complète le type** `RouteMeta` de `vue-router` (la **module augmentation**) :

```ts
// router/meta.d.ts
import 'vue-router'

declare module 'vue-router' {
  interface RouteMeta {
    requiresAdmin?: boolean
  }
}
```

Le guard global, équivalent de `CanActivate` :

```ts
router.beforeEach(async (to) => {
  if (!to.meta.requiresAdmin) return true       // route libre
  if (await isAdmin()) return true               // autorisé
  return { name: 'access-denied' }               // redirection
})
```

| Retour du guard | Effet |
|---|---|
| `true` (ou rien) | La navigation continue |
| `false` | La navigation est annulée |
| `{ name: '…' }` ou `'/chemin'` | Redirection |

> [!warning] Le guard ne protège pas les données
> Un guard **cache un écran**, il ne sécurise rien : le code du front est lisible par tous. C'est **l'API** qui doit refuser une requête non autorisée.

> [!tip] Ne faire le travail que sur les routes qui en ont besoin
> Si une vérification coûte un appel réseau (restaurer une session, par exemple), la faire **dans le guard**, pour les routes avec le bon `meta`, pas dans `main.ts` pour toutes les pages.

---

## 🔗 Liens

- [[05 Organiser un projet Vue]] — où vit chaque `routes.ts`
- [[00 Vite]] — c'est Vite qui découpe les fichiers des routes lazy *(lien valable dans brain_bean)*

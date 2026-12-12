---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/typescript
  - sujet/navigation
  - statut/a-jour
aliases:
  - routes.ts
  - createRouter
  - Spread des routes
cree: 2026-12-10
maj: 2026-12-11
---

# Déclarer les routes — un router, des routes par fonctionnalité

> [!abstract] En une phrase
> Il n'y a **qu'un router** (`router/index.ts`), et chaque fonctionnalité exporte **son tableau de routes** dans un `routes.ts`. Le router les assemble avec `...` et ne connaît **aucun écran** lui-même. Lire [[00 Le router Vue]] avant.

---

## 🧩 Comparaison avec Angular

```mermaid
flowchart TD
    M["main.ts : app.use(router)"] --> R["router/index.ts : createRouter"]
    R --> A["admin/routes.ts"]
    R --> B["authentication/routes.ts"]
    A --> V["() => import('./home/HomeView.vue')"]
```

| Angular | Vue |
|---|---|
| `AppRoutingModule` | `router/index.ts` |
| `XxxRoutingModule` + `RouterModule.forChild` | `xxx/routes.ts` qui exporte un `RouteRecordRaw[]` |
| `imports: [XxxRoutingModule]` | `import { xxxRoutes }` puis `...xxxRoutes` |
| `<router-outlet>` | `<RouterView />` dans `App.vue` |
| `routerLink="/users"` | `<RouterLink to="/users">` |
| `this.router.navigate(['/users'])` | `router.push('/users')`, avec `const router = useRouter()` |

---

## 🔁 Le code

```ts
// authentication/routes.ts
import type { RouteRecordRaw } from 'vue-router'

export const authenticationRoutes: RouteRecordRaw[] = [
  {
    path: '/signin',
    name: 'signin',
    component: () => import('./signin/SignInView.vue'),
  },
]
```

```ts
// router/index.ts
import { createRouter, createWebHistory } from 'vue-router'
import { adminRoutes } from '@/admin/routes'
import { authenticationRoutes } from '@/authentication/routes'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [...adminRoutes, ...authenticationRoutes],
})

export default router
```

| Code | Pourquoi |
|---|---|
| `export const authenticationRoutes` | Le fichier de la fonctionnalité **donne** ses routes |
| `import { authenticationRoutes }` | Le router les **récupère**, comme n'importe quel import TypeScript |
| `RouteRecordRaw[]` | Le type d'une route : TypeScript vérifie chaque champ |
| `name: 'signin'` | Un nom stable : `router.push({ name: 'signin' })` ne casse pas si l'URL change |
| `createWebHistory` | De vraies URL (`/signin`), pas des `#/signin` |

> [!example] Exemple réel
> C'est le router du projet **MUSC-FRONT** (Security Server Caltech) : un rôle « admin » et un rôle « authentication », chacun avec son `routes.ts`.

---

## 🧺 Les trois points : le spread

`...` (le **spread**) n'est pas propre à Vue, c'est du JavaScript : il **vide le tableau** et pose ses éléments un par un à cet endroit.

```ts
const a = [1, 2]
const b = [0, ...a, 3]   // → [0, 1, 2, 3]
const c = [0, a, 3]      // → [0, [1, 2], 3]   le tableau entier devient UN élément
```

Le router reçoit donc une **liste plate de routes**, exactement comme si tout était écrit dans `index.ts`.

> [!example] Métaphore
> `authenticationRoutes`, c'est un **sac de billes**. `...` **vide le sac** dans la boîte du router. Sans `...`, on pose **le sac entier** dans la boîte, et le router ne sait pas quoi en faire.

| Symptôme | Cause | Solution |
|---|---|---|
| Erreur de type sur `routes`, la page ne s'affiche pas | `{ authenticationRoutes }` : un **objet** qui contient le tableau, pas une route | `...authenticationRoutes` |
| `[ authenticationRoutes ]` | Un tableau **dans** le tableau | `...` |

> [!tip] Ailleurs
> Le spread sert aussi à copier un objet en changeant un champ : `{ ...user, email: 'new@mail.com' }`.

---

## 🔗 Liens

- [[02 Le lazy loading]] — pourquoi `component: () => import(…)`
- [[02 Ranger par fonctionnalité]] — où vit chaque `routes.ts`

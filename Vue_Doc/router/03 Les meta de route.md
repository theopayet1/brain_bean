---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/typescript
  - sujet/navigation
  - statut/a-jour
aliases:
  - RouteMeta
  - meta Vue Router
cree: 2026-12-10
maj: 2026-12-10
---

# Les meta de route — attacher des infos à une route

> [!abstract] En une phrase
> `meta` est l'équivalent du `data` d'une route Angular : des infos libres (« il faut être admin », un titre…) que les guards lisent. On les **type** en complétant `RouteMeta`. Lire [[02 Le lazy loading]] avant.

---

## 🧩 Déclarer une meta

```ts
{
  path: '/admin',
  name: 'admin',
  component: () => import('./AdminView.vue'),
  meta: { requiresAdmin: true },          // 👈
}
```

Une route enfant **hérite** des `meta` de ses parents : `to.meta` contient tout.

---

## 🔁 Typer les meta : la module augmentation

Sans rien faire, TypeScript ne connaît pas `requiresAdmin` : une faute de frappe passerait inaperçue. On **complète** l'interface `RouteMeta` de `vue-router` : c'est la **module augmentation**.

```ts
// router/meta.d.ts
import 'vue-router'

declare module 'vue-router' {
  interface RouteMeta {
    requiresAdmin?: boolean
    title?: string
  }
}
```

| Code | Pourquoi |
|---|---|
| `import 'vue-router'` | Indique qu'on **complète** le module existant au lieu d'en créer un nouveau |
| `declare module 'vue-router'` | On ouvre le module pour y ajouter des types |
| `interface RouteMeta` | Les interfaces TypeScript **fusionnent** : nos champs s'ajoutent à ceux de Vue Router |
| `?` | Toutes les routes n'ont pas ces meta |

> [!tip] Le fichier doit être vu par TypeScript
> Il doit être couvert par l'`include` de `tsconfig.app.json`, en général `src/**/*`. Voir [[03 TypeScript dans Vue]].

---

## 🔗 Liens

- [[04 Les guards]] — qui lit ces meta
- [[01 Déclarer les routes]] — où les écrire

---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/angular
  - sujet/architecture
  - statut/a-jour
aliases:
  - Angular vers Vue
  - Correspondance Angular Vue
cree: 2026-12-10
maj: 2026-12-10
---

# Vue pour un dev Angular — la table de correspondance

> [!abstract] En une phrase
> Chaque brique d'Angular (avec `NgModule`) a son équivalent Vue, souvent **plus simple**. À lire avant les autres notes de [[vue]].

---

## 🧩 La grande différence

En Angular, on **déclare** tout : un module liste ses composants, ses services sont **injectés** par le framework. En Vue, on **importe** simplement ce dont on a besoin, comme dans du TypeScript normal.

> [!example] Métaphore
> Angular, c'est un chantier avec un **chef de chantier** (le module + l'injecteur) qui distribue les outils. Vue, c'est un atelier où **chacun prend l'outil sur l'étagère** (un `import`).

---

## 🔁 La table

| Angular (NgModule) | Vue 3 | Note |
|---|---|---|
| `AppModule` + `bootstrap` | `createApp(App).use(router).mount('#app')` dans `main.ts` | — |
| `FeatureModule` | **rien** : le dossier de la fonctionnalité suffit | [[05 Organiser un projet Vue]] |
| Composant (`.ts` + `.html` + `.scss`) | Un seul fichier `.vue` (**SFC**) | [[02 Les composants Vue]] |
| `@Input()` / `@Output()` | `defineProps` / `defineEmits` | [[02 Les composants Vue]] |
| Propriété de classe | `ref()` | [[02 Les composants Vue]] |
| Getter calculé | `computed()` | [[02 Les composants Vue]] |
| `ngOnInit` / `ngOnDestroy` | `onMounted` / `onUnmounted` | [[02 Les composants Vue]] |
| `*ngIf` / `*ngFor` | `v-if` / `v-for` | [[02 Les composants Vue]] |
| `[prop]` / `(event)` / `[(ngModel)]` | `:prop` / `@event` / `v-model` | [[02 Les composants Vue]] |
| Service `@Injectable` | **Composable** (`useXxx()`) ou simple module TS | [[03 Les composables]] |
| `AppRoutingModule` | `router/index.ts` | [[04 Vue Router]] |
| `XxxRoutingModule` | `routes.ts` dans le dossier de la fonctionnalité | [[04 Vue Router]] |
| `loadChildren` | `component: () => import('./XxxView.vue')` | [[04 Vue Router]] |
| `CanActivate` | `router.beforeEach` ou `beforeEnter` | [[04 Vue Router]] |
| `data` d'une route | `meta` d'une route | [[04 Vue Router]] |
| `<router-outlet>` | `<RouterView />` | [[04 Vue Router]] |
| `routerLink` | `<RouterLink to="…">` | [[04 Vue Router]] |

---

## ⚠️ Pièges quand on vient d'Angular

| Symptôme | Cause | Solution |
|---|---|---|
| On cherche où « déclarer » un composant | Réflexe `declarations: []` | On l'**importe** dans le composant qui l'utilise, c'est tout |
| On crée une classe pour un service | Réflexe `@Injectable` | Une **fonction** `useXxx()` ou un module avec des fonctions exportées |
| La valeur ne s'affiche pas à jour | Variable normale au lieu de `ref()` | Tout ce qui doit redessiner l'écran passe par `ref()` ou `computed()` |
| `count = 2` ne marche pas dans le script | Un `ref` se lit et s'écrit avec `.value` | `count.value = 2` (dans le template, pas de `.value`) |

---

## 🔗 Liens

- [[vue]] — le sommaire du vault
- [[02 Les composants Vue]] — la suite logique

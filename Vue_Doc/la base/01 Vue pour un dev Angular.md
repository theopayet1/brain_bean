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
> Chaque brique d'Angular (version avec `NgModule`) a son équivalent Vue, presque toujours **plus simple**. C'est la note à lire en premier.

---

## 🧩 La grande différence

En Angular, on **déclare** tout : un module liste ses composants, et le framework **injecte** les services dans les constructeurs. En Vue, on **importe** ce dont on a besoin, comme dans du TypeScript normal. Il n'y a ni module, ni injecteur, ni décorateur.

> [!example] Métaphore
> Angular, c'est un chantier avec un **chef de chantier** (le module et l'injecteur) qui distribue les outils. Vue, c'est un atelier où **chacun prend l'outil sur l'étagère** avec un `import`.

---

## 🔁 La table

| Angular (NgModule) | Vue 3 | À lire |
|---|---|---|
| `AppModule` + `bootstrap` | `createApp(App).use(router).mount('#app')` | [[02 Créer et lancer un projet Vue]] |
| `FeatureModule` | **Rien** : le dossier de la fonctionnalité suffit | [[02 Ranger par fonctionnalité]] |
| Composant (`.ts` + `.html` + `.scss`) | Un seul fichier `.vue` | [[01 Le fichier vue (SFC)]] |
| Propriété de classe affichée | `ref()` | [[02 La réactivité (ref et computed)]] |
| Getter calculé | `computed()` | [[02 La réactivité (ref et computed)]] |
| `*ngIf`, `*ngFor`, `[prop]`, `(event)` | `v-if`, `v-for`, `:prop`, `@event` | [[03 Le template]] |
| `@Input()` / `@Output()` | `defineProps` / `defineEmits` | [[04 Props et emits]] |
| `ngOnInit` / `ngOnDestroy` | `onMounted` / `onUnmounted` | [[05 Le cycle de vie d'un composant]] |
| Service `@Injectable` | **Composable** `useXxx()` ou simple module TS | [[01 Les composables]] |
| Service `providedIn: 'root'` | Variable au niveau d'un module, ou Pinia | [[02 Partager un état]] |
| `AppRoutingModule` / `XxxRoutingModule` | `router/index.ts` / `routes.ts` de la fonctionnalité | [[01 Déclarer les routes]] |
| `loadChildren` | `component: () => import('./XxxView.vue')` | [[02 Le lazy loading]] |
| `data` d'une route | `meta` d'une route | [[03 Les meta de route]] |
| `CanActivate` | `router.beforeEach` | [[04 Les guards]] |

---

## ⚠️ Les réflexes Angular qui piègent

| Symptôme | Cause | Solution |
|---|---|---|
| On cherche où « déclarer » un composant | Réflexe `declarations: []` | On l'**importe** dans le composant qui l'utilise, c'est tout |
| On écrit une classe pour un service | Réflexe `@Injectable` | Une **fonction** `useXxx()` ou des fonctions exportées |
| L'écran ne se met pas à jour | Variable normale au lieu de `ref()` | Ce qui doit redessiner l'écran passe par `ref()` ou `computed()` |
| `count = 2` ne fait rien dans le script | Un `ref` se lit et s'écrit avec `.value` | `count.value = 2` (sans `.value` dans le template) |

---

## 🔗 Liens

- [[00 La base de Vue]] — le sommaire de la section
- [[02 Créer et lancer un projet Vue]] — la suite

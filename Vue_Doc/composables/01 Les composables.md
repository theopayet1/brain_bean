---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - sujet/architecture
  - sujet/injection-de-dependances
  - statut/a-jour
aliases:
  - Composable
  - useXxx
  - Services en Vue
cree: 2026-12-10
maj: 2026-12-10
---

# Les composables — ce qui remplace les services

> [!abstract] En une phrase
> Un **composable** est une simple fonction `useXxx()` qui regroupe des `ref`, des `computed` et des fonctions, pour les réutiliser dans plusieurs composants. Lire [[02 La réactivité (ref et computed)]] avant.

---

## 🧩 L'idée

En Angular, un service est une classe `@Injectable` que le framework **injecte** dans le constructeur. En Vue, on écrit une **fonction** et on l'**importe** là où on en a besoin. Une fonction dont le nom commence par `use` et qui contient de la réactivité, c'est un **composable**.

```ts
// useCounter.ts
import { ref, computed } from 'vue'

export function useCounter(start = 0) {
  const count = ref(start)
  const double = computed(() => count.value * 2)

  function increment() {
    count.value++
  }

  return { count, double, increment }
}
```

```vue
<script setup lang="ts">
import { useCounter } from './useCounter'

const { count, increment } = useCounter(10)
</script>
```

| Code | Pourquoi |
|---|---|
| `export function useCounter` | Le préfixe `use` est la **convention** : on voit tout de suite que c'est un composable |
| `const count = ref(start)` **dans** la fonction | Chaque composant qui appelle `useCounter()` reçoit **son propre** compteur |
| `return { … }` | On choisit ce qu'on expose, comme les membres publics d'un service |

---

## 🔁 Composable ou simple module ?

| Le code… | On écrit | Exemple |
|---|---|---|
| contient des `ref`, `computed`, `onMounted` | Un **composable** `useXxx()` | `useForm()`, `useUsers()` |
| ne fait que des appels ou des calculs, sans état | Un **module TS** avec des fonctions exportées | `usersApi.ts` avec `fetchUsers()` |

> [!info] Et l'injection de dépendances ?
> Il n'y en a pas besoin : l'`import` **est** la dépendance. Pour remplacer une fonction dans un test, Vitest sait **simuler un module** avec `vi.mock('./usersApi')`.

---

## 🔗 Liens

- [[02 Partager un état]] — quand plusieurs composants doivent voir **la même** donnée
- [[01 Vue pour un dev Angular]] — la table de correspondance

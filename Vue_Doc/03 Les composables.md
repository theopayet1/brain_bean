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
  - Services en Vue
cree: 2026-12-10
maj: 2026-12-10
---

# Les composables — ce qui remplace les services

> [!abstract] En une phrase
> En Vue, la logique partagée est une **simple fonction** `useXxx()` : pas de classe, pas d'injection. Lire [[02 Les composants Vue]] avant.

---

## 🧩 L'idée

En Angular, un service est une classe `@Injectable` que le framework **injecte** dans le constructeur. En Vue, on écrit une **fonction** qui utilise `ref`/`computed`, et on l'**importe** là où on en a besoin. Une fonction qui commence par `use` et contient de la réactivité, c'est un **composable**.

```ts
// useCounter.ts
import { ref, computed } from 'vue'

export function useCounter(start = 0) {
  const count = ref(start)
  const double = computed(() => count.value * 2)
  function increment() { count.value++ }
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
| `const count = ref(start)` **dans** la fonction | Chaque composant qui appelle `useCounter()` a **son propre** compteur |
| `return { … }` | On choisit ce qu'on expose, comme les membres publics d'un service |

---

## 🔁 Partagé ou pas ?

| Besoin | En Angular | En Vue |
|---|---|---|
| Un état **par composant** | Service dans `providers` du composant | `ref` créé **dans** la fonction `useXxx()` |
| Un état **partagé par toute l'app** (singleton) | Service `providedIn: 'root'` | `ref` créé **hors** de la fonction, au niveau du module |
| Juste des fonctions sans état (appel HTTP, calcul) | Service | Un **module TS** avec des fonctions exportées, pas besoin de `use` |

> [!example] Singleton
> Un module ES n'est exécuté **qu'une fois**. Une variable déclarée en haut du fichier est donc **la même pour tous** ceux qui l'importent : c'est ton `providedIn: 'root'`.

> [!tip] Pour un état global gros et partagé partout
> L'outil officiel est **Pinia** (le *store* de Vue). Pour un petit état, un module suffit.

---

## 🔗 Liens

- [[01 Vue pour un dev Angular]] — la table de correspondance
- [[04 Vue Router]] — un guard utilise souvent un composable ou un module partagé

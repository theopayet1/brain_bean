---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - sujet/ui
  - statut/a-jour
aliases:
  - ref et computed
  - Réactivité Vue
cree: 2026-12-10
maj: 2026-12-10
---

# La réactivité — ref et computed

> [!abstract] En une phrase
> Une donnée créée avec `ref()` **redessine l'écran toute seule** quand elle change, et `computed()` en déduit d'autres valeurs. Lire [[01 Le fichier vue (SFC)]] avant.

---

## 🧩 `ref` : une donnée qui prévient l'écran

Une variable normale change sans que Vue le sache. Avec `ref()`, Vue **surveille** la valeur et met à jour l'affichage dès qu'elle change : c'est la **réactivité**.

```ts
import { ref } from 'vue'

const name = ref('')            // Ref<string>
const users = ref<User[]>([])   // type donné explicitement

name.value = 'Alice'            // 👈 .value dans le script
```

```vue
<template>
  <p>{{ name }}</p>             <!-- 👈 pas de .value dans le template -->
</template>
```

| Code | Pourquoi |
|---|---|
| `ref('')` | Le type (`string`) est déduit de la valeur de départ |
| `ref<User[]>([])` | Pour un tableau vide ou `null`, on donne le type, sinon TypeScript ne le devine pas |
| `.value` | Un `ref` est une **boîte** : la valeur est dedans. Le template ouvre la boîte tout seul |

> [!example] Métaphore
> Un `ref`, c'est une **boîte avec une sonnette**. Quand on change ce qu'il y a dedans, la sonnette prévient tous ceux qui l'affichent.

---

## 🔁 `computed` : une valeur déduite

```ts
import { ref, computed } from 'vue'

const users = ref<User[]>([])
const adminCount = computed(() => users.value.filter((u) => u.isAdmin).length)
```

`computed` **recalcule seulement quand `users` change**, et garde le résultat en mémoire entre-temps. C'est l'équivalent d'un getter Angular, mais sans recalcul à chaque détection de changements.

> [!tip] `computed` plutôt qu'une fonction dans le template
> `{{ adminCount }}` est calculé une fois. `{{ countAdmins() }}` est rappelé à **chaque** rendu.

---

## ⚠️ Erreurs fréquentes

| Symptôme | Cause | Solution |
|---|---|---|
| L'écran ne bouge pas | Variable normale (`let x = 0`) | `const x = ref(0)` |
| `x = 5` : erreur « assignment to constant » | On remplace la boîte au lieu de son contenu | `x.value = 5` |
| `[object Object]` ou `.value` affiché dans le template | `.value` écrit dans le template | Le retirer, le template ouvre la boîte tout seul |
| Un `computed` ne se met pas à jour | Il lit une variable normale, pas un `ref` | Mettre la source dans un `ref` |

---

## 🔗 Liens

- [[03 Le template]] — afficher ces données
- [[01 Les composables]] — réutiliser des `ref` entre composants

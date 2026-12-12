---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/typescript
  - sujet/ui
  - statut/a-jour
aliases:
  - defineProps
  - defineEmits
cree: 2026-12-10
maj: 2026-12-10
---

# Props et emits — ce qui entre et ce qui sort d'un composant

> [!abstract] En une phrase
> Les **props** sont les données que le parent donne à l'enfant (`@Input()`), les **emits** les événements que l'enfant renvoie au parent (`@Output()`). Lire [[03 Le template]] avant.

---

## 🧩 Côté enfant

```vue
<!-- UserRow.vue -->
<script setup lang="ts">
const props = defineProps<{
  email: string
  isAdmin?: boolean            // 👈 le ? rend la prop facultative
}>()

const emit = defineEmits<{
  remove: [email: string]      // 👈 nom de l'événement : [ses paramètres]
}>()
</script>

<template>
  <span>{{ props.email }}</span>
  <button type="button" @click="emit('remove', props.email)">Remove</button>
</template>
```

| Code | Pourquoi |
|---|---|
| `defineProps<{…}>()` | Déclare les entrées **avec leur type**. Pas d'import : Vue le fournit dans `<script setup>` |
| `isAdmin?: boolean` | Facultative. Un `boolean` absent vaut `false` |
| `defineEmits<{ remove: [email: string] }>()` | Déclare l'événement `remove` et le type de ce qu'il transporte |
| `emit('remove', …)` | Envoie l'événement au parent, comme `this.remove.emit(…)` |

---

## 🔁 Côté parent

```vue
<UserRow
  v-for="user in users"
  :key="user.email"
  :email="user.email"
  :is-admin="user.isAdmin"
  @remove="removeUser"
/>
```

| Code | Pourquoi |
|---|---|
| `:email="user.email"` | `:` lie une **expression**. Sans `:`, on passe le texte `"user.email"` |
| `:is-admin` | Dans le template, on écrit les props en **kebab-case**. Vue fait le lien avec `isAdmin` |
| `@remove="removeUser"` | `removeUser(email)` reçoit le paramètre de l'événement |

---

## ⚠️ La règle d'or : le flux descend

> [!failure] Ne jamais modifier une prop
> `props.email = '…'` déclenche un avertissement : la donnée appartient au **parent**. L'enfant **demande** le changement avec un `emit`, et le parent modifie sa donnée.

```mermaid
flowchart TD
    P["Parent : possède la donnée"] -->|"props"| E["Enfant : affiche"]
    E -->|"emit"| P
```

---

## 🔗 Liens

- [[05 Le cycle de vie d'un composant]] — quand le composant apparaît et disparaît
- [[01 Le fichier vue (SFC)]] — où vivent `defineProps` et `defineEmits`

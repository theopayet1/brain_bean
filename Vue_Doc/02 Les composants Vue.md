---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/typescript
  - sujet/ui
  - statut/a-jour
aliases:
  - SFC
  - Single File Component
cree: 2026-12-10
maj: 2026-12-10
---

# Les composants Vue — un écran dans un seul fichier

> [!abstract] En une phrase
> Un composant Vue tient dans **un seul fichier `.vue`** : le code, le HTML et le style. Lire [[01 Vue pour un dev Angular]] avant.

---

## 🧩 Les trois blocs

En Angular, un composant c'est 3 fichiers (`.ts`, `.html`, `.scss`). En Vue, ce sont **3 blocs dans le même fichier** : c'est un **SFC** (*Single File Component*).

```vue
<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'

const props = defineProps<{ title: string }>()      // 👈 = @Input()
const emit = defineEmits<{ saved: [id: number] }>() // 👈 = @Output()

const count = ref(0)                                 // une donnée qui redessine l'écran
const isEven = computed(() => count.value % 2 === 0) // recalculé tout seul

onMounted(() => {
  // = ngOnInit : le composant est affiché
})

function increment() {
  count.value++                                       // .value dans le script
  emit('saved', count.value)
}
</script>

<template>
  <h1>{{ props.title }}</h1>
  <p v-if="isEven">Even</p>
  <button type="button" @click="increment">{{ count }}</button>
</template>

<style scoped lang="scss">
h1 { color: var(--color-primary); }
</style>
```

| Code | Pourquoi |
|---|---|
| `<script setup>` | La forme moderne : tout ce qui est déclaré ici est **directement utilisable** dans le template, sans `return` ni classe |
| `defineProps<{…}>()` | Les entrées du composant, **typées** en TypeScript. Pas besoin d'import, Vue le fournit |
| `defineEmits<{…}>()` | Les événements que le composant envoie au parent |
| `ref(0)` | Une **donnée réactive** : quand elle change, l'écran se redessine. C'est la **réactivité** |
| `computed(() => …)` | Une valeur **déduite** d'autres, recalculée seulement quand elles changent |
| `onMounted` | Le moment où le composant apparaît à l'écran (≈ `ngOnInit`) |
| `<style scoped>` | Le style ne s'applique **qu'à ce composant**, comme l'encapsulation par défaut d'Angular |

---

## 🔁 Le template

| Angular | Vue | Rôle |
|---|---|---|
| `{{ value }}` | `{{ value }}` | Afficher |
| `[disabled]="x"` | `:disabled="x"` | Lier un attribut |
| `(click)="f()"` | `@click="f"` | Écouter un événement |
| `[(ngModel)]="name"` | `v-model="name"` | Lier un champ dans les deux sens |
| `*ngIf="x"` | `v-if="x"` / `v-else` | Afficher ou non |
| `*ngFor="let u of users"` | `v-for="u in users" :key="u.id"` | Répéter. Le `:key` est **obligatoire** |

> [!warning] `v-html`
> `v-html` injecte du HTML brut. **Jamais** avec une donnée qui vient d'un utilisateur : c'est une faille **XSS**. Utilise `{{ }}`, qui échappe le texte.

---

## 🔗 Liens

- [[03 Les composables]] — sortir la logique du composant
- [[05 Organiser un projet Vue]] — où ranger le fichier `.vue`

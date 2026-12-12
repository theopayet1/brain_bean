---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/scss
  - sujet/ui
  - statut/a-jour
aliases:
  - SFC
  - Single File Component
  - Fichier .vue
cree: 2026-12-10
maj: 2026-12-11
---

# Le fichier vue (SFC) — un composant dans un seul fichier

> [!abstract] En une phrase
> En Angular, un composant c'est 3 fichiers. En Vue, ce sont **3 blocs dans un seul fichier `.vue`** : c'est un **SFC** (*Single File Component*). Lire [[01 Vue pour un dev Angular]] avant.

---

## 🧩 Les trois blocs

```vue
<script setup lang="ts">
import { ref } from 'vue'
import BaseButton from '@/components/BaseButton.vue'

const count = ref(0)
</script>

<template>
  <p>{{ count }}</p>
  <BaseButton @click="count++">Add</BaseButton>
</template>

<style scoped lang="scss">
p {
  color: var(--color-primary);
}
</style>
```

| Bloc | Rôle | Équivalent Angular |
|---|---|---|
| `<script setup lang="ts">` | Le code du composant | La classe dans `xxx.component.ts` |
| `<template>` | Le HTML | `xxx.component.html` |
| `<style scoped lang="scss">` | Le style | `xxx.component.scss` |

---

## 🔁 Pourquoi `<script setup>`

C'est la forme moderne et recommandée. **Tout ce qui est déclaré dedans est directement utilisable dans le template** : variables, fonctions, composants importés. Pas de classe, pas de `return`, pas de `declarations`.

> [!info] Importer un composant suffit
> `import BaseButton from …` puis `<BaseButton>` dans le template : c'est tout. Pas de module où le déclarer.

> [!note] L'autre forme
> On croise encore l'**Options API** (`export default { data() {…}, methods: {…} }`) dans du vieux code. On ne l'utilise plus pour un nouveau composant.

---

## 🎨 `scoped`

`scoped` limite le style **à ce composant**, comme l'encapsulation par défaut d'Angular. Sans `scoped`, le style devient **global** et peut casser d'autres écrans.

> [!info] Une exception : la racine d'un enfant
> Le style `scoped` d'un parent atteint aussi l'**élément racine** de ses composants enfants. C'est voulu : le parent peut placer l'enfant (`grid-area`, marge) sans entrer dans ses détails. Voir [[07 Les composants de base]].

> [!success] À faire
> Passer par les **outils SCSS du design system** (`color('primary')`, `space(4)`) plutôt que des couleurs ou des tailles en dur. Voir [[00 SCSS dans Vue]].

---

## 📄 Le style dans un fichier à part ?

C'est permis, avec l'attribut `src` :

```vue
<style scoped lang="scss" src="./SignInFormPanel.scss"></style>
```

| Style dans le `.vue` | Fichier `.scss` séparé |
|---|---|
| La forme par défaut de Vue : template et classes dans le même fichier | Proche d'Angular, `.vue` plus court |
| — | Risque d'oublier `scoped` : le style devient global |

> [!tip] Un style trop long, c'est souvent un composant trop gros
> Avant de sortir le SCSS dans un autre fichier, **découper en composants** ([[07 Les composants de base]]) : chacun garde un petit bloc de style.

---

## 🔗 Liens

- [[02 La réactivité (ref et computed)]] — ce qui se passe dans le `<script setup>`
- [[03 Le template]] — ce qui se passe dans le `<template>`

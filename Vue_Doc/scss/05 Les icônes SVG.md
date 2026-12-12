---
tags:
  - projet/vue
  - type/guide
  - techno/vue
  - techno/html
  - sujet/design-system
  - sujet/accessibilite
  - statut/a-jour
aliases:
  - BaseIcon
  - currentColor
  - SVG path
cree: 2026-12-11
maj: 2026-12-11
---

# Les icônes SVG — un composant par icône

> [!abstract] En une phrase
> Une icône n'est **jamais** un `<svg>` collé dans un écran : c'est un composant `IconXxx.vue` qui ne contient que ses formes, dans un cadre commun `BaseIcon`. Elle prend sa **taille** du `font-size` et sa **couleur** du `color`. Lire [[04 Organiser les fichiers SCSS]] avant.

---

## 🧩 Le cadre commun : `BaseIcon.vue`

```vue
<script setup lang="ts">
withDefaults(defineProps<{ viewBox?: string; strokeWidth?: number }>(), {
  viewBox: '0 0 24 24',
  strokeWidth: 1.75,
})
</script>

<template>
  <svg
    class="base-icon"
    :viewBox="viewBox"
    :stroke-width="strokeWidth"
    fill="none"
    stroke="currentColor"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
  >
    <slot />
  </svg>
</template>

<style scoped lang="scss">
.base-icon {
  height: 1em;
  flex-shrink: 0;
}
</style>
```

| Code | Pourquoi |
|---|---|
| `stroke="currentColor"` | Le trait prend la couleur **du texte autour** : la même icône marche sur fond sombre et sur fond clair |
| `height: 1em` | L'icône fait la taille du texte : on la règle avec `font-size` |
| Pas de `width` | La largeur suit le rapport du `viewBox` : une icône non carrée (un logo 20 × 12) n'a besoin d'aucune règle |
| `aria-hidden="true"` | Décorative : le lecteur d'écran l'ignore. Le sens est porté par le `<label>` ou l'`aria-label` |
| `<slot />` | Chaque icône y met ses formes ([[06 Les slots]]) |

Une icône devient alors :

```vue
<!-- icons/IconLock.vue -->
<script setup lang="ts">
import BaseIcon from '../BaseIcon.vue'
</script>

<template>
  <BaseIcon>
    <rect x="5" y="11" width="14" height="10" rx="2" />
    <path d="M8 11V8a4 4 0 0 1 8 0v3" />
  </BaseIcon>
</template>
```

---

## 🔍 Lire un SVG

Le `viewBox="0 0 24 24"` est une **grille** de 24 × 24, mise à l'échelle de la taille réelle.

```
      ╭───╮      ← <path> : l'anse du cadenas
      │   │
    ┌───────┐    ← <rect> : le corps
    └───────┘
```

| Ordre du `path` | Sens |
|---|---|
| `M8 11` | **M**ove : pose le crayon en (8, 11) |
| `V8` | Trait **V**ertical jusqu'à y = 8 |
| `a4 4 0 0 1 8 0` | **A**rc de rayon 4, qui finit 8 plus à droite : le haut de l'anse |
| `v3` | Redescend de 3 |

Majuscule = position **absolue** dans la grille ; minuscule = **relative** à la position du crayon.

> [!tip] Ne pas dessiner à la main
> On copie les formes d'une bibliothèque d'icônes libre (Lucide, Tabler) dans un `IconXxx.vue`.

---

## ✅ Utilisation

```vue
<IconLock class="field__icon" />
```

```scss
.field__icon {
  color: color('text-muted');   // la couleur
  font-size: font-size('md');   // la taille, si elle diffère du texte autour
}
```

> [!failure] À éviter
> - Un `<svg>` brut dans un écran : son style est recopié à chaque fois.
> - Une icône **seule** dans un bouton sans `aria-label` : le lecteur d'écran annonce « bouton », sans dire lequel. D'où `BaseIconButton` et sa prop `label` obligatoire ([[07 Les composants de base]]).

---

## 🔗 Liens

- [[06 Pièges CSS fréquents]] — la suite
- [[00 HTML et accessibilité]] — `aria-hidden`, `aria-label` *(lien valable dans brain_bean)*

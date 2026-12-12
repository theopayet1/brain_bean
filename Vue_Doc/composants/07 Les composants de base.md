---
tags:
  - projet/vue
  - type/guide
  - techno/vue
  - techno/typescript
  - sujet/ui
  - sujet/design-system
  - statut/a-jour
aliases:
  - BaseField
  - inheritAttrs
  - defineModel
  - Attributs transmis
cree: 2026-12-11
maj: 2026-12-11
---

# Les composants de base — écrire un champ ou un bouton une seule fois

> [!abstract] En une phrase
> Dès qu'une brique d'interface sert deux fois (un champ, un bouton, une alerte), elle devient un composant `BaseXxx.vue` avec **son propre style**. L'écran ne fait plus qu'**assembler**. Lire [[04 Props et emits]] et [[06 Les slots]] avant.

---

## 🧩 Pourquoi

Sans composants de base, chaque écran recopie le même HTML et les mêmes 40 lignes de SCSS pour un champ. Avec eux :

| Avant | Après |
|---|---|
| Label, input, aide et leur style recopiés à chaque formulaire | `<BaseField id="email" label="Email address" … />` |
| Un écran de connexion de 185 lignes | 125 lignes, et le style du champ resservira à tout l'admin |
| Une correction d'accessibilité à faire partout | Une correction, dans un seul fichier |

> [!example] Exemple réel
> Dans MUSC-FRONT, le formulaire de connexion a donné `BaseField`, `BaseButton`, `BaseIconButton`, `BaseCheckbox` et `BaseAlert`, rangés dans `src/components/`.

---

## 🔁 Le champ : `BaseField.vue`

```vue
<script setup lang="ts">
import { computed } from 'vue'

defineOptions({ inheritAttrs: false })                          // 👈 1

const props = defineProps<{ id: string; label: string; hint?: string; invalid?: boolean }>()
const model = defineModel<string>({ default: '' })              // 👈 2

const hintId = computed(() => (props.hint ? `${props.id}-hint` : undefined))
</script>

<template>
  <div class="base-field">
    <label :for="id">{{ label }}</label>
    <div class="base-field__control">
      <slot name="icon" />
      <input
        :id="id"
        v-model="model"
        :aria-invalid="invalid ? 'true' : undefined"
        :aria-describedby="hintId"
        v-bind="$attrs"                                          <!-- 👈 3 -->
      />
      <slot name="trailing" />
    </div>
    <p v-if="hint" :id="hintId">{{ hint }}</p>
  </div>
</template>
```

Utilisation :

```vue
<BaseField
  id="email" label="Email address" hint="Use your work email address."
  type="email" name="email" autocomplete="username" required
>
  <template #icon><IconMail /></template>
</BaseField>
```

| Code | Pourquoi |
|---|---|
| ① `inheritAttrs: false` | Par défaut, Vue pose les attributs non déclarés (`type`, `name`, `required`…) sur l'élément **racine**, ici la `<div>`. On coupe ce comportement… |
| ③ `v-bind="$attrs"` | … pour les poser sur le vrai `<input>`. Le composant n'a pas besoin de déclarer chaque attribut HTML en prop |
| ② `defineModel<string>()` | Rend `v-model` utilisable sur le composant : `<BaseField v-model="email" />`. Ça remplace la paire prop `modelValue` + emit `update:modelValue` |
| `hintId` + `aria-describedby` | Le lecteur d'écran lit l'aide quand on entre dans le champ (voir [[03 Le template]]) |
| `aria-invalid` | Le lecteur d'écran annonce que le champ est en erreur |

---

## 🧷 Les attributs transmis à la racine

Un composant qui a **un seul élément racine** reçoit sur cette racine tout attribut non déclaré : `class`, `style`, `id`, `@click`… On parle d'**attributs transmis** (*fallthrough attributes*).

```vue
<!-- Le parent -->
<SignInBrandPanel class="brand-panel" />

<!-- SignInBrandPanel.vue : la classe arrive sur <section> -->
<template>
  <section> … </section>
</template>
```

> [!warning] Le piège de la racine nue
> Si la racine est un simple `<p>`, la classe (et le fond qu'elle porte) se pose sur le `<p>`, mais la **marge par défaut** du `<p>` reste à l'extérieur du fond : une bande blanche apparaît. Donner au composant une vraie racine (`<section>`, `<div>`) règle le problème **dans le composant**, sans toucher au style global.

---

## 🧰 La boîte à outils

| Composant | Ce qu'il porte | Points clés |
|---|---|---|
| `BaseField` | Label, champ, aide, état invalide | `inheritAttrs: false`, `defineModel`, slots `#icon` et `#trailing` |
| `BaseButton` | Variantes `primary` / `link`, `type` | `withDefaults(defineProps<…>(), { type: 'button' })` : un bouton n'envoie pas le formulaire par accident |
| `BaseIconButton` | Bouton avec seulement une icône | Prop `label` **obligatoire** : c'est l'`aria-label` |
| `BaseCheckbox` | Case + texte | `defineModel<boolean>()` |
| `BaseAlert` | Bandeau d'erreur fermable | `role="alert"` + emit `dismiss` |
| `BaseIcon` | Le cadre de toutes les icônes | Voir [[05 Les icônes SVG]] |

> [!success] À faire
> - Le composant de base porte **son style** : l'écran ne garde que la mise en page.
> - Les props décrivent le **sens** (`invalid`, `variant`), pas l'apparence (`red`, `bigPadding`).

> [!failure] À éviter
> Créer un `BaseXxx` pour une pièce utilisée une seule fois : c'est un composant de l'écran, rangé dans son `components/`.

---

## 🔗 Liens

- [[06 Les slots]] — les trous `#icon` et `#trailing`
- [[02 Ranger par fonctionnalité]] — où ranger un composant selon qui l'utilise
- [[03 Fonctions et mixins SCSS]] — le style de ces composants

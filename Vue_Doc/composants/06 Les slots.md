---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - sujet/ui
  - statut/a-jour
aliases:
  - slot
  - Slots nommés
  - ng-content en Vue
cree: 2026-12-11
maj: 2026-12-11
---

# Les slots — laisser le parent remplir un trou

> [!abstract] En une phrase
> Un **slot** est un emplacement dans le template d'un composant, que **le parent remplit** avec son propre contenu. C'est le `<ng-content>` d'Angular. Lire [[04 Props et emits]] avant.

---

## 🧩 Props ou slot ?

| Besoin | Outil |
|---|---|
| Passer une **donnée** (un texte, un booléen) | Une **prop** : `label="Sign in"` |
| Passer du **contenu** (du HTML, un autre composant, une icône) | Un **slot** |

> [!example] Métaphore
> Une prop, c'est remplir un **champ d'un formulaire** papier. Un slot, c'est un **cadre vide** dans une affiche : le parent y colle ce qu'il veut.

---

## 🔁 Le slot par défaut

```vue
<!-- BaseButton.vue -->
<template>
  <button class="base-button"><slot /></button>
</template>
```

```vue
<!-- Le parent -->
<BaseButton type="submit">Sign in</BaseButton>
```

Tout ce qui est entre les balises du parent atterrit à la place de `<slot />`.

---

## 🏷️ Les slots nommés

Quand il y a **plusieurs** trous, on les nomme.

```vue
<!-- BaseField.vue -->
<div class="base-field__control">
  <slot name="icon" />        <!-- avant le champ -->
  <input … />
  <slot name="trailing" />    <!-- après le champ -->
</div>
```

```vue
<!-- Le parent -->
<BaseField id="password" label="Password" type="password">
  <template #icon><IconLock /></template>
  <template #trailing>
    <BaseIconButton label="Show password"><IconEye /></BaseIconButton>
  </template>
</BaseField>
```

| Code | Pourquoi |
|---|---|
| `<slot name="icon" />` | Déclare un trou nommé `icon` |
| `<template #icon>` | Remplit ce trou. `#icon` est le raccourci de `v-slot:icon` |
| Un slot non rempli | N'affiche rien : le champ email n'a pas de `#trailing` |

| Angular | Vue |
|---|---|
| `<ng-content />` | `<slot />` |
| `<ng-content select="[icon]" />` | `<slot name="icon" />` |
| `<span icon>…</span>` côté parent | `<template #icon>…</template>` |

> [!tip] Tester si un slot est rempli
> `v-if="$slots.icon"` dans le composant permet de ne pas afficher l'enveloppe d'un slot vide.

---

## 🔗 Liens

- [[07 Les composants de base]] — `BaseField` utilise deux slots nommés
- [[01 Vue pour un dev Angular]] — la table de correspondance

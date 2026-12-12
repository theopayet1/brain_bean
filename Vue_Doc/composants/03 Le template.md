---
tags:
  - projet/vue
  - type/reference
  - techno/vue
  - techno/html
  - sujet/ui
  - statut/a-jour
aliases:
  - Directives Vue
  - v-if v-for v-model
cree: 2026-12-10
maj: 2026-12-10
---

# Le template — afficher, répéter, écouter

> [!abstract] En une phrase
> Le `<template>` est du HTML enrichi de **directives** (`v-if`, `v-for`, `v-model`…), très proches de la syntaxe Angular. Lire [[02 La réactivité (ref et computed)]] avant.

---

## 🧩 La table Angular → Vue

| Angular | Vue | Rôle |
|---|---|---|
| `{{ value }}` | `{{ value }}` | Afficher du texte |
| `[disabled]="x"` | `:disabled="x"` (raccourci de `v-bind:`) | Lier un attribut |
| `(click)="f()"` | `@click="f"` (raccourci de `v-on:`) | Écouter un événement |
| `[(ngModel)]="name"` | `v-model="name"` | Lier un champ dans les deux sens |
| `*ngIf="x"` / `else` | `v-if="x"` / `v-else-if` / `v-else` | Afficher ou non |
| `[hidden]="!x"` | `v-show="x"` | Cacher en CSS sans retirer du DOM |
| `*ngFor="let u of users"` | `v-for="u in users" :key="u.id"` | Répéter |
| `<ng-container>` | `<template>` | Grouper sans balise en plus |
| `<ng-content>` | `<slot>` | Recevoir du contenu du parent |

---

## 🔁 Exemple

```vue
<template>
  <form @submit.prevent="save">
    <label for="email">Email</label>
    <input id="email" v-model="email" type="email" :disabled="isSaving" />

    <p v-if="error" role="alert">{{ error }}</p>

    <ul>
      <li v-for="user in users" :key="user.id">{{ user.email }}</li>
    </ul>

    <button type="submit" :disabled="isSaving">Save</button>
  </form>
</template>
```

| Code | Pourquoi |
|---|---|
| `@submit.prevent` | `.prevent` est un **modificateur** : il fait `event.preventDefault()` pour toi |
| `v-model="email"` | Le champ et le `ref` `email` restent synchronisés dans les deux sens |
| `:key="user.id"` | **Obligatoire** avec `v-for` : Vue s'en sert pour savoir quelle ligne a changé |
| `role="alert"` | Un lecteur d'écran annonce le message d'erreur dès qu'il apparaît |

---

## ⚠️ Pièges

> [!warning] `v-html` et la faille XSS
> `v-html` injecte du HTML brut. **Jamais** avec une donnée qui vient d'un utilisateur : n'importe qui pourrait y glisser un script. `{{ }}` échappe le texte, lui.

> [!failure] À éviter
> `v-if` et `v-for` sur la **même** balise : `v-if` passe en premier et ne voit pas la variable de la boucle. Filtrer avec un `computed`, ou mettre le `v-for` sur un `<template>` autour.

---

## 🔗 Liens

- [[04 Props et emits]] — passer des données à un composant enfant
- [[00 HTML et accessibilité]] — labels, rôles, focus *(lien valable dans brain_bean)*

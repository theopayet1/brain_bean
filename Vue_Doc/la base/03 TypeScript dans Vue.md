---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - techno/typescript
  - sujet/build
  - statut/a-jour
aliases:
  - Vue et TypeScript
  - vue-tsc
cree: 2026-12-10
maj: 2026-12-10
---

# TypeScript dans Vue — ce qui active les types et qui les vérifie

> [!abstract] En une phrase
> Un projet Vue est en TypeScript grâce à **quatre éléments** ajoutés par `npm create vue`. Attention : **Vite ne vérifie pas les types**, c'est `vue-tsc` qui le fait. Lire [[02 Créer et lancer un projet Vue]] avant.

---

## 🧩 Les quatre éléments

| Élément | Rôle | Équivalent Angular |
|---|---|---|
| Le paquet **`typescript`** | Le compilateur | Pareil |
| **`tsconfig.json`** et ses fichiers `tsconfig.app.json`, `.node.json`, `.vitest.json` | Les règles. `tsconfig.app.json` hérite de `@vue/tsconfig`, qui active **`strict: true`** | `tsconfig.json` + `tsconfig.app.json` |
| Le paquet **`vue-tsc`** | C'est `tsc`, mais il sait lire l'intérieur des fichiers `.vue` | Le contrôle de types de `ng build` |
| **`lang="ts"`** dans chaque `.vue` | Dit que le script de **ce** fichier est en TypeScript | Rien : en Angular tout est `.ts` d'office |

Un cinquième fichier aide : `env.d.ts`, qui fait connaître à TypeScript les types de Vite, comme `import.meta.env.VITE_…`.

```vue
<script setup lang="ts">   <!-- 👈 sans lang="ts", ce script est du JavaScript -->
const count: number = 0
</script>
```

---

## 🔁 Qui fait quoi

```mermaid
flowchart TD
    F["Fichiers .ts et .vue avec lang=ts"] --> V["Vite : npm run dev / build"]
    F --> T["vue-tsc : npm run type-check / build"]
    V --> J["Supprime les types et envoie du JS au navigateur"]
    T --> E["Vérifie les types : une erreur fait échouer le build"]
```

> [!warning] `npm run dev` laisse passer les erreurs de type
> En développement, Vite **retire les annotations** sans les vérifier, pour aller vite. Une erreur de type n'apparaît que :
> - dans l'éditeur, avec l'extension **Vue - Official** sous VS Code ;
> - au `npm run type-check` ou au `npm run build`.
>
> Lance donc `npm run type-check` avant de pousser.

---

## ✅ Bonnes pratiques

> [!success] À faire
> - Garder `strict` activé.
> - Utiliser `unknown` puis vérifier le type (un **type guard**) pour une donnée qui vient du réseau.
> - Typer `defineProps` et `defineEmits` ([[04 Props et emits]]).

> [!failure] À éviter
> - `any`, qui éteint la vérification.
> - `data as User` sur une réponse d'API : un **cast** ne vérifie rien à l'exécution.

---

## 🔗 Liens

- [[00 La base de Vue]] — le sommaire de la section
- [[00 TypeScript]] — le langage lui-même *(lien valable dans brain_bean)*

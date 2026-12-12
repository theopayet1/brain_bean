---
tags:
  - projet/vue
  - type/setup
  - techno/vue
  - techno/scss
  - techno/vite
  - sujet/design-system
  - statut/a-jour
aliases:
  - sass-embedded
  - lang scss
  - BEM en SCSS
cree: 2026-12-11
maj: 2026-12-11
---

# Écrire du SCSS dans Vue — installer, scoper, imbriquer

> [!abstract] En une phrase
> Vite compile le SCSS tout seul, **à condition d'installer Sass**. Dans un `.vue`, on écrit `<style scoped lang="scss">`, et l'imbrication avec `&__` donne des classes BEM sans les retaper. Lire [[00 SCSS dans Vue]] avant.

---

## 🧩 Installer

```bash
npm install -D sass-embedded
```

> [!warning] Sans Sass, le build casse
> Le projet créé par `npm create vue` **n'installe pas** Sass. Dès qu'un fichier contient `lang="scss"`, `npm run build` échoue avec *Preprocessor dependency "sass-embedded" not found*. `sass-embedded` est la version que Vite recommande (plus rapide que `sass`).

---

## 🔁 Dans un composant

```vue
<style scoped lang="scss">
@use '@/assets/styles/tools' as *;

.form-panel {
  padding: space(6);

  &__card {             // → .form-panel__card
    border-radius: radius('md');
  }

  &__submit {
    &:hover {            // → .form-panel__submit:hover
      background: color('primary-hover');
    }
  }
}
</style>
```

| Code | Pourquoi |
|---|---|
| `lang="scss"` | Ce bloc est compilé par Sass. Sans, c'est du CSS simple |
| `scoped` | Le style ne touche que ce composant ([[01 Le fichier vue (SFC)]]) |
| `@use '…/tools' as *` | Donne accès aux fonctions et mixins du design system ([[04 Organiser les fichiers SCSS]]) |
| `&__card` | `&` = le sélecteur parent. `&__card` colle le suffixe : on obtient la classe **BEM** `form-panel__card` |
| `&:hover` | Un état du même élément |

> [!info] BEM en deux mots
> **Bloc** (`form-panel`), **Élément** (`form-panel__card`), **Modificateur** (`base-button--primary`). Une seule classe par règle : la spécificité reste basse et prévisible.

---

## ✅ Règles d'équipe

> [!success] À faire
> - **SCSS seulement** : pas de fichier `.css`, pas de `<style>` sans `lang="scss"`.
> - Imbrication de **3 niveaux maximum**.
> - Les valeurs viennent des tokens : `color()`, `space()`… jamais `#3b7dd8` ou `16px` dans un composant.

> [!failure] À éviter
> - `!important` et les sélecteurs d'id.
> - Imbriquer une balise (`p { … }`) dans un bloc : sa spécificité écrase les classes (voir [[06 Pièges CSS fréquents]]).

---

## 🔗 Liens

- [[02 Les tokens en maps]] — d'où viennent `color()` et `space()`
- [[00 SCSS dans Vue]] — le sommaire de la section

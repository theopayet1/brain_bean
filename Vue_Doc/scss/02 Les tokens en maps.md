---
tags:
  - projet/vue
  - type/concept
  - techno/scss
  - sujet/design-system
  - statut/a-jour
aliases:
  - Design tokens SCSS
  - Maps Sass
  - Variables CSS générées
cree: 2026-12-11
maj: 2026-12-11
---

# Les tokens en maps — les valeurs du design system à un seul endroit

> [!abstract] En une phrase
> Les couleurs, tailles et espacements sont écrits **une seule fois** dans des **maps** SCSS. Une boucle `@each` les transforme en **variables CSS**, que les composants lisent sans jamais écrire une valeur en dur. Lire [[01 Écrire du SCSS dans Vue]] avant.

---

## 🧩 Une map, c'est un dictionnaire

```scss
// _tokens.scss
@use 'sass:color';

$primary: #3b7dd8;

$colors: (
  'brand-bg': #111827,
  'text': #111827,
  'text-muted': #6b7280,
  'primary': $primary,
  'primary-hover': color.scale($primary, $lightness: -15%),   // 👈 calculée
  'danger': #b42318,
);

$spaces: (1: 0.25rem, 2: 0.5rem, 4: 1rem, 6: 1.5rem, 8: 2rem);
```

| Code | Pourquoi |
|---|---|
| `$colors: ( 'clé': valeur, … )` | Une **map** : on cherche une valeur par son nom, et on peut la parcourir |
| `color.scale($primary, $lightness: -15%)` | La couleur de survol est **déduite** de la couleur principale. Si la charte change la principale, le survol suit |
| `@use 'sass:color'` | Les modules intégrés de Sass (`sass:color`, `sass:map`, `sass:math`…) s'importent comme des fichiers |

> [!info] Design token
> Un **design token** est une valeur nommée du design system (`primary`, `space-4`). On change la valeur à un seul endroit, et toute l'interface suit.

---

## 🔁 Des maps aux variables CSS : `@each`

```scss
// main.scss, importé UNE fois dans main.ts
@use 'sass:meta';
@use 'tokens';

:root {
  @each $group, $tokens in tokens.$groups {        // 'color' → $colors, 'space' → $spaces…
    @each $name, $value in $tokens {
      --#{$group}-#{$name}: #{$value};             // → --color-primary: #3b7dd8;
    }
  }

  --font-family: #{meta.inspect(tokens.$font-family)};
}
```

| Code | Pourquoi |
|---|---|
| `@each $name, $value in $map` | Parcourt la map : on **ajoute un token sans écrire de CSS** |
| `#{…}` | L'**interpolation** : met une valeur Sass dans un nom ou une valeur CSS |
| `meta.inspect(…)` | L'interpolation retire les guillemets (`'Segoe UI'` → `Segoe UI`). `meta.inspect` les garde |

---

## ⚖️ Pourquoi garder des variables CSS ?

| Variable SCSS (`$primary`) | Variable CSS (`--color-primary`) |
|---|---|
| Disparaît à la compilation | Existe dans le navigateur |
| Invisible dans DevTools | Visible et modifiable dans DevTools |
| Changer de thème = recompiler | Un thème sombre = redéfinir les variables dans un sélecteur |
| **Utilisable dans une media query** | **Pas** utilisable dans une media query |

On prend le meilleur des deux : SCSS est la **source** et vérifie les noms ; CSS porte les valeurs **à l'exécution**. Seule exception, les points de rupture restent en SCSS (voir [[03 Fonctions et mixins SCSS]]).

> [!tip] Un fichier qui ne génère rien
> `_tokens.scss` ne contient que des maps et des fonctions : il ne produit **aucun CSS**. On peut donc l'importer dans chaque composant sans dupliquer le `:root`.

---

## 🔗 Liens

- [[03 Fonctions et mixins SCSS]] — comment un composant lit ces tokens
- [[04 Organiser les fichiers SCSS]] — qui importe quoi

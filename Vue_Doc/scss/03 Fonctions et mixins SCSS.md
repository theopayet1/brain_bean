---
tags:
  - projet/vue
  - type/concept
  - techno/scss
  - sujet/design-system
  - statut/a-jour
aliases:
  - Mixins Sass
  - Fonctions Sass
  - "@content"
  - Breakpoints SCSS
cree: 2026-12-11
maj: 2026-12-11
---

# Fonctions et mixins SCSS — les outils du design system

> [!abstract] En une phrase
> Une **fonction** renvoie **une valeur** (`color('primary')`), un **mixin** colle **un paquet de déclarations** (`@include text('sm', 'text-muted')`). Les deux font **échouer le build** si on se trompe de nom. Lire [[02 Les tokens en maps]] avant.

---

## 🧩 Les fonctions : lire un token sans faute de frappe

```scss
// _tokens.scss
@use 'sass:map';

@function -token($group, $key) {
  @if not map.has-key(map.get($groups, $group), $key) {
    @error 'Unknown #{$group} token "#{$key}". Add it to _tokens.scss first.';
  }
  @return var(--#{$group}-#{$key});
}

@function color($key) { @return -token('color', $key); }
@function space($key) { @return -token('space', $key); }
```

| Code | Pourquoi |
|---|---|
| `@function … @return` | Une fonction Sass renvoie une valeur, utilisable partout où une valeur CSS est attendue |
| `@error '…'` | **Arrête la compilation** avec ce message. `color('primry')` casse le build, alors que `var(--color-primry)` passerait sans rien dire |
| `-token` (tiret devant) | Membre **privé** du fichier : les autres fichiers ne le voient pas |
| `@return var(--…)` | Le composant obtient la variable CSS, pas la valeur brute : le thème reste modifiable à l'exécution |

```scss
background: color('primary');   // → background: var(--color-primary);
padding: space(4);              // → padding: var(--space-4);
```

---

## 🔁 Les mixins : un motif écrit une fois

```scss
// _mixins.scss
@use 'tokens' as *;

@mixin text($size, $color: null, $weight: null) {
  font-size: font-size($size);
  @if $color { color: color($color); }
  @if $weight { font-weight: weight($weight); }
}

@mixin button-reset {
  padding: 0;
  border: 0;
  background: none;
  color: inherit;
  font: inherit;
  cursor: pointer;
}

@mixin focus-ring {
  &:focus-visible {
    outline: 2px solid color('focus');
    outline-offset: 2px;
  }
}
```

```scss
.base-button {
  @include button-reset;
  @include focus-ring;
  @include text('sm', 'primary-text', 'bold');
}
```

| Code | Pourquoi |
|---|---|
| `$color: null` | Paramètre **facultatif** : `@if $color` n'écrit la ligne que s'il est donné |
| `@include text('sm', $weight: 'bold')` | Paramètre **nommé** : on saute `$color` |
| `&:focus-visible` dans un mixin | `&` vise l'élément qui inclut le mixin |
| L'ordre des `@include` | La dernière déclaration gagne : inclure `text()` **après** `button-reset` pour que sa couleur l'emporte sur `color: inherit` |

---

## 📱 Le mixin avec `@content` : les points de rupture

Une media query **ne peut pas lire** une variable CSS. Les points de rupture restent donc en SCSS, derrière un mixin.

```scss
// _breakpoints.scss
$breakpoints: ('md': 48rem);

@mixin below($name) {
  @if not map.has-key($breakpoints, $name) {
    @error 'Unknown breakpoint "#{$name}".';
  }
  @media (max-width: map.get($breakpoints, $name)) {
    @content;                                  // 👈 le bloc écrit par l'appelant
  }
}
```

```scss
.sign-in {
  grid-template-columns: 2fr 3fr;

  @include below('md') {
    grid-template-columns: 1fr;
  }
}
```

`@content` est remplacé par le bloc entre accolades de l'appelant. On écrit `below('md')` au lieu de recopier `@media (max-width: 48rem)` partout.

---

## ⚖️ Fonction, mixin ou `@extend` ?

| Outil | Produit | Quand |
|---|---|---|
| Fonction | **Une valeur** | Un token, un calcul |
| Mixin | **Des déclarations**, recopiées à chaque `@include` | Un motif réutilisé, avec ou sans paramètres |
| `@extend` / `%placeholder` | Regroupe des sélecteurs | Rarement : ne marche pas entre deux blocs `scoped` et rend la spécificité difficile à prévoir |

---

## 🔗 Liens

- [[04 Organiser les fichiers SCSS]] — comment ces outils arrivent dans un composant
- [[07 Les composants de base]] — les composants qui s'en servent

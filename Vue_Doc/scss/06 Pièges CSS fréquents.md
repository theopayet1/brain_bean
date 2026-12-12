---
tags:
  - projet/vue
  - type/astuce
  - techno/css
  - techno/scss
  - sujet/debug
  - sujet/ui
  - statut/a-jour
aliases:
  - height 100% ne marche pas
  - Marges par défaut
  - Spécificité SCSS
cree: 2026-12-11
maj: 2026-12-11
---

# Pièges CSS fréquents — et leur correction au plus près

> [!abstract] En une phrase
> Les bugs de mise en page rencontrés en construisant une vraie page Vue, leur cause, et la correction **dans le composant concerné** plutôt que par une règle globale. Lire [[04 Organiser les fichiers SCSS]] avant.

---

## 🧭 La règle d'or

> [!success] Corriger au plus près
> Un problème qui naît dans un composant se corrige **dans ce composant**. Une règle globale (reset de toutes les marges, `height: 100%` sur `html`, `body`, `#app`) touche toutes les pages, présentes et futures, et crée des bugs ailleurs plus tard.

---

## 📏 `height: 100%` ne fait rien

`height: 100%` veut dire « 100 % de la hauteur **de mon parent** ». Si le parent n'a pas de hauteur fixée, il n'y a rien à calculer.

```
<html>       height: auto    ← la chaîne casse ici
 └ <body>    height: 100%    ← 100 % de auto = auto
    └ #app   height: 100%    ← auto
       └ <main>              ← hauteur de son contenu
```

**Correction** : donner la hauteur à **la vue**, en unité d'écran.

```scss
.sign-in {
  min-height: 100vh;   // au moins la hauteur de la fenêtre, quels que soient les parents
}
```

| Choix | Pourquoi |
|---|---|
| `vh` | `100vh` = la hauteur de la fenêtre, sans dépendre des parents |
| `min-height` et pas `height` | Si le contenu dépasse (mobile), la page grandit au lieu de couper |
| `width: 100%` | **Inutile** sur `body`, `#app`, `<main>`, `<section>` : un élément *block* prend déjà toute la largeur |

---

## 🕳️ La bande blanche : les marges par défaut

Le navigateur ajoute une marge aux `<p>`, `<h1>`, `<ul>`… Quand un composant a un `<p>` **nu** comme racine, la classe et le fond passés par le parent se posent sur ce `<p>`, mais **sa marge reste à l'extérieur** du fond.

| Symptôme | Cause | Correction au plus près |
|---|---|---|
| Une bande vide au-dessus d'un panneau coloré | Marge par défaut du `<p>` racine | Donner au composant une vraie racine (`<section>`) ([[07 Les composants de base]]) |
| Un texte collé ou décalé | Marge par défaut d'un `<p>` ou `<h1>` | `margin: 0` (ou la marge voulue) **sur la classe de cet élément** |

---

## ⚔️ Une marge qui ne s'applique pas : la spécificité

```scss
.brand-panel {
  p { margin: 0; }                  // .brand-panel p       → classe + balise
  &__lead { margin-top: space(6); } // .brand-panel__lead   → classe seule : PERD
}
```

`.brand-panel p` est **plus spécifique** que `.brand-panel__lead` (une classe + une balise contre une classe). La marge de `__lead` est ignorée, sans erreur.

**Correction** : ne pas imbriquer de balise ; mettre la marge sur **chaque classe** BEM.

```scss
&__headline { margin: 0; }
&__lead { margin: space(6) 0 0; }
```

---

## 🔢 « 01. » au lieu de « 01 » dans une liste numérotée

Le marqueur natif d'un `<ol>` ajoute un point. Pas besoin d'un compteur fait à la main : chaque `<li>` a déjà le compteur `list-item`.

```scss
&__features {
  padding-left: space(6);

  ::marker {
    content: counter(list-item, decimal-leading-zero) '\2003';   // "01" + un espace large
    color: color('brand-muted');
  }
}
```

---

## 🎯 Le contour de focus d'un champ avec icône

Mettre le contour sur l'`<input>` seul l'entoure sans l'icône ni le bouton œil. On le met sur **l'enveloppe**, avec `:focus-within` (« un de mes enfants a le focus »).

```scss
&__control {
  &:focus-within { outline: 2px solid color('focus'); outline-offset: 2px; }
}

&__input {
  outline: none;   // seulement parce que &__control le remplace
}
```

> [!warning] Jamais `outline: none` sans remplaçant
> Sans contour visible, un utilisateur au clavier ne sait plus où il est (accessibilité).

---

## 🔗 Liens

- [[07 Comparer les architectures CSS]] — la suite
- [[00 SCSS dans Vue]] — le sommaire de la section

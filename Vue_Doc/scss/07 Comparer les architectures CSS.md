---
tags:
  - projet/vue
  - type/concept
  - techno/css
  - techno/scss
  - sujet/design-system
  - sujet/evaluation
  - statut/a-jour
aliases:
  - Architectures CSS
  - SCSS vs Tailwind
  - CSS Modules vs scoped
cree: 2026-12-11
maj: 2026-12-11
---

# Comparer les architectures CSS — savoir justifier son choix

> [!abstract] En une phrase
> Il n'y a pas « une bonne » architecture CSS : chacune règle certains problèmes (**spécificité, duplication, couplage**) et en crée d'autres. Savoir les comparer, et dire **pourquoi** on a choisi la sienne, compte plus que l'outil lui-même. Lire [[06 Pièges CSS fréquents]] avant.

---

## 🧩 Les trois problèmes à régler

| Problème | Ce que ça donne |
|---|---|
| **Cascade et spécificité** | Une règle en écrase une autre sans qu'on comprenne pourquoi |
| **Duplication** | La même couleur ou le même bouton recopié dans 10 fichiers |
| **Couplage** | Modifier le style d'un écran en casse un autre |

---

## 🔁 Les approches

| Approche | Principe | Pour | Contre |
|---|---|---|---|
| **CSS natif** | Fichiers `.css`, variables `--x` | Rien à installer, variables à l'exécution | Pas de fonctions, de boucles ni de vérification des noms |
| **Sass / SCSS** | Préprocesseur : maps, fonctions, mixins, `@use` | Factorise, vérifie les noms (`@error`), compile en CSS | Une étape de build, une syntaxe de plus |
| **BEM** | Convention de noms `bloc__élément--modificateur` | Une classe par règle : spécificité basse et prévisible | Noms longs ; c'est une discipline, rien ne l'impose |
| **Encapsulation** (`scoped` Vue, Angular) | Le framework ajoute un attribut unique aux sélecteurs | Pas de fuite entre composants, sans rien faire | Styler un enfant en profondeur demande `:deep()` |
| **CSS Modules** | Les classes deviennent des noms uniques importés en JS | Isolation garantie, typable | Syntaxe `:class="$style.x"`, moins lisible dans un template |
| **Utilitaires** (Tailwind) | Une classe = une propriété : `p-4 text-sm` | Très rapide, aucun nom à inventer, CSS final petit | Templates chargés, design system dans la config de l'outil, dépendance de plus |

---

## 🎯 Notre choix et pourquoi

**SCSS + `scoped` + BEM + design tokens** :

| Problème | Ce qui le règle |
|---|---|
| Spécificité | BEM : une classe par règle, pas de balise imbriquée, pas d'id, pas d'`!important` |
| Duplication | Tokens en maps ([[02 Les tokens en maps]]), mixins ([[03 Fonctions et mixins SCSS]]), composants de base ([[07 Les composants de base]]) |
| Couplage | `scoped` : un composant ne touche pas les autres |
| Erreurs de nom | Les fonctions `color()`, `space()` font échouer le build |
| Thème | Les tokens deviennent des variables CSS, modifiables à l'exécution |

> [!question] Ce qu'on peut te demander à l'oral
> - Pourquoi pas Tailwind ? → Le design system reste dans notre code (tokens), les templates restent lisibles, une dépendance en moins.
> - Pourquoi des variables CSS **et** SCSS ? → SCSS vérifie et factorise à la compilation, CSS garde les valeurs à l'exécution (DevTools, thème).
> - Flexbox ou Grid ? → **Flexbox** pour une seule direction (une ligne de formulaire, une barre), **Grid** pour deux directions (la page en deux colonnes, une grille de cartes).

---

## 🔗 Liens

- [[00 SCSS dans Vue]] — le sommaire de la section
- [[01 Écrire du SCSS dans Vue]] — BEM avec `&__`

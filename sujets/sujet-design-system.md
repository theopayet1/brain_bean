---
tags:
  - projet/brain-bean
  - type/index
  - sujet/design-system
  - statut/a-jour
genere: true
---

# 🧠 Sujet — design-system

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/design-system` : **8 notes** dans **1 vault** (Vue_Doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/composants/07 Les composants de base|07 Les composants de base]] — Dès qu'une brique d'interface sert deux fois (un champ, un bouton, une alerte), elle devient un composant BaseXxx.vue avec son propre style.
- [[Vue_Doc/scss/00 SCSS dans Vue|00 SCSS dans Vue]] — Écrire le style d'une app Vue en SCSS pour de vrai : pas du CSS avec des accolades imbriquées, mais des tokens en maps, des fonctions, de…
- [[Vue_Doc/scss/01 Écrire du SCSS dans Vue|01 Écrire du SCSS dans Vue]] — Vite compile le SCSS tout seul, à condition d'installer Sass.
- [[Vue_Doc/scss/02 Les tokens en maps|02 Les tokens en maps]] — Les couleurs, tailles et espacements sont écrits une seule fois dans des maps SCSS.
- [[Vue_Doc/scss/03 Fonctions et mixins SCSS|03 Fonctions et mixins SCSS]] — Une fonction renvoie une valeur (color('primary')), un mixin colle un paquet de déclarations (@include text('sm', 'text-muted')).
- [[Vue_Doc/scss/04 Organiser les fichiers SCSS|04 Organiser les fichiers SCSS]] — Les outils (tokens, mixins, points de rupture) sont des partials qui ne génèrent aucun CSS, rassemblés par _tools.scss.
- [[Vue_Doc/scss/05 Les icônes SVG|05 Les icônes SVG]] — Une icône n'est jamais un <svg> collé dans un écran : c'est un composant IconXxx.vue qui ne contient que ses formes, dans un cadre commun…
- [[Vue_Doc/scss/07 Comparer les architectures CSS|07 Comparer les architectures CSS]] — Il n'y a pas « une bonne » architecture CSS : chacune règle certains problèmes (spécificité, duplication, couplage) et en crée d'autres.

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

---
tags:
  - projet/vue
  - type/index
  - techno/vue
  - statut/a-jour
aliases:
  - Vue — MOC
  - Accueil Vue
cree: 2026-12-10
maj: 2026-12-10
---

# 🗂️ Vue — MOC

> [!abstract] Map of Content
> Page d'accueil de la doc **Vue 3** : un framework pour construire des écrans qui se mettent à jour tout seuls quand les données changent. Tout est expliqué **en partant d'Angular** (avec `NgModule`), parce que c'est ce qu'on connaît déjà.

---

## 🧩 Pourquoi Vue

Vue fait le même travail qu'Angular avec **beaucoup moins de cérémonie** : pas de module, pas d'injection de dépendances, pas de décorateurs. Un écran, c'est **un seul fichier `.vue`**. Il tourne avec **Vite** et s'écrit en **TypeScript** (voir `#techno/vite` et `#techno/typescript` dans brain_bean).

---

## 📚 Les notes

1. [[01 Vue pour un dev Angular]] — la table de correspondance, à lire en premier
2. [[02 Les composants Vue]] — le fichier `.vue` : script, template, style
3. [[03 Les composables]] — ce qui remplace les services
4. [[04 Vue Router]] — routes, chargement à la demande, guards
5. [[05 Organiser un projet Vue]] — dossiers par fonctionnalité, view ou component

```mermaid
flowchart TD
    A["01 Correspondance Angular → Vue"] --> B["02 Composants"]
    B --> C["03 Composables"]
    C --> D["04 Router"]
    D --> E["05 Organisation des dossiers"]
```

---

## 🔗 Liens

- [[01 Vue pour un dev Angular]] — par où commencer
- [Doc officielle Vue](https://vuejs.org/guide/introduction.html) — la référence
- [[00 Vite]] — l'outil qui lance et construit un projet Vue *(lien valable dans brain_bean)*
- [[00 TypeScript]] — le langage des scripts *(lien valable dans brain_bean)*

---
tags:
  - projet/brain-bean
  - type/index
  - sujet/navigation
  - statut/a-jour
genere: true
---

# 🧠 Sujet — navigation

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/navigation` : **8 notes** dans **2 vaults** (Vue_Doc, doc_kotlin).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/router/00 Le router Vue|00 Le router Vue]] — Vue Router associe une URL à un écran, charge chaque écran seulement quand on y va, et peut bloquer une route.
- [[Vue_Doc/router/01 Déclarer les routes|01 Déclarer les routes]] — Il n'y a qu'un router (router/index.ts), et chaque fonctionnalité exporte son tableau de routes dans un routes.ts.
- [[Vue_Doc/router/02 Le lazy loading|02 Le lazy loading]] — Avec component: () => import('./XxxView.vue'), l'écran est mis dans un fichier JS à part, téléchargé seulement quand on visite la route.
- [[Vue_Doc/router/03 Les meta de route|03 Les meta de route]] — meta est l'équivalent du data d'une route Angular : des infos libres (« il faut être admin », un titre…) que les guards lisent.
- [[Vue_Doc/router/04 Les guards|04 Les guards]] — Un guard est une fonction appelée avant chaque changement de page : elle laisse passer, annule ou redirige.

---

## 📁 doc_kotlin

- [[doc_kotlin/architecture/04 La couche UI (MVI et UDF)|04 La couche UI (MVI et UDF)]] — Dans la couche UI, l'état descend du ViewModel vers l'écran, et les actions de l'utilisateur remontent de l'écran vers le ViewModel : c'e…
- [[doc_kotlin/compose/04 MainActivity|04 MainActivity]] — Tu as déjà un projet qui run.
- [[doc_kotlin/la base/2 système et matériel/02 Les Intents|02 Les Intents]] — Un Intent, c'est un message qu'on envoie au système Android pour dire « je veux faire ça » : ouvrir une activity, ouvrir une page web, pa…

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

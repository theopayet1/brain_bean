---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - sujet/navigation
  - sujet/auth
  - statut/a-jour
aliases:
  - beforeEach
  - Navigation guards
  - CanActivate en Vue
cree: 2026-12-10
maj: 2026-12-10
---

# Les guards — autoriser, refuser ou rediriger

> [!abstract] En une phrase
> Un **guard** est une fonction appelée **avant chaque changement de page** : elle laisse passer, annule ou redirige. C'est le `CanActivate` d'Angular. Lire [[03 Les meta de route]] avant.

---

## 🧩 Le guard global

```ts
// router/index.ts
router.beforeEach(async (to) => {
  if (!to.meta.requiresAdmin) return true      // route libre : rien à vérifier
  if (await isAdmin()) return true             // autorisé
  return { name: 'access-denied' }             // 👈 redirection
})
```

| Retour | Effet |
|---|---|
| `true` ou rien | La navigation continue |
| `false` | La navigation est annulée, on reste sur la page actuelle |
| `{ name: '…' }` ou `'/chemin'` | Redirection |

| Code | Pourquoi |
|---|---|
| `to` | La route **demandée**, avec ses `meta` (et celles de ses parents) |
| `async` | Le guard peut attendre un appel réseau, la navigation patiente |
| Le test `!to.meta.requiresAdmin` en premier | Les pages libres ne paient **aucun** coût |

---

## 🔁 Global ou par route

| Écriture | Portée | Quand |
|---|---|---|
| `router.beforeEach` | Toutes les navigations | Une règle commune, pilotée par les `meta` |
| `beforeEnter` dans une route | Cette route seulement | Un cas isolé |

> [!tip] Faire le travail coûteux dans le guard, pas dans `main.ts`
> Si une vérification demande un appel réseau (restaurer une session, par exemple), la mettre **dans le guard**, pour les routes qui ont la bonne `meta`. Dans `main.ts`, elle tournerait sur **toutes** les pages, même publiques.

---

## ⚠️ Ce qu'un guard ne fait pas

> [!warning] Un guard ne protège aucune donnée
> Le code du front est **lisible et modifiable** par l'utilisateur. Un guard **cache un écran**, c'est tout. C'est **l'API** qui doit refuser une requête non autorisée. Le front décide de l'**affichage**, le serveur décide des **droits**.

---

## 🔗 Liens

- [[00 Le router Vue]] — le sommaire de la section
- [[02 Partager un état]] — l'état que le guard consulte souvent

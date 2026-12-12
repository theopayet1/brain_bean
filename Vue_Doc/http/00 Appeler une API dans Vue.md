---
tags:
  - projet/vue
  - type/index
  - techno/vue
  - techno/typescript
  - sujet/api
  - statut/a-jour
aliases:
  - HTTP — section Vue
  - Client HTTP Vue
cree: 2026-12-11
maj: 2026-12-11
---

# Appeler une API dans Vue

> [!abstract] En une phrase
> Vue n'a pas d'`HttpClient` comme Angular : on écrit **son propre client** autour de `fetch`, une seule fois, et chaque partie de l'app l'utilise à travers des **modules API**. Lire [[02 Ranger par fonctionnalité]] avant.

---

## 🧭 Les trois étages

```mermaid
flowchart TD
    V["Vue (.vue) : état et affichage"] --> M["Module API (.ts) : une fonction par action métier"]
    M --> C["Client du rôle : AuthenticationHttpClient / AdminHttpClient"]
    C --> B["HttpClient : get / post / put / delete → send → fetch"]
```

| Étage | Rôle | Équivalent Angular |
|---|---|---|
| Vue | Garde l'état (`error`, chargement) et affiche | Le composant |
| Module API | Connaît l'URL, la forme des données et le message d'erreur | Un service `UsersService` |
| Client du rôle | Ajoute ce que son serveur exige (cookies, jeton) | Un **intercepteur** |
| `HttpClient` | `fetch`, timeout, erreurs typées, vérification de la réponse | `HttpClient` d'Angular |

---

## 📚 Les notes de la section

| Note | Rôle |
|---|---|
| [[01 Le client HTTP commun]] | La classe de base : 4 méthodes, un tronc commun `send`, le hook `prepare` |
| [[02 Un client HTTP par rôle]] | Hériter de `HttpClient` pour ajouter cookies, CSRF ou Bearer |
| [[03 Les modules API et les type guards]] | Écrire `loginApi.ts` ou `usersApi.ts`, vérifier les réponses, transformer les erreurs |
| [[04 Tester un client HTTP]] | Remplacer `fetch` par un faux dans Vitest |

> [!example] Exemple réel
> Toute la section vient du front **MUSC-FRONT** (Security Server Caltech) : un rôle « authentication » (les pages du serveur d'authentification) et un rôle « admin » (la console d'administration).

---

## 🔗 Liens

- [[vue]] — le sommaire du vault
- [[02 Ranger par fonctionnalité]] — où vivent `api/` et les clients

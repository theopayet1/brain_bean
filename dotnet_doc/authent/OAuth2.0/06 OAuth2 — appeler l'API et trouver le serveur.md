---
tags:
  - projet/csharp
  - type/concept
  - techno/dotnet
  - sujet/auth
  - sujet/securite
  - statut/a-jour
aliases:
  - Discovery OIDC
  - Bearer token
  - Vérifier un access token
cree: 2026-12-02
maj: 2026-12-02
---

# OAuth2 — appeler l'API et trouver le serveur

> [!abstract] En une phrase
> Avant la connexion, le front **trouve** le serveur grâce à sa config et à la **discovery**. Après la connexion, il envoie **seulement l'access token** à l'API, qui le **vérifie seule** avant de répondre. À lire avant : [[01 OAuth2 — le parcours avec PKCE]].

---

## 🔺 Les 3 échanges

```mermaid
flowchart TD
    F["🌐 Front"] -->|"① /authorize : challenge → code"| S["🔒 Security Server"]
    F -->|"② /token : code + verifier → jetons"| S
    F -->|"③ access token → données"| API["🗄️ API de l'appli"]
```

| Échange | Le front envoie | Il reçoit |
|---|---|---|
| ① `/authorize` | `client_id`, `redirect_uri`, `scope`, `state`, `nonce`, `code_challenge` | Un **code** |
| ② `/token` | Le code, la même `redirect_uri`, `client_id`, `code_verifier` | `access_token`, `id_token`, `refresh_token` |
| ③ L'API | **Seulement** l'access token | Les données |

👉 Les échanges ① et ② sont détaillés dans [[01 OAuth2 — le parcours avec PKCE]]. Cette note parle de **ce qui se passe avant** ①, et de l'échange ③.

> [!note] Règle du projet
> Dans le Security Server, l'API de l'appli ne parle **jamais directement** au Security Server : le front est **toujours entre les deux**. Ce n'est pas une règle de la norme, c'est un choix du projet.

---

## 🧭 Comment le front trouve le Security Server

Ce n'est **pas** le backend qui donne l'adresse au front. Elle est écrite dans la **config du front** au moment du déploiement :

```bash
# .env du front
VITE_OIDC_ISSUER=https://security-server.example
VITE_OIDC_CLIENT_ID=mon-front
VITE_OIDC_REDIRECT_URI=https://mon-front.example/callback
```

Avec l'adresse du serveur, appelée l'**issuer**, le front lit un fichier JSON public : la **discovery**.

```mermaid
flowchart TD
    E[".env : issuer, client_id, redirect_uri"] --> F["Front"]
    F -->|"GET /.well-known/openid-configuration"| S["Security Server"]
    S -->|JSON| J["authorization_endpoint, token_endpoint,<br/>jwks_uri, scopes_supported…"]
```

| Champ du JSON | À quoi il sert |
|---|---|
| `issuer` | Doit être **identique** au `iss` des jetons |
| `authorization_endpoint` | L'adresse de `/authorize` |
| `token_endpoint` | L'adresse de `/token` |
| `jwks_uri` | Les **clés publiques** qui vérifient les signatures |

**Pourquoi ?** Si une adresse change, on modifie le serveur, et pas tous les fronts.

> [!info] Définition — discovery
> Un fichier JSON à une adresse **fixée par la norme** (`/.well-known/openid-configuration`), qui liste tout ce qu'un client doit savoir sur le serveur. Normes : [OpenID Connect Discovery §4](https://openid.net/specs/openid-connect-discovery-1_0.html#ProviderConfig) et [RFC 8414](https://www.rfc-editor.org/rfc/rfc8414).

---

## 📨 Envoyer l'access token à l'API

```http
GET /dossiers HTTP/1.1
Host: api.mon-appli.example
Authorization: Bearer eyJhbGciOiJSUzI1NiIs…
```

| Règle | Niveau | Pourquoi | Source |
|---|---|---|---|
| Seulement en **HTTPS** | **MUST** | Sinon le jeton se lit sur le réseau | RFC 6749 §10.3 |
| Dans l'en-tête `Authorization`, **pas dans l'URL** | **SHOULD NOT** (URL) | Les URL finissent dans les **logs** et l'historique | RFC 6750 §2.3 |

---

## ✅ Ce que l'API vérifie

L'API vérifie le jeton **toute seule**, avec la **clé publique** du serveur, sans base de données.

| Vérification | Niveau | Sinon… |
|---|---|---|
| La **signature** | **MUST** | N'importe qui pourrait fabriquer un jeton |
| `iss` : le bon serveur | **MUST** | Un jeton d'un autre serveur serait accepté |
| `aud` : **cette** API | **MUST** | Un jeton prévu pour une autre API marcherait ici |
| `exp` : pas expiré | **MUST** | Un vieux jeton volé marcherait toujours |
| Refuser `alg = none` | **MUST** | Un jeton **sans signature** serait accepté |

Source : [RFC 9068 §4](https://www.rfc-editor.org/rfc/rfc9068#section-4).

| Cas | Réponse | Niveau |
|---|---|---|
| Jeton absent ou invalide | `401` avec l'en-tête `WWW-Authenticate` | **MUST** (RFC 6750 §3) |
| Jeton valide, mais **scope insuffisant** | `403` | **SHOULD** (RFC 6750 §3.1) |

> [!tip] Le scope, utile ou pas ?
> Le scope dit ce que **l'appli** a le droit de demander. Il sert surtout quand **plusieurs applis** appellent la même API. Quand une API n'a **qu'un seul front**, on vérifie plutôt le **rôle** de l'utilisateur.

---

## 🛡️ Pourquoi l'utilisateur ne peut pas tricher sur son rôle

```mermaid
flowchart TD
    DB["Base du Security Server :<br/>Alice = etudiant"] --> S["Le serveur écrit role=etudiant<br/>dans l'access token"]
    S --> K["Il signe avec sa clé privée"]
    K --> F["Le front reçoit le jeton"]
    F -->|"Alice change role=admin"| API{"L'API vérifie la signature<br/>avec la clé publique"}
    API -->|"signature fausse"| R["❌ 401"]
```

- Le **rôle** vient de la **base** du serveur, jamais de la requête du front.
- Les **scopes demandés** sont filtrés : le serveur ne garde que ceux autorisés **pour cette appli et pour cet utilisateur**.
- Un jeton **modifié** n'a plus une signature valide : l'API le refuse.

> [!example] Le passeport
> Tu peux écrire ce que tu veux sur ton passeport, mais le **tampon officiel** ne correspondra plus. La douane vérifie le tampon, pas ton écriture.

---

## 🎯 Chaque jeton a sa cible

| Jeton | Va vers | Contient | Durée (Security Server) |
|---|---|---|---|
| **Access token** | L'**API** | `sub`, `role`, `scope`, `aud`, `exp` | 10 minutes |
| **ID token** | Le **front** | `sub`, `name`, `email`, `nonce`, `amr` | 10 minutes |
| **Refresh token** | `/token` **seulement** | Rien de lisible : une valeur aléatoire | 14 jours |

> [!failure] À éviter
> - Envoyer l'**ID token** à l'API : il n'est pas fait pour elle, son `aud` est le front.
> - Lire le rôle dans l'ID token côté API.
> - Envoyer le **refresh token** à l'API.

> [!info] Et la révocation ?
> Un JWT **n'est pas révocable** : l'API le vérifie seule. On révoque donc le **refresh token** en base, et l'access token **expire tout seul**, d'où sa courte durée. Le refresh token d'un client public doit **changer à chaque usage** (**MUST**, [RFC 9700 §4.14.2](https://www.rfc-editor.org/rfc/rfc9700#section-4.14.2)).

---

## 🔗 Liens

- [[01 OAuth2 — le parcours avec PKCE]] — les échanges ① et ②
- [[00 OAuth2]] — qui définit les scopes
- [[04 OAuth2 — les règles des normes sur le code]] — le sens de MUST, SHOULD et MAY
- [[06 Authentification et autorisation]] — JWT et rôles côté ASP.NET Core
- [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750) — envoyer un Bearer token

---
tags:
  - projet/csharp
  - type/archi
  - techno/efcore
  - techno/sqlserver
  - sujet/auth
  - sujet/base-de-donnees
  - statut/a-jour
aliases:
  - Table AuthorizationCodes
  - Table Tokens
  - Schéma de la base OAuth2
cree: 2026-12-02
maj: 2026-12-02
---

# OAuth2 — la base des codes et des jetons

> [!abstract] En une phrase
> La base du Security Server contient **une seule vraie table**, `AuthorizationCodes`. La note décrit cette table, puis les tables **prévues** pour les utilisateurs et les jetons, avec le **pourquoi** de chaque choix. À lire avant : [[04 OAuth2 — les règles des normes sur le code]].

> [!note] Exemple réel
> La table `AuthorizationCodes` vient de la migration `InitialCreate` du Security Server (repo `MUSC-API`, DEV-07). Les tables `Users`, `Tokens` et `RefreshTokens` sont **des propositions**, pas du code.

---

## 🗄️ Où est la base

```text
SQL Server (conteneur security-server-db-1, sur 127.0.0.1:14333)
└─ base SecurityServer            ← la base du Security Server
   ├─ AuthorizationCodes          ← les codes d'autorisation
   └─ __EFMigrationsHistory       ← les migrations déjà appliquées (créée par EF Core)
```

| Base | À qui ? | Contenu |
|---|---|---|
| **`SecurityServer`** | Le **Security Server** | Les codes, puis plus tard les utilisateurs, les applis et les jetons |
| **Base de Caltech** | **L'appli Caltech** | Les étudiants, les classes… |

👉 Les deux bases sont **séparées** : l'appli Caltech ne lit jamais la base du Security Server. Le nom vient de la chaîne de connexion : `Database=SecurityServer`.

---

## 📋 La vraie table : AuthorizationCodes

**Une ligne = un code créé par `/authorize`.**

| Colonne | Type SQL Server | Rôle |
|---|---|---|
| `Id` | `uniqueidentifier` | Clé technique (`Guid`), inutile au code métier |
| `CodeHash` | `varbinary(32)`, **unique** | **Empreinte** SHA-256 du code, jamais le code en clair |
| `ClientId` | `nvarchar(100)` | L'appli, par exemple `caltech-web` |
| `RedirectUri` | `nvarchar(2048)` | L'adresse de retour exacte |
| `CodeChallenge` | `nvarchar(43)` | Le challenge PKCE S256 |
| `Scope` | `nvarchar(1000)` | Les scopes, par exemple `openid dossier.read` |
| `Nonce` | `nvarchar(255)`, **peut être vide** | À remettre dans l'ID token |
| `Subject` | `nvarchar(255)` | **Qui** s'est connecté (`dev-user` en local) |
| `AuthTime` | `datetimeoffset` | **Quand** il s'est connecté |
| `Amr` | `nvarchar(100)` | **Comment** il s'est connecté |
| `Acr` | `nvarchar(50)` | Le **niveau** de connexion atteint |
| `ExpiresAt` | `datetimeoffset` | Création + 60 secondes |
| `ConsumedAt` | `datetimeoffset`, **peut être vide** | Vide tant que le code n'a pas servi |

> [!info] Pourquoi l'empreinte en octets et pas en texte ?
> Par défaut, SQL Server **ignore la différence entre majuscules et minuscules** quand il compare du texte. Or deux empreintes en Base64Url peuvent ne différer **que par la casse**. En octets (`varbinary`), la comparaison est **exacte**.

> [!tip] L'index unique sur CodeHash
> Il sert deux fois : `/token` retrouve le code **très vite**, et la base refuse **deux codes identiques**.

👉 Il n'y a **aucune clé étrangère** : `ClientId` et `Subject` sont du **texte**, car les applis et les utilisateurs **ne sont pas encore en base**.

---

## 🧩 Les tables prévues

> [!warning] Proposition
> Seule `AuthorizationCodes` existe. Les trois autres tables sont **une proposition du 2 décembre 2026**, à valider avec l'équipe dans les stories concernées.

```mermaid
erDiagram
  Users ||--o{ AuthorizationCodes : "se connecte"
  Users ||--o{ Tokens : "possede"
  Tokens ||--|{ RefreshTokens : "renouvelle"
  Users {
    guid Id PK "devient le sub"
    string Email UK "peut changer"
    string PasswordHash "Argon2id ou bcrypt"
    string Roles "admin, etudiant"
  }
  AuthorizationCodes {
    guid Id PK "reelle - DEV-07"
    bytes CodeHash UK "empreinte du code"
    guid UserId FK "aujourd'hui Subject"
    string ClientId "appli"
    datetime ExpiresAt "creation + 60 s"
    datetime ConsumedAt "code utilise"
  }
  Tokens {
    guid Id PK "une connexion"
    guid UserId FK "user_id"
    string ClientId "app_id"
    string Scope "repris du code"
    datetime IssuedAt "issued_at"
    datetime ExpiresAt "expires_at, fixe"
    datetime RevokedAt "revoque la connexion"
  }
  RefreshTokens {
    guid Id PK "un jeton"
    guid TokenId FK "sa connexion"
    bytes TokenHash UK "empreinte du jeton"
    datetime CreatedAt "creation"
    datetime ReplacedAt "remplace"
  }
```

👉 Le schéma n'affiche que les colonnes utiles aux liens. `AuthorizationCodes` garde aussi toutes ses autres colonnes.

| Table | Une ligne = | Story |
|---|---|---|
| **`Users`** | Un utilisateur | Connexion réelle (DEV-16) et gestion des utilisateurs |
| **`AuthorizationCodes`** | Un code temporaire | **DEV-07**, déjà là |
| **`Tokens`** | **Une connexion** d'un utilisateur à une appli | DEV-08 |
| **`RefreshTokens`** | **Un refresh token** de cette connexion | DEV-08 |

---

## 🔁 Exemple pour Alice

| Moment | `AuthorizationCodes` | `Tokens` | `RefreshTokens` |
|---|---|---|---|
| `/authorize` | Code K55 créé | — | — |
| `/token` | K55 : `ConsumedAt` rempli | Connexion **C1** : Alice, `caltech-web`, fin le 15 décembre | **R1** → C1 |
| Renouvellement | — | **C1 ne change pas** | R1 remplacé, **R2** → C1 |
| R1 réutilisé | — | 🚨 C1 **révoquée** : R2 ne marche plus | — |
| K55 supprimé (nettoyage) | La ligne disparaît | **C1 continue** | — |

---

## 🧠 Les choix et leur pourquoi

| Choix | Pourquoi |
|---|---|
| **`Users.Id` = le `sub`** dans les jetons | L'email peut **changer**, le `sub` ne doit **jamais** changer. Un `Guid` n'affiche pas l'email dans tous les JWT |
| **`Subject` deviendra `UserId`** | Quand `Users` existera, une **migration** ajoutera la clé étrangère |
| **`Tokens` = une connexion** | Utilisateur, appli, scope et date de fin sont écrits **une seule fois**, pas à chaque renouvellement |
| **`RefreshTokens` à part** | À chaque renouvellement, on ajoute seulement une **empreinte** |
| **On ne stocke pas l'access token** | L'API le vérifie avec sa **signature**, sans base |
| **Aucun lien entre le code et les jetons** | Le code est **temporaire**. Un jeton qui pointerait vers lui empêcherait de le supprimer |
| **`UserId` dans le code et dans `Tokens`** | Ce n'est pas un doublon inutile : le code en a besoin **pendant 60 secondes**, et la connexion **après la suppression du code** |
| **`ExpiresAt` de `Tokens` fixe** | Pour un front dans le navigateur, un renouvellement ne doit **jamais prolonger** la durée de départ |

> [!example] Le post-it et la punaise
> Une donnée **temporaire** est un post-it : on doit pouvoir l'arracher sans rien casser. C'est donc **le post-it qui pointe vers le tableau**, jamais l'inverse. **Règle :** une ligne temporaire peut pointer vers une ligne durable, mais **pas l'inverse**.

> [!info] Tokens ou RefreshTokens ?
> Le sujet demande une table **`Tokens`** avec au minimum `id`, `user_id`, `app_id`, `issued_at` et `expires_at`. Dans cette proposition, ce sont exactement les colonnes de la **connexion**.

---

## ⚠️ Pièges

| Symptôme | Cause | Solution |
|---|---|---|
| SQL Server refuse de créer une clé étrangère avec suppression en cascade (erreur **1785**) | Supprimer un utilisateur atteindrait la même table **par deux chemins** | Pas de cascade sur l'un des deux liens |
| On ne peut pas supprimer un vieux code | Une autre table pointe vers lui | Ne pas pointer vers une donnée temporaire |
| Une fuite de la base permet de créer des jetons | Refresh tokens stockés **en clair** | Garder seulement leur **empreinte**, comme pour le code |

---

## 📍 État actuel

État au 2 décembre 2026 :

| Élément | Statut |
|---|---|
| Table `AuthorizationCodes` et sa migration | **rédigé** (DEV-07) |
| Table `Users`, et passage de `Subject` à `UserId` | **non démarré** |
| Tables `Tokens` et `RefreshTokens` | **non démarré** (DEV-08) |
| Table `Applications` (remplace `securityserver.json`) | **non démarré** (DEV-13) |
| Nettoyage des anciens codes | **non démarré** |

---

## 🔗 Liens

- [[04 OAuth2 — les règles des normes sur le code]] — pourquoi garder ou supprimer un code utilisé
- [[04 Concevoir le modèle de données]] — relations, normalisation et index
- [[02 Migrations et dotnet ef]] — créer la migration quand ces tables arriveront
- [[06 Authentification et autorisation]] — le refresh token côté ASP.NET Core

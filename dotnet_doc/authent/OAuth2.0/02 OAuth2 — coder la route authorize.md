---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/auth
  - sujet/securite
  - sujet/architecture
  - statut/a-jour
aliases:
  - AuthorizeService
  - Route authorize
cree: 2026-12-01
maj: 2026-12-02
---

# OAuth2 — coder la route authorize

> [!abstract] En une phrase
> `GET /authorize` vérifie la demande **dans un ordre précis**, crée un **code aléatoire à usage unique**, ne garde que son **empreinte**, puis redirige vers le front avec le code et le `state`. À lire avant : [[01 OAuth2 — le parcours avec PKCE]].

> [!note] Exemple réel
> Le code vient du **Security Server** (repo `MUSC-API`), hébergé dans **Azure Functions**. Les extraits sont raccourcis : `…` remplace le code passé.

---

## 🧱 Qui fait quoi

```mermaid
flowchart TD
    N["🌐 GET /authorize"] --> FN["Functions : Authorize<br/>HTTP seulement"]
    FN -->|AuthorizeRequest| S["Application : AuthorizeService<br/>toutes les règles"]
    S -->|AuthorizeResult| FN
    S --> I["Application : les interfaces"]
    INF["Infrastructure : les implémentations"] -.->|implémente| I
    S --> D["Domain : AuthorizationCode, ClientApplication"]
```

| Couche | Fichier | Rôle |
|---|---|---|
| **Domain** | `ClientApplication`, `AuthorizationCode` | Les données, **aucune dépendance** |
| **Application** | `AuthorizeRequest`, `AuthorizeResult`, `AuthenticatedUser` | Ce qui entre, ce qui sort, l'utilisateur connecté |
| **Application** | `IClientRepository`, `IUserSession`, `IAuthorizationCodeRepository` | Les **interfaces** : quoi faire, sans dire comment |
| **Application** | `AuthorizeService`, `OpaqueToken` | Les règles, et la création du code |
| **Infrastructure** | `ConfigClientRepository`, `DevelopmentUserSession`, `NoUserSession`, `EfAuthorizationCodeRepository` | Les **implémentations** |
| **Functions** | `Authorize`, `Program.cs` | La route HTTP et le câblage |

👉 Dans ce projet, les interfaces sont rangées dans `Application`, sans projet `.Contracts` à part. La règle reste la même : `Application` ne connaît **jamais** `Infrastructure`, voir [[01 Clean architecture en couches]].

---

## 🚦 L'ordre des contrôles

**L'ordre compte** : tant que le client et la `redirect_uri` ne sont pas vérifiés, on ne redirige **jamais**.

```mermaid
flowchart TD
    R["Demande reçue"] --> A{"client_id et redirect_uri<br/>connus ?"}
    A -->|non| E["400 : page d'erreur<br/>aucune redirection"]
    A -->|oui| U{"Utilisateur connecté ?"}
    U -->|non| L["Connexion demandée"]
    U -->|oui| V{"response_type, PKCE,<br/>nonce et scope valides ?"}
    V -->|non| X["302 : error + state"]
    V -->|oui| C["Crée le code,<br/>stocke son empreinte"]
    C --> OK["302 : code + state"]
```

> [!warning] Open redirect
> Si on redirigeait vers une adresse **non vérifiée**, un lien du Security Server pourrait envoyer l'utilisateur sur un site pirate, et même lui donner le code. C'est la faille **open redirect**.

> [!info] Pourquoi vérifier la connexion avant PKCE ?
> Même une redirection d'**erreur** peut servir au phishing. La **RFC 9700** (§4.11.2) demande donc d'authentifier l'utilisateur **avant** toute redirection.

```csharp
// SecurityServer.Application/Authorization/AuthorizeService.cs
var client = request.ClientId is null ? null : await clients.FindAsync(request.ClientId, ct);
if (client is null)
    return new AuthorizeResult.ErrorPage("unknown_client");
if (request.RedirectUri is null || !client.RedirectUris.Contains(request.RedirectUri, StringComparer.Ordinal))
    return new AuthorizeResult.ErrorPage("unregistered_redirect_uri");

var user = await session.GetCurrentUserAsync(ct);
if (user is null)
    return new AuthorizeResult.SignInRequired();

if (Validate(request, client) is { } error)
    return new AuthorizeResult.Redirect(…, error.Code);
```

| Code | Pourquoi |
|---|---|
| `StringComparer.Ordinal` | L'adresse doit être **strictement identique** : un `/` en plus à la fin suffit pour être refusé |
| `ErrorPage("unknown_client")` | La raison sert **aux logs**, elle n'est jamais affichée |
| `SignInRequired` | Pas d'utilisateur, **pas de code** |
| `is { } error` | « Si le résultat n'est pas `null`, range-le dans `error` » |

### Les trois réponses possibles

`AuthorizeResult` joue le même rôle que le `Result` de [[03 Résultat d'un cas d'usage (Result)]] : le service dit **ce qui s'est passé**, sans connaître HTTP.

| Résultat | Réponse HTTP |
|---|---|
| `ErrorPage` | `400` et une page d'erreur, **sans redirection** |
| `SignInRequired` | `503` provisoire, en attendant la page de connexion |
| `Redirect` | `302` vers le front, avec un **code** ou une **erreur** |

> [!info] Définition — `sealed` et `abstract`
> `AuthorizeResult` est **`abstract`** : on ne peut pas le créer directement, il sert de base. Ses trois réponses sont **`sealed`** : on ne peut pas en hériter.

---

## ✅ Vérifier PKCE, le nonce et les scopes

```csharp
// RFC 7636 section 4.3: a missing method means "plain", so it is refused too.
if (request.CodeChallengeMethod != "S256")
    return new("invalid_request", "code_challenge_method must be S256");
if (!IsS256Challenge(request.CodeChallenge))
    return new("invalid_request", "A valid S256 code_challenge is required");

private static bool IsS256Challenge(string? value) =>
    value is { Length: CodeChallengeLength } && value.All(c => char.IsAsciiLetterOrDigit(c) || c is '-' or '_');
```

| Code | Pourquoi |
|---|---|
| `!= "S256"` | Refuse `plain`, **et aussi** une méthode absente |
| `CodeChallengeLength` (43) | SHA-256 donne 32 octets, donc **toujours 43 caractères** en Base64Url sans `=` |
| `IsAsciiLetterOrDigit(c) \|\| c is '-' or '_'` | Les **seuls** caractères possibles en Base64Url |

| Problème | Erreur renvoyée au front |
|---|---|
| Paramètre connu envoyé **plusieurs fois** | `invalid_request` |
| `response_type` absent | `invalid_request` |
| `response_type` différent de `code` | `unsupported_response_type` |
| PKCE absent ou invalide | `invalid_request` |
| `nonce` de plus de 255 caractères (limite choisie pour le stockage) | `invalid_request` |
| `openid` absent, ou scope non autorisé pour ce client | `invalid_scope` |

---

## 🎲 Créer le code et garder son empreinte

```csharp
// SecurityServer.Application/Security/OpaqueToken.cs
public static string Generate() => Base64Url.EncodeToString(RandomNumberGenerator.GetBytes(SizeInBytes));

public static string Hash(string token) => Base64Url.EncodeToString(SHA256.HashData(Encoding.UTF8.GetBytes(token)));
```

| Code | Pourquoi |
|---|---|
| `SizeInBytes` (32) | 32 **octets**, soit **256 bits** d'aléatoire : impossible à deviner en pratique |
| `RandomNumberGenerator` | Le générateur **cryptographique** (jamais `Random`, prévisible) |
| `Hash(…)` | Donne toujours la **même empreinte** pour le même code : `/token` pourra donc le retrouver |

👉 Le **code** part chez le front, et le serveur ne garde que son **empreinte**. Le choix de SHA-256 plutôt que BCrypt est expliqué dans [[10 Lien d'accès par email (jeton à durée limitée)]].

Ce qui est stocké avec l'empreinte (`AuthorizationCode`) :

| Donnée | Rôle |
|---|---|
| `ClientId`, `RedirectUri` | `/token` devra recevoir **les mêmes** |
| `CodeChallenge` | Vérifier PKCE dans `/token` |
| `Scope`, `Nonce` | Préparer les jetons |
| `Subject`, `AuthTime`, `Amr`, `Acr` | **Qui** s'est connecté, **quand** et **comment** |
| `ExpiresAt` | Fin de validité (60 s) |
| `ConsumedAt` | `null` = pas encore utilisé ; sinon, la date d'utilisation |

> [!tip] Pas de `CodeChallengeMethod` en stockage
> Seul `S256` est accepté : la méthode est **toujours la même**, la stocker ne servirait à rien.

---

## ♻️ L'usage unique

Deux demandes peuvent arriver **en même temps** avec le même code. Une seule doit réussir : l'opération doit être **atomique**, c'est-à-dire faite **d'un seul coup**.

```csharp
// SecurityServer.Infrastructure/Authorization/EfAuthorizationCodeRepository.cs
int updatedRows = await db.AuthorizationCodes
    .Where(c => c.CodeHash == codeHash && c.ConsumedAt == null && c.ExpiresAt > now)
    .ExecuteUpdateAsync(update => update.SetProperty(c => c.ConsumedAt, (DateTimeOffset?)now), ct);
return updatedRows == 1;
```

| Code | Pourquoi |
|---|---|
| Le `Where` | Ne garde que le code **connu**, **pas encore utilisé** et **pas expiré** |
| `ExecuteUpdateAsync` | Vérifie **et** marque le code en **une seule requête SQL** : c'est la base qui laisse passer un seul appel |
| `updatedRows == 1` | **0 ligne** modifiée veut dire que le code est refusé, ou que quelqu'un est passé avant |

👉 C'est `/token` qui appellera `TryConsumeAsync`. Un code utilisé **n'est pas supprimé tout de suite**, pour pouvoir détecter qu'on essaie de le **rejouer**, voir [[04 OAuth2 — les règles des normes sur le code]].

> [!note] Mis à jour le 2 décembre 2026
> La première version gardait les codes en mémoire (`InMemoryAuthorizationCodeRepository`, avec `TryUpdate`). Elle a été remplacée par EF Core et SQL Server : les codes survivent au redémarrage et sont partagés entre serveurs.

---

## 🌐 L'endpoint : du HTTP et rien d'autre

`Authorize` lit l'URL, appelle le service et traduit sa réponse en HTTP. **Aucune règle métier** ici : on pourra changer d'hébergement sans réécrire le service.

```csharp
// SecurityServer.Functions/functions/Authorize.cs
headers.CacheControl = "no-store";
headers["Referrer-Policy"] = "no-referrer";
headers.ContentSecurityPolicy = "default-src 'none'; frame-ancestors 'none'";
headers.XFrameOptions = "DENY";

string? Single(string name) => query[name] is [{ Length: > 0 } value] ? value : null;
```

| Code | Pourquoi |
|---|---|
| `no-store` | La réponse, qui peut contenir le code, n'est **pas mise en cache** |
| `no-referrer` | L'adresse de nos pages ne part pas dans l'en-tête `Referer` |
| `frame-ancestors 'none'` et `DENY` | Aucun site ne peut afficher la page dans un cadre (***clickjacking***) |
| `Single(…)` | Un paramètre vide ou envoyé **plusieurs fois** devient `null`. Les doublons sont aussi signalés au service |
| Des textes fixes dans les pages | Aucune valeur de l'URL n'est affichée : pas de faille **XSS** |

> [!warning] Ne jamais logger la redirection
> En cas de succès, `Redirect.Location` contient **le code en clair**. On écrit seulement la **raison d'un refus** dans les logs.

---

## 🔌 Brancher les classes

```csharp
// SecurityServer.Functions/Program.cs
bool isDevelopment = Environment.GetEnvironmentVariable("AZURE_FUNCTIONS_ENVIRONMENT") == "Development";
builder.Services.AddPersistence();
builder.Services.AddAuthorizationFlow(isDevelopment);
```

```csharp
// SecurityServer.Infrastructure/Authorization/AuthorizationDependencyInjection.cs
services.AddSingleton<IClientRepository, ConfigClientRepository>();
if (isDevelopment)
    services.AddSingleton<IUserSession, DevelopmentUserSession>();
else
    services.AddSingleton<IUserSession, NoUserSession>();
services.AddScoped<AuthorizeService>();
```

| Code | Pourquoi |
|---|---|
| `AddPersistence()` | Enregistre le `DbContext` et `EfAuthorizationCodeRepository` |
| `AddAuthorizationFlow(…)` | Tout le câblage de `/authorize` est rangé **dans Infrastructure** : `Program.cs` reste court |
| `NoUserSession` | Hors du poste de dev, **personne n'est connecté** : `/authorize` ne donne jamais de code, au lieu de connecter tout le monde avec un faux utilisateur |
| `AddScoped<AuthorizeService>` | Il utilise le `DbContext`, qui est **scoped** : un singleton garderait le même `DbContext` pour toutes les requêtes |

👉 La différence entre `AddSingleton` et `AddScoped` est expliquée dans [[02 Injection de dépendances en .NET]].

---

## 🧪 Essayer en local

Le plus simple, avec seulement **Docker Desktop** (détails dans le `README.md` du repo) :

1. Créer le fichier `.env` comme le décrit le `README.md`.
2. Lancer `docker compose up -d --build` : SQL Server démarre, les migrations s'appliquent, puis l'API démarre sur le port **7071**.
3. Dans un terminal, appeler la route :

```bash
curl.exe -i "http://localhost:7071/authorize?client_id=caltech-web&redirect_uri=https%3A%2F%2Fcaltech.example%2Fcallback&response_type=code&scope=openid&state=abc&nonce=n1&code_challenge=E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM&code_challenge_method=S256"
```

| Ce qu'on change | Réponse attendue |
|---|---|
| Rien | `302` avec `code=…&state=abc` |
| `S256` → `plain` | `302` avec `error=invalid_request` et `state=abc` |
| `caltech-web` → `inconnu` | `400`, **sans** en-tête `Location` |

> [!question] À confirmer
> Cet essai n'a **pas encore été fait** avec le vrai serveur : ce sont les réponses **attendues** d'après le code.

> [!tip] Sans Docker pour l'API, pour déboguer
> Copier `local.settings.example.json` sous le nom `local.settings.json` (ignoré par git) dans `SecurityServer.Functions`, et y mettre le mot de passe du `.env`. Lancer seulement la base avec `docker compose up -d db`, puis `docker compose run --rm migrations`, puis `func start`.

> [!tip] Le port change avec l'IDE
> `func start` utilise le port **7071** par défaut. Le profil de lancement du projet utilise le **7263**, voir [[03 launchSettings et profils de lancement]].

---

## 🔗 Liens

- [[01 OAuth2 — le parcours avec PKCE]] — à quoi sert chaque paramètre
- [[03 OAuth2 — pièges et limites]] — ce qui est provisoire dans ce code
- [[03 Gherkin avec Reqnroll]] — comment ce code est testé
- [[02 Injection de dépendances en .NET]] — `AddSingleton` ou `AddScoped`
- [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700) — les bonnes pratiques de sécurité d'OAuth2

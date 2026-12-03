---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/auth
  - sujet/securite
  - statut/a-jour
aliases:
  - Authentification
  - JWT
  - Active Directory
  - LDAP
cree: 2026-10-26
maj: 2026-10-26
---

# Authentification et autorisation

> [!abstract] En une phrase
> **S'authentifier**, c'est prouver **qui on est** (l'annuaire vérifie le mot de passe, l'API donne un **jeton**). **Être autorisé**, c'est avoir **le droit** de faire une action (les **rôles**). Une API sûre donne à chacun **le minimum de droits** nécessaires. À lire avant : [[02 Garder les secrets hors du repo]].

> [!note] Complété le 26 octobre 2026
> Note ajoutée à partir de la grille d'évaluation API (critère **API-03 Authentification & sécurité** : « mise en place de l'authentification (**annuaire**) et du contrôle des accès »). C'est l'approche de Metrix (connexion par Active Directory, rôles dans le JWT, refresh token).

---

## 🎯 Ce que la grille regarde

| Niveau | La sécurité, c'est… |
|---|---|
| En cours (9) | authentification **fonctionnelle**, **sans gestion fine** des accès |
| Acquis (15) | authentification **+ contrôle des accès** |
| Maîtrisé (20) | sécurité **robuste** : **rôles**, **jetons**, **moindre privilège** |

---

## 🔁 Le parcours complet

> [!example] Le badge à l'accueil
> À l'accueil, tu montres ta **carte d'identité** (l'annuaire vérifie ton mot de passe). On te donne un **badge** (le jeton) valable 15 minutes, avec ta **couleur** dessus (ton rôle). Ensuite, chaque porte regarde **seulement le badge** : elle ne rappelle pas l'accueil.

```mermaid
sequenceDiagram
    participant C as Client (app Android)
    participant API as MonApi
    participant AD as Annuaire (Active Directory)
    C->>API: POST /api/v1/auth/login (login + mot de passe)
    API->>AD: le mot de passe est-il bon ?
    AD-->>API: oui
    API-->>C: access token (JWT, 15 min) + refresh token
    C->>API: GET /api/v1/orders (Authorization: Bearer …)
    API->>API: jeton valide ? rôle suffisant ?
    API-->>C: 200 OK, ou 401 / 403
```

| Étape | Mot technique |
|---|---|
| Vérifier le mot de passe | **Authentification** |
| Donner un badge | Émettre un **JWT** (*access token*) |
| Vérifier le badge à chaque porte | Le middleware **JwtBearer** |
| Vérifier la couleur du badge | **Autorisation** (`[Authorize(Roles = …)]`) |

---

## 🏢 1. S'authentifier par l'annuaire (LDAP)

L'API ne stocke **aucun mot de passe** : c'est l'**annuaire** de l'entreprise (Active Directory) qui les connaît. L'API lui parle en **LDAP**, avec le paquet `System.DirectoryServices.Protocols`.

On fait **deux connexions** (*binds*) :

```mermaid
flowchart TD
    A["1️⃣ Bind avec le compte de service"] --> B["Chercher l'utilisateur<br/>par son login"]
    B -->|0 ou plusieurs résultats| X["❌ refus (401)"]
    B -->|exactement 1| C["2️⃣ Bind avec le DN trouvé<br/>et le mot de passe saisi"]
    C -->|code 49| X
    C -->|ok| OK["✅ utilisateur authentifié"]
```

```csharp
// MonApi.Directory/LdapDirectoryService.cs (projet-feuille, comme MonApi.Zabbix)
public DirectoryUser? Authenticate(string username, string password)
{
    // Mot de passe vide = « bind anonyme », que certains annuaires acceptent : on refuse avant.
    if (string.IsNullOrWhiteSpace(username) || string.IsNullOrEmpty(password))
        return null;

    using LdapConnection connection = CreateConnection();

    // 1) Le compte de service cherche l'utilisateur (comptes activés seulement).
    connection.Bind(new NetworkCredential(_options.BindDn, _options.BindPassword));
    var request = new SearchRequest(
        _options.UserSearchBase,
        $"(&(objectClass=user)(sAMAccountName={LdapFilter.Escape(username)})" +
        "(!(userAccountControl:1.2.840.113556.1.4.803:=2)))",
        SearchScope.Subtree,
        "distinguishedName", "mail");
    var response = (SearchResponse)connection.SendRequest(request);
    if (response.Entries.Count != 1)
        return null;

    SearchResultEntry entry = response.Entries[0];

    // 2) On vérifie le mot de passe en se connectant AVEC le compte trouvé.
    try
    {
        connection.Bind(new NetworkCredential(entry.DistinguishedName, password));
    }
    catch (LdapException exception) when (exception.ErrorCode == 49) // 49 = mauvais identifiants
    {
        return null;
    }

    return new DirectoryUser(username, entry.Attributes["mail"]?[0] as string);
}

private LdapConnection CreateConnection()
{
    var connection = new LdapConnection(new LdapDirectoryIdentifier(_options.Host, _options.Port))
    {
        AuthType = AuthType.Basic,
    };
    connection.SessionOptions.ProtocolVersion = 3;
    connection.SessionOptions.SecureSocketLayer = true; // LDAPS (port 636) : le mot de passe ne circule jamais en clair
    return connection;
}
```

| Code | Pourquoi |
|---|---|
| Refus d'un mot de passe vide | Un bind **sans mot de passe** peut réussir en **anonyme** : sans ce test, n'importe qui se connecterait |
| Bind avec le **compte de service** | Il a seulement le droit de **lire** l'annuaire (**moindre privilège**). Son mot de passe est dans les user-secrets |
| `LdapFilter.Escape(username)` | Échappe `*`, `(`, `)`, `\` : sinon un login `*` ferait une **injection LDAP** |
| `userAccountControl…:=2` exclu | Les comptes **désactivés** dans l'annuaire ne peuvent plus se connecter |
| `Count != 1` | **Zéro** résultat = inconnu, **plusieurs** = ambigu : dans les deux cas, on refuse |
| Bind avec le **DN** de l'utilisateur | C'est l'annuaire qui vérifie le mot de passe : l'API ne le voit que le temps de l'appel |
| `when (ErrorCode == 49)` | Seul « mauvais identifiants » devient un refus. Une **autre** erreur (annuaire injoignable) remonte et devient un **503** |
| `SecureSocketLayer = true` | **LDAPS** : la connexion est chiffrée |

> [!warning] Un seul message pour tous les échecs
> Login inconnu ou mauvais mot de passe : **même** `401`, **même** message. Sinon un attaquant peut **deviner** quels comptes existent (**énumération**). Voir les codes d'erreur dans [[03 Résultat d'un cas d'usage (Result)]].

> [!warning] LDAP dans Docker
> Sous Linux, `System.DirectoryServices.Protocols` a besoin de la bibliothèque **OpenLDAP** (`libldap`) dans l'image. Sans elle, l'API plante au premier login dans le conteneur alors qu'elle marche sur Windows.

---

## 🎫 2. Le jeton (JWT)

Un **JWT** est un texte **signé** par l'API, qui contient des **claims** : l'identifiant de l'utilisateur, son rôle, la date d'expiration. Signé = **impossible à modifier** sans la clé.

### Le fabriquer

```csharp
var claims = new List<Claim>
{
    new(JwtRegisteredClaimNames.Sub, user.Id.ToString()),
    new(ClaimTypes.Role, user.Role.ToString()), // "Admin" ou "User"
};
var credentials = new SigningCredentials(
    new SymmetricSecurityKey(Encoding.UTF8.GetBytes(_options.Key)), SecurityAlgorithms.HmacSha256);
var token = new JwtSecurityToken(
    _options.Issuer, _options.Audience, claims,
    expires: _timeProvider.GetUtcNow().UtcDateTime.AddMinutes(15),
    signingCredentials: credentials);
return new JwtSecurityTokenHandler().WriteToken(token);
```

### Le vérifier (`Program.cs`)

```csharp
builder.Services
    .AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            ValidIssuer = jwt.Issuer,
            ValidAudience = jwt.Audience,
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwt.Key)),
            ClockSkew = TimeSpan.Zero,
        };
    });
// …
app.UseAuthentication();
app.UseAuthorization();
```

| Code | Pourquoi |
|---|---|
| `ValidateIssuer` / `ValidateAudience` | Le jeton vient bien **de nous**, et il est fait **pour nous** |
| `ValidateLifetime` | Un jeton **expiré** est refusé |
| `ValidateIssuerSigningKey` | La **signature** est vérifiée : un jeton modifié est refusé |
| `ClockSkew = TimeSpan.Zero` | Par défaut, .NET tolère **5 minutes** de retard. Ici, 15 minutes = 15 minutes |
| `jwt.Key` | Au moins **32 caractères**, dans les **user-secrets**, jamais dans `appsettings.json` → [[02 Garder les secrets hors du repo]] |
| `UseAuthentication()` **avant** `UseAuthorization()` | On sait **qui** c'est avant de vérifier **ce qu'il a le droit** de faire |

---

## 🔄 3. Le refresh token

L'access token dure **15 minutes** : s'il est volé, il ne sert pas longtemps. Pour ne pas redemander le mot de passe toutes les 15 minutes, on donne aussi un **refresh token**, qui dure plus longtemps et sert **seulement** à obtenir un nouveau badge.

| Règle | Pourquoi |
|---|---|
| Stocké en base **haché**, jamais en clair | Une fuite de la base ne donne pas de jetons utilisables |
| **Rotation** : chaque refresh token ne sert **qu'une fois** | On en donne un nouveau à chaque renouvellement |
| Un jeton **déjà utilisé** qui revient → on **révoque toute la session** | C'est le signe qu'il a été **volé** (le voleur et le vrai utilisateur l'utilisent tous les deux) |
| On **revérifie l'annuaire** au renouvellement | Un compte désactivé perd sa session au prochain refresh |
| `POST /auth/logout` révoque le refresh token | La déconnexion est **réelle**, pas seulement côté app |

---

## 🚪 4. Contrôler les accès (autorisation)

```csharp
builder.Services.AddAuthorizationBuilder()
    .AddPolicy("AdminOnly", policy => policy.RequireRole("Admin"))
    // Fermé par défaut : toute route sans attribut exige un utilisateur connecté.
    .SetFallbackPolicy(new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build());
```

```csharp
[ApiController]
[Route("api/v1/hosts")]
[Authorize(Roles = "User,Admin")]           // lecture : tout utilisateur connecté
public class HostsController : ControllerBase
{
    [HttpGet]
    public Task<ActionResult<IReadOnlyList<HostDto>>> GetAll(CancellationToken cancellationToken) { … }

    [HttpDelete("{id:int}")]
    [Authorize(Policy = "AdminOnly")]        // suppression : admin seulement
    public Task<IActionResult> Delete(int id, CancellationToken cancellationToken) { … }
}

// Dans AuthController
[AllowAnonymous]                             // la seule porte ouverte : se connecter
[HttpPost("login")]
public Task<ActionResult<TokenResponse>> Login(LoginRequest request, CancellationToken cancellationToken) { … }
```

| Code | Pourquoi |
|---|---|
| `SetFallbackPolicy(...)` | Une route **oubliée** est quand même protégée : on part de **tout fermé** |
| `[Authorize(Roles = "User,Admin")]` | L'utilisateur doit avoir **l'un** de ces rôles |
| `[Authorize(Policy = "AdminOnly")]` | Une **politique** nommée : la règle est écrite **une fois**, dans `Program.cs` |
| `[AllowAnonymous]` | **Seulement** sur le login (et le refresh) |

### Le moindre privilège

Chacun a **juste** les droits dont il a besoin, **pas plus** :

| Qui | Droits |
|---|---|
| Rôle `User` | **Lire**, acquitter une alerte |
| Rôle `Admin` | Tout, y compris **créer / supprimer** |
| Compte de service de l'annuaire | **Lecture seule** sur une seule OU |
| Token de l'API tierce (Zabbix) | **Lecture seule** → [[05 Zabbix — les méthodes utilisées]] |
| Utilisateur de la base | Ses tables seulement, **jamais `root`** |

---

## 🛡️ 5. Les autres protections

```csharp
// Limiter les tentatives de connexion : 5 par minute
builder.Services.AddRateLimiter(options =>
{
    options.RejectionStatusCode = StatusCodes.Status429TooManyRequests;
    options.AddFixedWindowLimiter("login", limiter =>
    {
        limiter.PermitLimit = 5;
        limiter.Window = TimeSpan.FromMinutes(1);
    });
});
// …
app.UseRateLimiter();

// Sur la route de login
[EnableRateLimiting("login")]
```

| Protection | Contre quoi |
|---|---|
| **Limite de tentatives** sur le login | Essayer des milliers de mots de passe (**force brute**) |
| **HTTPS** partout | Un jeton lu sur le réseau |
| **CORS** limité aux origines connues | Un site pirate qui appelle l'API depuis le navigateur de la victime |
| Aucun **mot de passe** ni **jeton** dans les **logs** | Une fuite par les logs |
| **RGPD** : ne stocker que le **nécessaire** | Pas de mot de passe en base (c'est l'annuaire), pas de données inutiles |

---

## 🔗 Liens

- [[02 Garder les secrets hors du repo]] — la clé JWT et le mot de passe du compte de service
- [[05 Concevoir des endpoints REST]] — 401 et 403
- [[03 Résultat d'un cas d'usage (Result)]] — un seul code d'erreur pour un login raté
- [[Grille API]] — le critère API-03

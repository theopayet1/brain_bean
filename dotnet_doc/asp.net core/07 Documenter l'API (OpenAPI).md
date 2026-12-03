---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/documentation
  - sujet/api-rest
  - statut/a-jour
aliases:
  - OpenAPI
  - Swagger
  - Documentation de l'API
cree: 2026-10-26
maj: 2026-10-26
---

# Documenter l'API (OpenAPI)

> [!abstract] En une phrase
> **OpenAPI** est un fichier JSON qui décrit **toutes les routes** de l'API : ce qu'elles attendent, ce qu'elles renvoient, les codes d'erreur. On le **génère depuis le code** (commentaires `///` et attributs), on l'**enrichit d'exemples**, et on le **partage** avec ceux qui appellent l'API : c'est le **contrat**. À lire avant : [[00 ASP.NET Core]] et [[05 Concevoir des endpoints REST]].

> [!note] Complété le 26 octobre 2026
> Note ajoutée à partir de la grille d'évaluation API (critère **API-06 Documentation de l'API**).

---

## 🎯 Ce que la grille regarde

| Niveau | La documentation est… |
|---|---|
| En cours (9) | **partielle** |
| Acquis (15) | **claire et à jour** |
| Maîtrisé (20) | **complète**, avec des **exemples**, et un **contrat d'API partagé** |

---

## 🧩 Les mots à connaître

| Mot | Ce que c'est |
|---|---|
| **OpenAPI** | Le **format standard** de description d'une API (un fichier `openapi.json`) |
| **Swagger UI** / **Scalar** | Une **page web** générée à partir de ce fichier, pour lire et **tester** les routes |
| **Swashbuckle** | Le paquet .NET qui génère le document **et** Swagger UI |
| **`Microsoft.AspNetCore.OpenApi`** | Le générateur **intégré** à .NET (`AddOpenApi()`), sans page web |
| **Contrat d'API** | Le fichier OpenAPI **partagé** : le front et le back se mettent d'accord dessus |

```mermaid
flowchart TD
    CODE["📝 Controllers + DTO<br/>commentaires /// et attributs"] -->|génération| DOC["📄 openapi.json<br/>le contrat"]
    DOC --> UI["🖥️ Swagger UI / Scalar<br/>tester à la main"]
    DOC --> REPO["📦 Versionné dans le repo<br/>partagé avec l'app Android"]
    DOC --> GEN["⚙️ Génération de client<br/>(optionnel)"]
```

---

## ✍️ 1. Activer les commentaires XML

Les commentaires `///` du code sont la **source** de la documentation. Il faut d'abord demander au compilateur de les **exporter** :

```xml
<!-- MonApi.Api.csproj, et MonApi.Application.Contracts.csproj (là où sont les DTO) -->
<PropertyGroup>
  <GenerateDocumentationFile>true</GenerateDocumentationFile>
  <NoWarn>$(NoWarn);1591</NoWarn>
</PropertyGroup>
```

| Code | Pourquoi |
|---|---|
| `GenerateDocumentationFile` | Crée un fichier `MonApi.Api.xml` à côté de la DLL, avec tous les `///` |
| `NoWarn 1591` | Sinon, **chaque** classe publique sans `///` lève un warning |
| Aussi dans `Application.Contracts` | Les **DTO** y vivent : sans ça, leurs propriétés ne sont pas documentées |

Puis on branche ce fichier sur le générateur :

```csharp
// Avec Swashbuckle (AddSwaggerGen)
builder.Services.AddSwaggerGen(options =>
{
    options.SwaggerDoc("v1", new OpenApiInfo { Title = "MonApi", Version = "v1" });
    options.IncludeXmlComments(Path.Combine(AppContext.BaseDirectory, "MonApi.Api.xml"));
    options.IncludeXmlComments(Path.Combine(AppContext.BaseDirectory, "MonApi.Application.Contracts.xml"));
});
```

> [!info] Avec le générateur intégré
> Depuis **.NET 10**, `AddOpenApi()` lit **tout seul** les commentaires `///` dès que `GenerateDocumentationFile` est activé.

---

## 🧾 2. Documenter chaque route

```csharp
/// <summary>Crée une commande pour l'utilisateur connecté.</summary>
/// <remarks>Le prix de chaque ligne est figé au moment de la commande.</remarks>
/// <param name="request">Les produits et leurs quantités.</param>
/// <response code="201">La commande créée. Le header <c>Location</c> donne son adresse.</response>
/// <response code="400">Une quantité est nulle ou négative.</response>
/// <response code="409">Un produit n'est plus en stock (<c>orders.out_of_stock</c>).</response>
[HttpPost]
[ProducesResponseType<OrderDto>(StatusCodes.Status201Created)]
[ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
[ProducesResponseType<ProblemDetails>(StatusCodes.Status409Conflict)]
public async Task<ActionResult<OrderDto>> Create(CreateOrderRequest request, CancellationToken cancellationToken)
```

| Code | Pourquoi |
|---|---|
| `<summary>` | Le **titre** de la route dans Swagger |
| `<remarks>` | La **règle métier** utile à connaître pour l'appeler |
| `<param>` | Ce que contient chaque paramètre |
| `<response code="…">` | **Quand** chaque code arrive, et quel **code d'erreur** métier |
| `[ProducesResponseType<T>(…)]` | Le **type** du corps pour chaque code : Swagger affiche le bon schéma |

---

## 💡 3. Ajouter des exemples

Un exemple vaut mieux qu'une description. Swashbuckle lit la balise **`<example>`** des propriétés des DTO :

```csharp
/// <summary>Une ligne de commande.</summary>
public record OrderLineRequest
{
    /// <summary>Identifiant du produit.</summary>
    /// <example>3fa85f64-5717-4562-b3fc-2c963f66afa6</example>
    public Guid ProductId { get; init; }

    /// <summary>Quantité commandée, au moins 1.</summary>
    /// <example>2</example>
    [Range(1, 100)]
    public int Quantity { get; init; }
}
```

👉 Dans Swagger UI, le bouton **Try it out** est **pré-rempli** avec ces valeurs.

---

## 🔐 4. Le jeton dans Swagger

Pour tester les routes protégées depuis Swagger UI, on déclare le schéma **Bearer**. Vrai code de **Metrix** (`Program.cs`) :

```csharp
options.AddSecurityDefinition("Bearer", new OpenApiSecurityScheme
{
    Name = "Authorization",
    Description = "JWT Authorization header using the Bearer scheme. " +
                  "Collez uniquement le jeton, sans le préfixe \"Bearer\" : " +
                  "Swagger l'ajoute automatiquement.",
    In = ParameterLocation.Header,
    Type = SecuritySchemeType.Http,
    Scheme = "bearer",
    BearerFormat = "JWT"
});
```

👉 Un bouton **Authorize** apparaît : on colle le jeton reçu au login, et toutes les requêtes l'envoient.

> [!warning] Pas de Swagger en production
> La page de test donne la **carte complète** de l'API. Metrix ne l'expose que hors production (`if (!app.Environment.IsProduction())`). Le **fichier** OpenAPI, lui, est partagé autrement (étape 5).

---

## 🤝 5. Partager le contrat

« Contrat d'API **partagé** » : le fichier `openapi.json` ne reste pas caché dans l'API, il est **donné** à ceux qui l'appellent (l'app Android).

### Le générer au build et le versionner

```xml
<!-- MonApi.Api.csproj -->
<ItemGroup>
  <PackageReference Include="Microsoft.Extensions.ApiDescription.Server" Version="10.0.12" />
</ItemGroup>
<PropertyGroup>
  <OpenApiDocumentsDirectory>$(MSBuildProjectDirectory)/../docs/api</OpenApiDocumentsDirectory>
</PropertyGroup>
```

| Code | Pourquoi |
|---|---|
| `Microsoft.Extensions.ApiDescription.Server` | À chaque `dotnet build`, écrit le document OpenAPI produit par `AddOpenApi()` dans un fichier |
| `OpenApiDocumentsDirectory` | Le range dans `docs/api/`, **dans le repo** |

> [!success] Pourquoi le commiter
> Le fichier est **versionné** : dans une merge request, on **voit** le changement de contrat (un champ renommé saute aux yeux), et l'équipe Android lit toujours la **bonne version**.

### Ce qu'on peut en faire côté client

| Usage | Outil |
|---|---|
| Lire le contrat | Swagger UI, Scalar, ou l'éditeur en ligne de Swagger |
| **Générer** les DTO et le client HTTP | `openapi-generator`, NSwag, Kiota |
| Vérifier que le front suit le contrat | Comparer les DTO Kotlin au fichier |

---

## 📚 6. Au-delà de Swagger

La compétence liée (B.03.C.06) demande aussi une documentation **lisible par un humain** :

| Document | Contenu |
|---|---|
| **README** de l'API | Lancer l'API, s'authentifier, la liste des routes, les codes d'erreur métier |
| **Diagrammes** (UML, Mermaid) | Séquence de connexion, modèle de données ([[04 Concevoir le modèle de données]]), déploiement |
| **Langue** | La grille de compétence demande le **français et l'anglais** : au moins le README dans les deux langues |

> [!tip] Metrix a déjà les diagrammes
> Le dossier de rendu de Metrix contient 14 diagrammes (cas d'utilisation, classes, séquences de connexion, déploiement…). Il suffit de les **relier** depuis le README.

---

## 🔗 Liens

- [[00 ASP.NET Core]] — OpenAPI, Scalar et Swagger UI
- [[05 Concevoir des endpoints REST]] — les codes HTTP à documenter
- [[06 Authentification et autorisation]] — le jeton à coller dans Swagger
- [[Grille API]] — le critère API-06

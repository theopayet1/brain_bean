---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/api-rest
  - sujet/architecture
  - statut/a-jour
aliases:
  - Endpoints REST
  - Conventions REST
  - Versioning d'API
cree: 2026-10-26
maj: 2026-10-26
---

# Concevoir des endpoints REST

> [!abstract] En une phrase
> Une API **REST** expose des **ressources** (des noms : `orders`, `users`) et utilise les **verbes HTTP** pour dire quoi en faire, et les **codes HTTP** pour dire comment ça s'est passé. Pour durer, elle est **versionnée** dès le départ. À lire avant : [[00 ASP.NET Core]] et [[03 Résultat d'un cas d'usage (Result)]].

> [!note] Complété le 26 octobre 2026
> Note ajoutée à partir de la grille d'évaluation API (critère **API-02 Conception des endpoints REST**).

---

## 🎯 Ce que la grille regarde

| Niveau | Les endpoints sont… |
|---|---|
| En cours (9) | fonctionnels, **conventions partielles** |
| Acquis (15) | **clairs et conformes** (verbes, codes HTTP) |
| Maîtrisé (20) | une API **cohérente**, **versionnée**, **pensée pour l'évolution** |

---

## 🧭 Des noms dans l'URL, des verbes dans la méthode

> [!example] La bibliothèque
> L'URL dit **quel rayon** (`/orders`) et **quel livre** (`/orders/42`). Le verbe dit **ce que tu fais** : regarder (`GET`), en déposer un nouveau (`POST`), le remplacer (`PUT`), le retirer (`DELETE`).

| Action | Verbe + route | Réponse si ça marche |
|---|---|---|
| Lister | `GET /api/v1/orders` | `200 OK` + la liste |
| Lire un élément | `GET /api/v1/orders/{id}` | `200 OK` + l'élément |
| Créer | `POST /api/v1/orders` | `201 Created` + l'élément + un header `Location` |
| Remplacer | `PUT /api/v1/orders/{id}` | `204 No Content` (ou `200` + l'élément) |
| Modifier en partie | `PATCH /api/v1/orders/{id}` | `204 No Content` |
| Supprimer | `DELETE /api/v1/orders/{id}` | `204 No Content` |
| Sous-ressource | `GET /api/v1/users/{id}/orders` | `200 OK` + les commandes de cet utilisateur |
| Action métier | `POST /api/v1/orders/{id}/cancel` | `204 No Content` |

> [!failure] Ce qui n'est pas REST
> - Un **verbe** dans l'URL : `/getOrders`, `/deleteOrder/5`.
> - Un `GET` qui **modifie** quelque chose (un robot ou un navigateur peut le rejouer).
> - Répondre **`200` à tout**, avec l'erreur cachée dans le corps. C'est ce que fait Zabbix, et c'est un piège pour qui l'appelle : voir [[05 Zabbix — les méthodes utilisées]].

### Les conventions de nommage

| Règle | Exemple |
|---|---|
| Ressources au **pluriel**, en **minuscules** | `/orders`, `/host-groups` |
| Un **préfixe** commun | `/api/v1/…` |
| Identifiant **typé** dans la route | `{id:guid}`, `{id:int}` : `/orders/abc` répond 404 sans entrer dans le code |
| JSON en **camelCase** | `createdAt` (c'est le réglage par défaut d'ASP.NET Core) |
| Filtres, tri, pagination en **query string** | `/orders?status=paid&page=2&pageSize=20` |

---

## 🚦 Les codes HTTP

| Code | Veut dire | Exemple |
|---|---|---|
| `200 OK` | Succès, avec un corps | Lecture |
| `201 Created` | Ressource **créée** | `POST` réussi |
| `204 No Content` | Succès, **sans** corps | `PUT`, `DELETE` |
| `400 Bad Request` | La requête est **mal formée** ou invalide | Email vide |
| `401 Unauthorized` | **Pas connecté** (pas de jeton, ou jeton invalide) | — |
| `403 Forbidden` | Connecté, mais **pas le droit** | Un `User` appelle une route `Admin` |
| `404 Not Found` | La ressource **n'existe pas** | `/orders/{id}` inconnu |
| `409 Conflict` | Conflit avec l'état actuel | Email déjà pris |
| `500 Internal Server Error` | Bug **chez nous** | Exception non prévue |
| `503 Service Unavailable` | Un service dont on dépend est **en panne** | L'annuaire ou Zabbix ne répond pas |

> [!tip] 401 ou 403 ?
> **401** : « je ne sais pas qui tu es ». **403** : « je sais qui tu es, et c'est non ». Détail dans [[06 Authentification et autorisation]].

---

## 🧩 Un controller propre

```csharp
[ApiController]
[Route("api/v1/orders")]
[Authorize]
public class OrdersController : ControllerBase
{
    private readonly IOrderService _orderService;

    public OrdersController(IOrderService orderService) => _orderService = orderService;

    /// <summary>Renvoie une commande à partir de son identifiant.</summary>
    [HttpGet("{id:guid}")]
    [ProducesResponseType<OrderDto>(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public async Task<ActionResult<OrderDto>> GetById(Guid id, CancellationToken cancellationToken)
    {
        Result<OrderDto> result = await _orderService.GetByIdAsync(id, cancellationToken);
        return result.IsSuccess ? Ok(result.Value) : NotFound();
    }

    /// <summary>Crée une commande pour l'utilisateur connecté.</summary>
    [HttpPost]
    [ProducesResponseType<OrderDto>(StatusCodes.Status201Created)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
    public async Task<ActionResult<OrderDto>> Create(CreateOrderRequest request, CancellationToken cancellationToken)
    {
        Result<OrderDto> result = await _orderService.CreateAsync(request, cancellationToken);
        if (!result.IsSuccess)
            return Problem(statusCode: StatusCodes.Status409Conflict, title: result.ErrorCode);

        return CreatedAtAction(nameof(GetById), new { id = result.Value!.Id }, result.Value);
    }
}
```

| Code | Pourquoi |
|---|---|
| `[ApiController]` | Valide le DTO **tout seul** : un champ `[Required]` vide renvoie un `400` sans écrire de `if` |
| `[Route("api/v1/orders")]` | Préfixe, **version**, ressource au pluriel |
| `{id:guid}` | Contrainte de route : un id mal formé répond `404` sans appeler le service |
| `ActionResult<OrderDto>` | Le type de la réponse est **connu** : OpenAPI peut le documenter |
| `[ProducesResponseType<…>(…)]` | Déclare **chaque** code possible → [[07 Documenter l'API (OpenAPI)]] |
| `CancellationToken` | Si le client coupe la connexion, on arrête le travail |
| `CreatedAtAction(nameof(GetById), …)` | Renvoie `201` **et** le header `Location: /api/v1/orders/{id}` |
| `Problem(...)` | Une erreur au format **ProblemDetails** (ci-dessous) |
| `CreateOrderRequest` / `OrderDto` | Toujours des **DTO**, jamais une entité → [[01 Clean architecture en couches]] |

---

## 🧾 Un seul format d'erreur : ProblemDetails

Toutes les erreurs ont **la même forme** : c'est le standard **ProblemDetails** (RFC 9457). Le front n'a qu'une seule façon de les lire.

```csharp
// Program.cs
builder.Services.AddProblemDetails();
// …
app.UseExceptionHandler();   // une exception imprévue devient un 500 au format ProblemDetails
```

```json
{
  "type": "https://tools.ietf.org/html/rfc9110#section-15.5.10",
  "title": "orders.out_of_stock",
  "status": 409,
  "traceId": "00-4bf92f…"
}
```

> [!warning] Pas de détail technique en prod
> Une stack trace dans une réponse d'erreur donne des indices à un attaquant. `UseExceptionHandler` renvoie un `500` **propre** ; les détails vont dans les **logs**.

---

## 🔢 Versionner l'API

> [!info] Pourquoi
> L'app Android installée chez les utilisateurs appelle `v1`. Si on **renomme un champ** dans `v1`, toutes ces apps **cassent**. Avec une version dans l'URL, on publie `v2` **à côté**, et `v1` continue de marcher le temps que tout le monde migre.

### Le minimum : la version dans la route

`[Route("api/v1/orders")]` suffit pour commencer. Le jour d'un changement cassant, on crée `OrdersV2Controller` avec `[Route("api/v2/orders")]`.

### Avec la bibliothèque `Asp.Versioning`

```csharp
// Paquets : Asp.Versioning.Mvc et Asp.Versioning.Mvc.ApiExplorer
builder.Services.AddApiVersioning(options =>
    {
        options.DefaultApiVersion = new ApiVersion(1, 0);
        options.AssumeDefaultVersionWhenUnspecified = true;
        options.ReportApiVersions = true;
    })
    .AddMvc()
    .AddApiExplorer(options =>
    {
        options.GroupNameFormat = "'v'VVV";
        options.SubstituteApiVersionInUrl = true;
    });
```

```csharp
[ApiController]
[ApiVersion(1.0)]
[Route("api/v{version:apiVersion}/orders")]
public class OrdersController : ControllerBase { … }
```

| Code | Pourquoi |
|---|---|
| `DefaultApiVersion` + `AssumeDefaultVersionWhenUnspecified` | Un appel sans version tombe sur `1.0` |
| `ReportApiVersions = true` | La réponse contient un header `api-supported-versions` : le client sait ce qui existe |
| `[ApiVersion(1.0)]` | Ce controller répond pour la version 1.0 |
| `AddApiExplorer(...)` | Un document OpenAPI **par version** (`v1`, `v2`) |

### Ce qui casse le contrat, ce qui ne le casse pas

| Changement | Cassant ? | Que faire |
|---|---|---|
| **Ajouter** un champ dans une réponse | ❌ non | Rien, les clients l'ignorent |
| **Ajouter** une route | ❌ non | Rien |
| Ajouter un champ **facultatif** dans une requête | ❌ non | Lui donner une valeur par défaut |
| **Renommer** ou **supprimer** un champ | ✅ oui | Nouvelle version |
| Changer le **type** d'un champ (`int` → `string`) | ✅ oui | Nouvelle version |
| Rendre un champ **obligatoire** | ✅ oui | Nouvelle version |

> [!tip] Penser à l'évolution dès le début
> - **Paginer** les listes dès la v1 (`?page=&pageSize=`, avec un maximum) : ajouter la pagination plus tard est **cassant**.
> - Renvoyer un **objet** plutôt qu'un tableau nu (`{ "items": [...], "total": 120 }`) : on pourra y ajouter des champs sans rien casser.

---

## 🔗 Liens

- [[03 Résultat d'un cas d'usage (Result)]] — transformer un `Result` en code HTTP
- [[06 Authentification et autorisation]] — `[Authorize]`, 401 et 403
- [[07 Documenter l'API (OpenAPI)]] — documenter chaque route
- [[Grille API]] — le critère API-02

---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/architecture
  - sujet/securite
  - statut/a-jour
aliases:
  - Middleware ASP.NET Core
  - Pipeline HTTP
cree: 2026-11-23
maj: 2026-11-23
---

# Écrire un middleware

> [!abstract] En une phrase
> Un **middleware** est une étape que **chaque requête HTTP traverse** avant d'arriver au controller. On en écrit un quand une règle concerne **toutes** les routes, par exemple trouver le client (tenant) d'après le domaine. À lire avant : [[00 ASP.NET Core]].

---

## 🧩 Le pipeline

Dans `Program.cs`, chaque `app.Use…()` ajoute une étape. **L'ordre compte** : une requête les traverse de haut en bas, la réponse remonte dans l'autre sens.

```mermaid
flowchart TD
    R["🌐 Requête"] --> H["UseHttpsRedirection"]
    H --> A["UseAuthentication — QUI es-tu ? (lit le jeton)"]
    A --> T["Middleware maison — QUEL client ? (lit le domaine)"]
    T --> Z["UseAuthorization — AS-TU le droit ?"]
    Z --> C["Controller"]
```

> [!example] La métaphore
> Le pipeline, c'est **la file à l'aéroport** : contrôle du billet, puis des papiers, puis de sécurité, puis l'embarquement. Chaque guichet peut **laisser passer** ou **renvoyer** le voyageur, et l'ordre des guichets n'est pas au hasard.

---

## ✍️ Un exemple : trouver le tenant d'après le domaine

```csharp
public class TenantResolutionMiddleware
{
    private readonly RequestDelegate _next;

    public TenantResolutionMiddleware(RequestDelegate next) => _next = next;

    // Les services Scoped s'injectent ici, dans InvokeAsync (pas dans le constructeur).
    public async Task InvokeAsync(HttpContext context, ITenantResolver resolver, ICurrentTenant currentTenant)
    {
        // client-a.exemple.fr → tenant A (le port est déjà retiré par Request.Host.Host)
        await resolver.ResolveAsync(context.Request.Host.Host, context.RequestAborted);

        // Un jeton émis pour le tenant A ne doit pas ouvrir les portes du tenant B.
        var tokenTenantId = context.User.FindFirst("tenant_id")?.Value;
        if (tokenTenantId is not null && tokenTenantId != currentTenant.TenantId?.ToString())
        {
            context.Response.StatusCode = StatusCodes.Status403Forbidden;
            await context.Response.WriteAsJsonAsync(new { code = "tenant.mismatch" });
            return;                      // 👈 on court-circuite : le controller n'est jamais appelé
        }

        await _next(context);            // 👈 on passe au guichet suivant
    }
}
```

```csharp
// Program.cs
app.UseAuthentication();
app.UseMiddleware<TenantResolutionMiddleware>();   // après : on a besoin du jeton déjà lu
app.UseAuthorization();
```

| Code | Pourquoi |
|---|---|
| `RequestDelegate _next` | Le **guichet suivant**. Ne pas l'appeler = arrêter la requête ici |
| Services dans `InvokeAsync` | Le middleware est créé **une seule fois** (comme un Singleton). Un service **Scoped** (par requête) doit donc arriver par la méthode, pas par le constructeur |
| `context.Request.Host.Host` | Le domaine appelé, **sans le port** |
| Placé après `UseAuthentication` | Pour lire `context.User` (le jeton), il faut qu'il ait déjà été vérifié |

> [!tip] Le résolveur met en cache
> Chercher le tenant en base à **chaque** requête coûte cher. Le résolveur garde le résultat en mémoire (`IMemoryCache`) quelques minutes, y compris les domaines **inconnus** (plus brièvement), pour qu'un domaine inventé ne déclenche pas une requête SQL à chaque appel. Voir [[01 Cache et résilience]].

> [!warning] Le domaine n'est pas une preuve
> N'importe qui peut envoyer n'importe quel en-tête `Host`. Le domaine sert à **choisir** le tenant ; la **sécurité**, elle, vient du jeton et du filtre de données.

---

## 🧪 Tester en local

Les noms en **`.localhost`** pointent tout seuls vers ta machine. On crée un tenant avec le domaine `client-a.localhost`, puis on envoie l'en-tête `Host: client-a.localhost` (voir [[02 Tester l'API avec un fichier http]]).

---

## 🔗 Liens

- [[00 ASP.NET Core]] — le mot « middleware » dans le vocabulaire
- [[05 Multi-tenant — filtre global et intercepteur]] — ce que le tenant trouvé ici déclenche côté base
- [[06 Authentification et autorisation]] — `UseAuthentication` / `UseAuthorization`

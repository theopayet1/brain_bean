---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/efcore
  - sujet/architecture
  - sujet/securite
  - sujet/base-de-donnees
  - statut/a-jour
aliases:
  - Multi-tenant EF Core
  - Global query filter
  - Filtre global tenant
cree: 2026-11-23
maj: 2026-11-23
---

# Multi-tenant — filtre global et intercepteur

> [!abstract] En une phrase
> Quand **une seule base** sert plusieurs clients, chaque ligne porte un `tenant_id`. On fait respecter l'isolation **une seule fois**, dans `EntitiesContext` : un **filtre global** pour la lecture, un **intercepteur** pour l'écriture, rangés dans leur propre dossier pour garder le `DbContext` lisible. À lire avant : [[01 Configurer les entités (IEntityTypeConfiguration)]] (section filtre global).

---

## 🧩 Le problème

> [!info] Définition
> Un **tenant** (*locataire*), c'est un client de l'application qui doit avoir **ses données à lui** : un magasin, une agence, une école… Une appli **multi-tenant** sert plusieurs tenants avec le même code et la même base.

Si chaque repository doit écrire `WHERE tenant_id = …` à la main, **un seul oubli** suffit pour qu'un client voie les données d'un autre. C'est le pire bug possible pour ce genre d'appli.

> [!example] La métaphore
> Le filtre global, c'est **le badge de l'ascenseur** : quel que soit le bouton que tu appuies, il ne t'emmène qu'aux étages de ton entreprise. Le repository n'a pas à y penser.

---

## 🏷️ 1. Marquer les entités concernées

```csharp
// Domain/Tenant/ITenantOwned.cs
public interface ITenantOwned
{
    Guid TenantId { get; set; }
}

// Domain/Tenant/ICurrentTenant.cs — le tenant de la requête HTTP en cours
public interface ICurrentTenant
{
    Guid? TenantId { get; }   // null si la requête n'arrive sur aucun tenant connu
}
```

Toute entité qui appartient à un tenant implémente `ITenantOwned` (`Order : ITenantOwned`). `ICurrentTenant` est rempli **une fois par requête**, par un middleware (voir [[08 Écrire un middleware]]).

---

## 🛡️ 2. Le filtre global, rangé à part

Le `DbContext` garde **une seule ligne** :

```csharp
public class MonApiDbContext : DbContext
{
    private readonly ICurrentTenant _currentTenant;

    public MonApiDbContext(DbContextOptions<MonApiDbContext> options, ICurrentTenant currentTenant)
        : base(options) => _currentTenant = currentTenant;

    // Lu par le filtre à CHAQUE requête SQL (EF en fait un paramètre).
    internal Guid? CurrentTenantId => _currentTenant.TenantId;

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.ApplyConfigurationsFromAssembly(typeof(MonApiDbContext).Assembly);
        modelBuilder.ApplyTenantFilter(this);   // 👈 toute la logique est ailleurs
    }
}
```

Et la logique vit dans `EntitiesContext/Tenancy/TenantQueryFilter.cs` :

```csharp
internal static class TenantQueryFilter
{
    private static readonly PropertyInfo CurrentTenantIdProperty =
        typeof(MonApiDbContext).GetProperty(
            nameof(MonApiDbContext.CurrentTenantId),
            BindingFlags.Instance | BindingFlags.NonPublic)!;

    public static void ApplyTenantFilter(this ModelBuilder modelBuilder, MonApiDbContext context)
    {
        foreach (var entityType in modelBuilder.Model.GetEntityTypes())
        {
            if (!typeof(ITenantOwned).IsAssignableFrom(entityType.ClrType))
                continue;

            // e => (Guid?)e.TenantId == context.CurrentTenantId
            var entity = Expression.Parameter(entityType.ClrType, "e");
            var tenantId = Expression.Convert(
                Expression.Property(entity, nameof(ITenantOwned.TenantId)), typeof(Guid?));
            var current = Expression.Property(Expression.Constant(context), CurrentTenantIdProperty);

            var filter = Expression.Lambda(Expression.Equal(tenantId, current), entity);
            modelBuilder.Entity(entityType.ClrType).HasQueryFilter(filter);
        }
    }
}
```

| Code | Pourquoi |
|---|---|
| `foreach … GetEntityTypes()` + `ITenantOwned` | Une nouvelle entité est filtrée **automatiquement** dès qu'elle implémente l'interface |
| `Expression.…` | On ne connaît pas le type à l'avance : on **construit** la lambda `e => e.TenantId == …` à la main (un **arbre d'expression**) |
| `Expression.Constant(context)` + propriété | EF reconnaît une propriété **du DbContext** et la relit **à chaque requête** : le modèle est mis en cache, mais la valeur du tenant change bien d'une requête à l'autre |
| `Guid?` et `null` | Tenant inconnu → `tenant_id = NULL` n'est jamais vrai → **aucune ligne** : on échoue **fermé** (*fail-closed*) |

> [!tip] Sortir du filtre exprès
> Pour un cas rare et voulu (back-office qui voit tous les tenants) : `_dbContext.Orders.IgnoreQueryFilters()`. Le mot est **visible** dans le code, donc facile à repérer en revue.

---

## ✍️ 3. L'intercepteur pour l'écriture

Le filtre protège la **lecture**. Pour l'**écriture**, on veut :
- qu'une nouvelle ligne reçoive **automatiquement** le tenant courant ;
- qu'on **refuse** d'écrire une ligne d'un autre tenant.

> [!info] Définition
> Un **intercepteur** EF est une classe qu'EF appelle **à un moment précis** (avant `SaveChanges`, avant une commande SQL…). Ça évite de surcharger `SaveChanges` dans le `DbContext`.

```csharp
internal sealed class TenantSaveChangesInterceptor : SaveChangesInterceptor
{
    private readonly ICurrentTenant _currentTenant;

    public TenantSaveChangesInterceptor(ICurrentTenant currentTenant) => _currentTenant = currentTenant;

    public override ValueTask<InterceptionResult<int>> SavingChangesAsync(
        DbContextEventData eventData, InterceptionResult<int> result, CancellationToken cancellationToken = default)
    {
        StampAndCheck(eventData.Context);
        return ValueTask.FromResult(result);
    }

    // + la même chose dans SavingChanges (version synchrone)

    private void StampAndCheck(DbContext? context)
    {
        if (context is null) return;
        var current = _currentTenant.TenantId;

        foreach (var entry in context.ChangeTracker.Entries<ITenantOwned>())
        {
            if (entry.State is not (EntityState.Added or EntityState.Modified)) continue;

            if (entry.State == EntityState.Added && entry.Entity.TenantId == Guid.Empty)
                entry.Entity.TenantId = current
                    ?? throw new InvalidOperationException("Aucun tenant résolu pour cette requête.");

            if (current is not null && entry.Entity.TenantId != current)
                throw new InvalidOperationException("Écriture dans un autre tenant refusée.");
        }
    }
}
```

On le branche dans `AddPersistence` :

```csharp
services.AddScoped<TenantSaveChangesInterceptor>();   // Scoped : il lit le tenant de LA requête

services.AddDbContext<MonApiDbContext>((serviceProvider, options) =>
    options
        .UseMySql(connectionString, ServerVersion.AutoDetect(connectionString))
        .AddInterceptors(serviceProvider.GetRequiredService<TenantSaveChangesInterceptor>()));
```

---

## ⚖️ La décision : filtre global ou filtre dans les repositories ?

| | Filtre dans une classe de base `TenantRepository<T>` | Filtre global EF (cette note) |
|---|---|---|
| **Lisibilité** | ✅ On voit le `.Where(...)` en lisant le repository | ⚠️ Il faut savoir que le filtre existe |
| **Sécurité** | ⚠️ Un repository qui passe par `_dbContext.Orders` ou un `Include` **contourne** le filtre, sans erreur | ✅ **Impossible à oublier**, même dans les `Include` |
| **DbContext** | Reste « bête » | Une ligne, si la logique est rangée dans `Tenancy/` |

👉 On a choisi le **filtre global** : une fuite entre tenants est le pire bug possible, on préfère une protection qu'on **ne peut pas** oublier. Le rangement dans `Tenancy/` règle le reproche « ça salit le DbContext ».

> [!warning] Ça ne remplace pas `[Authorize]`, et inversement
> Le filtre dit **quelles données** on voit ; `[Authorize]` dit **qui** peut appeler la route. Il faut les deux : voir [[09 Autorisation et isolation des données (IDOR)]].

---

## 🔗 Liens

- [[01 Configurer les entités (IEntityTypeConfiguration)]] — la première présentation du filtre global
- [[08 Écrire un middleware]] — comment le tenant de la requête est trouvé
- [[09 Autorisation et isolation des données (IDOR)]] — pourquoi `[Authorize]` ne suffit pas
- [[02 Injection de dépendances en .NET]] — Scoped, et pourquoi l'intercepteur l'est aussi

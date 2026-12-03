---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/api-tierce
  - sujet/resilience
  - sujet/performance
  - statut/a-jour
aliases:
  - Résilience HTTP
  - Cache mémoire
  - Circuit breaker
cree: 2026-10-26
maj: 2026-10-26
---

# Cache et résilience

> [!abstract] En une phrase
> Appeler un service externe, c'est dépendre de quelqu'un d'autre. Le **cache** évite de lui redemander ce qu'on sait déjà, la **résilience** permet de **survivre** quand il est lent ou en panne (réessayer, couper, servir la dernière valeur connue). À lire avant : [[00 API tierces]].

> [!note] Complété le 26 octobre 2026
> Note ajoutée à partir de la grille d'évaluation API (critère **API-04 Intégration d'un service externe** : « intégration **optimisée** : **cache**, **résilience aux pannes** »). Exemples sur le client Zabbix.

---

## 🎯 Ce que la grille regarde

| Niveau | L'intégration est… |
|---|---|
| En cours (9) | **fonctionnelle mais ponctuelle** |
| Acquis (15) | **fiable** |
| Maîtrisé (20) | **optimisée** : **cache** et **résilience aux pannes** |

> [!tip] La synchronisation compte déjà
> Copier Zabbix dans notre base ([[03 Zabbix — synchroniser dans sa base]]), c'est **déjà** un cache (on lit notre base, pas Zabbix) **et** de la résilience (Zabbix en panne = on sert les dernières données). Cette note ajoute ce qu'il manque **autour de l'appel HTTP** lui-même.

---

## 🛡️ La résilience : survivre aux pannes

> [!example] Le disjoncteur
> Un appareil grillé fait **sauter le disjoncteur** : le courant est coupé **tout de suite**, au lieu de chauffer toute la maison. Après un moment, on **réarme** pour voir si ça remarche. Le **circuit breaker** fait pareil : si Zabbix plante en boucle, on **arrête de l'appeler** quelques secondes au lieu d'empiler des requêtes qui vont échouer.

Le paquet **`Microsoft.Extensions.Http.Resilience`** ajoute à un client HTTP typé une **chaîne de protections** prête à l'emploi :

```mermaid
flowchart TD
    REQ["📤 Requête vers Zabbix"] --> TT["⏱️ Timeout total<br/>(toutes les tentatives)"]
    TT --> RT["🔁 Retry<br/>réessaie 3 fois, en attendant de plus en plus"]
    RT --> CB["⚡ Circuit breaker<br/>coupe si trop d'échecs"]
    CB --> AT["⏱️ Timeout d'une tentative"]
    AT --> SRV[("🌐 Zabbix")]
```

```csharp
// MonApi.Zabbix/DependencyInjection.cs
// Le réglage httpClient.Timeout de la version sans résilience est retiré : voir les pièges plus bas.
services.AddHttpClient<IZabbixClient, ZabbixApiClient>()
    .AddStandardResilienceHandler(options =>
    {
        options.AttemptTimeout.Timeout = TimeSpan.FromSeconds(10);        // une tentative
        options.TotalRequestTimeout.Timeout = TimeSpan.FromSeconds(30);   // tentatives comprises
        options.CircuitBreaker.SamplingDuration = TimeSpan.FromSeconds(30);
        options.CircuitBreaker.MinimumThroughput = 5;                     // peu d'appels : on juge sur 5
    });
```

| Code | Pourquoi |
|---|---|
| `AddStandardResilienceHandler` | Ajoute **d'un coup** timeouts, retry et circuit breaker, avec des réglages par défaut raisonnables |
| Retry (3 essais par défaut) | Réessaie sur les erreurs **passagères** : `5xx`, `408`, `429`, coupure réseau, timeout. Attente **croissante** avec un peu de hasard (*jitter*) pour ne pas tous revenir en même temps |
| `AttemptTimeout` | Une tentative trop lente est **abandonnée**, et la suivante part |
| `TotalRequestTimeout` | Au bout de 30 secondes, **on arrête tout**, même s'il restait des essais |
| `SamplingDuration` | La fenêtre où le circuit breaker **compte** les échecs |
| `MinimumThroughput = 5` | Par défaut il faut **100 appels** dans la fenêtre avant de couper : une synchro qui appelle Zabbix quelques fois par minute n'y arriverait jamais |

> [!warning] Les pièges
> - **`HttpClient.Timeout`** : si on le règle à 10 secondes (comme dans [[02 Injection de dépendances en .NET]]), il coupe **toutes les tentatives d'un coup**. Avec le handler, on met les timeouts **dans le handler**, et on laisse `HttpClient.Timeout` **plus grand** que `TotalRequestTimeout` (par défaut il vaut 100 secondes : on n'y touche pas).
> - Zabbix renvoie ses erreurs métier avec un **HTTP 200** ([[05 Zabbix — les méthodes utilisées]]) : le retry ne les voit pas, et c'est normal, réessayer ne les corrigerait pas.
> - `SamplingDuration` doit valoir **au moins 2 fois** `AttemptTimeout`, sinon l'API **refuse de démarrer** (erreur de validation des options).
> - **Réessayer un `POST`** qui **crée** quelque chose peut le créer **deux fois**. Pour un tel client : `options.Retry.DisableForUnsafeHttpMethods()`. Zabbix fait tout en `POST`, mais nos méthodes sont des **lectures** (`*.get`) : les rejouer est sans danger.

### Et quand le circuit est ouvert ?

Le handler lève une exception tout de suite. Le client la transforme en **`ZabbixException`** (« service indisponible »), comme les autres pannes ([[02 Zabbix — l'API JSON-RPC]]), et l'API répond **`503`** au lieu de faire attendre le front.

---

## ⚡ Le cache : ne pas redemander ce qu'on sait

> [!info] Définition
> Un **cache** garde une réponse **un certain temps** en mémoire. Pendant ce temps, on la ressert **sans rappeler** le service. Le temps de garde s'appelle le **TTL** (*time to live*).

### Un cache court avec `IMemoryCache`

```csharp
// Program.cs (ou le DependencyInjection.cs d'Application)
services.AddMemoryCache();
```

```csharp
// MonApi.Application/Zabbix/ZabbixGroupsService.cs
public Task<IReadOnlyList<ZabbixHostGroup>?> GetGroupsAsync(CancellationToken cancellationToken) =>
    _cache.GetOrCreateAsync("zabbix:host-groups", entry =>
    {
        // Les groupes changent rarement : 5 minutes de cache suffisent.
        entry.AbsoluteExpirationRelativeToNow = TimeSpan.FromMinutes(5);
        return _zabbixClient.GetHostGroupsAsync(cancellationToken);
    });
```

| Code | Pourquoi |
|---|---|
| `AddMemoryCache()` | Enregistre `IMemoryCache` : un dictionnaire en mémoire, **partagé** par toute l'API |
| `"zabbix:host-groups"` | La **clé** : préfixée par le service, pour éviter les collisions |
| `GetOrCreateAsync` | Si la clé existe, on renvoie la valeur. Sinon on **appelle** Zabbix et on **range** le résultat |
| `AbsoluteExpirationRelativeToNow` | Le **TTL** : après 5 minutes, le prochain appel ira rechercher une valeur fraîche |

> [!tip] `HybridCache`
> Depuis .NET 9, **`HybridCache`** (paquet `Microsoft.Extensions.Caching.Hybrid`) fait la même chose, et en plus : si 50 requêtes arrivent **en même temps** sur une clé vide, **une seule** appelle le service. Il peut aussi utiliser un cache partagé entre plusieurs instances (Redis).

### Servir la dernière valeur connue

Quand le service est **en panne**, une donnée un peu ancienne vaut mieux qu'une erreur :

```csharp
public async Task<IReadOnlyList<ZabbixHostGroup>> GetGroupsOrLastKnownAsync(CancellationToken cancellationToken)
{
    try
    {
        IReadOnlyList<ZabbixHostGroup> groups = await _zabbixClient.GetHostGroupsAsync(cancellationToken);
        _cache.Set("zabbix:host-groups:last-known", groups);   // pas d'expiration : c'est la roue de secours
        return groups;
    }
    catch (ZabbixException) when (_cache.TryGetValue("zabbix:host-groups:last-known", out IReadOnlyList<ZabbixHostGroup>? lastKnown))
    {
        _logger.LogWarning("Zabbix indisponible : on sert la dernière liste connue.");
        return lastKnown!;
    }
}
```

| Code | Pourquoi |
|---|---|
| `_cache.Set(..., groups)` sans TTL | On garde **toujours** la dernière bonne réponse |
| `catch … when (TryGetValue(…))` | On n'attrape la panne **que** si on a une roue de secours. Sinon l'exception remonte (→ `503`) |
| `LogWarning` | On **sait** qu'on sert du vieux, sans mettre le token ni l'URL dans le log |

### Quoi mettre en cache ?

| Donnée | Cache ? | TTL |
|---|---|---|
| Liste des groupes, des templates | ✅ | Minutes, voire heures |
| Problèmes en cours | ⚠️ court | Quelques secondes, ou la synchro |
| Donnée **propre à un utilisateur** | ⚠️ | Seulement avec **son id dans la clé** |
| Paiement, solde | ❌ | Toujours l'appel direct |

---

## 🧪 Le tester

Un **faux serveur HTTP** ([[01 Tester sans dépendances externes]]) qui répond `503` puis `200` permet de vérifier que le retry **réessaie bien**, et qu'un service toujours en panne donne un **`503`** propre au lieu de bloquer.

---

## 🔗 Liens

- [[00 API tierces]] — appel direct ou synchronisation
- [[02 Zabbix — l'API JSON-RPC]] — le client et `ZabbixException`
- [[04 Zabbix — pièges et limites]] — les pannes qu'on rencontre vraiment
- [[Grille API]] — le critère API-04

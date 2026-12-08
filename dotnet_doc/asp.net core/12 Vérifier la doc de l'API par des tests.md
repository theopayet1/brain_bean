---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/documentation
  - sujet/api-rest
  - sujet/tests
  - statut/a-jour
aliases:
  - Tests de la documentation OpenAPI
  - Test du contrat d'API
cree: 2026-12-02
maj: 2026-12-02
---

# Vérifier la doc de l'API par des tests

> [!abstract] En une phrase
> Une doc écrite à la main finit toujours par **mentir** : quelqu'un ajoute une route et oublie ses `///`. On écrit donc des **tests** qui lisent le document OpenAPI généré et **échouent** dès qu'une route n'est pas documentée ou que le contrat versionné n'est plus à jour. À lire avant : [[07 Documenter l'API (OpenAPI)]] et [[00 Tests .NET]].

---

## 🧩 L'idée

> [!example] Le contrôle technique
> Un garagiste peut promettre que la voiture est en bon état. Le **contrôle technique**, lui, vérifie point par point, et refuse la voiture s'il manque un phare. Les tests de documentation font pareil : **la CI refuse le code** s'il manque une description.

On génère le document OpenAPI **dans le test**, puis on le parcourt comme du JSON. Quatre vérifications suffisent :

| Test | Ce qu'il attrape |
|---|---|
| **Le document respecte la norme** | Un JSON qu'un outil (Swagger UI, un générateur de client) refuserait |
| **La liste des routes est celle attendue** | Une route publiée **par erreur**, ou une route **oubliée** dans la doc |
| **Chaque route et chaque réponse est décrite** | Un `<summary>` ou un `<response code>` manquant |
| **Le contrat versionné est à jour** | Un `openapi.json` commité qui ne correspond plus au code |

```mermaid
flowchart TD
    CODE["📝 Routes + commentaires ///"] -->|génération dans le test| DOC["📄 Document OpenAPI"]
    DOC --> T1["✅ Norme respectée ?"]
    DOC --> T2["✅ Bonnes routes ?"]
    DOC --> T3["✅ Tout est décrit ?"]
    DOC --> T4["✅ Égal au fichier commité ?"]
```

---

## 📥 1. Récupérer le document dans le test

Avec une API ASP.NET Core qui utilise `AddOpenApi()`, on démarre l'API **en mémoire** avec `WebApplicationFactory` (paquet `Microsoft.AspNetCore.Mvc.Testing`) et on lit la route du document :

```csharp
public class OpenApiDocumentTests(WebApplicationFactory<Program> factory)
    : IClassFixture<WebApplicationFactory<Program>>
{
    private async Task<string> GetJsonAsync() =>
        await factory.CreateClient().GetStringAsync("/openapi/v1.json");
}
```

| Code | Pourquoi |
|---|---|
| `WebApplicationFactory<Program>` | Lance l'API **sans réseau**, comme dans un test d'intégration ([[02 Tests d'intégration et couverture]]) |
| `IClassFixture` | Démarre l'API **une seule fois** pour tous les tests de la classe |
| `/openapi/v1.json` | La route par défaut de `MapOpenApi()` |

> [!tip] `Program` introuvable dans le projet de test ?
> Avec les *top-level statements*, la classe `Program` est interne. On ajoute à la fin de `Program.cs` : `public partial class Program;`

---

## 📏 2. Le document respecte la norme

Le paquet **`Microsoft.OpenApi`** sait **relire** un document et lister ses erreurs, comme le ferait Swagger UI :

```csharp
[Fact]
public async Task Follows_the_OpenAPI_specification()
{
    var result = OpenApiDocument.Parse(await GetJsonAsync(), "json");

    Assert.NotNull(result.Document);
    Assert.Empty(result.Diagnostic!.Errors);
    Assert.Empty(result.Diagnostic.Warnings);
}
```

👉 Exemple d'erreur attrapée : *« Responses must contain at least one response »*, sur une route qui n'a **aucun** `[ProducesResponseType]` ni `<response code>`.

---

## 🗺️ 3. La liste des routes est celle attendue

On écrit la liste **à la main**, dans le test :

```csharp
// Mettre à jour cette liste quand on ajoute une route : rien n'est publié ni caché par accident.
[Fact]
public async Task Lists_every_public_route()
{
    var paths = JsonNode.Parse(await GetJsonAsync())!["paths"]!.AsObject();

    Assert.Equal(["/health", "/orders", "/orders/{id}"], paths.Select(p => p.Key));
}
```

> [!info] Pourquoi une liste écrite à la main
> C'est **volontairement** pénible : ajouter une route oblige à modifier ce test, donc à **se demander** si elle doit être publique. Une route de debug qui part dans la doc saute aux yeux en revue.

---

## 📝 4. Chaque route et chaque réponse est décrite

```csharp
[Fact]
public async Task Every_operation_and_response_is_documented()
{
    var paths = JsonNode.Parse(await GetJsonAsync())!["paths"]!.AsObject();

    foreach (var (path, verbs) in paths)
    foreach (var (verb, operation) in verbs!.AsObject())
    {
        string route = $"{verb} {path}";
        Assert.False(string.IsNullOrEmpty((string?)operation!["summary"]), $"{route} has no summary");
        Assert.NotEmpty(operation["responses"]!.AsObject());

        foreach (var (status, response) in operation["responses"]!.AsObject())
            // Sans <response code>, la description est juste le nom standard du code ("OK", "Not Found").
            Assert.True(
                (string)response!["description"]! != ReasonPhrases.GetReasonPhrase(int.Parse(status)),
                $"{route} does not explain the {status} response");
    }
}
```

| Code | Pourquoi |
|---|---|
| Double `foreach` | Un chemin peut avoir **plusieurs verbes** (`get`, `post`…) |
| `summary` vide | La route n'a pas de `<summary>` |
| `ReasonPhrases.GetReasonPhrase` | Sans `<response code>`, le générateur écrit seulement **`OK`** : on refuse cette description par défaut |
| Message `$"{route} …"` | Le test dit **quelle** route corriger, pas juste « faux » |

---

## 🤝 5. Le contrat versionné est à jour

Le fichier `openapi.json` commité ([[07 Documenter l'API (OpenAPI)#Le générer au build et le versionner]]) doit être **identique** au document généré :

```xml
<!-- MonApi.Tests.csproj : copie le contrat à côté de la DLL de test -->
<ItemGroup>
  <Content Include="..\..\docs\api\openapi.json" Link="openapi.json" CopyToOutputDirectory="PreserveNewest" />
</ItemGroup>
```

```csharp
// Le contrat change dans le même commit que le code.
// Pour le mettre à jour : lancer l'API, puis
// curl http://localhost:5000/openapi/v1.json -o docs/api/openapi.json
[Fact]
public async Task The_shared_contract_is_up_to_date()
{
    string contract = File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "openapi.json"))
        .ReplaceLineEndings("\n");

    Assert.Equal(await GetJsonAsync(), contract);
}
```

> [!warning] Les fins de ligne
> Sous Windows, Git peut transformer `\n` en `\r\n` au checkout. Sans `ReplaceLineEndings("\n")`, le test échoue alors que le contenu est le même.

---

## 🔀 Le piège du merge

> [!info] Définition
> Git fusionne **ligne par ligne**. Si deux branches modifient des fichiers **différents**, il n'y a aucun conflit… même si le résultat ne fonctionne plus. C'est un **conflit sémantique**.

Cas typique :

1. Branche A : ajoute les tests de documentation ci-dessus.
2. Branche B : ajoute une route `/export`, **sans** `///` (les tests n'existaient pas encore chez elle).
3. On fusionne : Git ne signale rien sur `/export`, mais **4 tests échouent** d'un coup.

```mermaid
flowchart TD
    A["🌿 Branche A<br/>ajoute les tests de doc"] --> M["🔀 Merge<br/>aucun conflit Git sur la route"]
    B["🌿 Branche B<br/>ajoute /export sans ///"] --> M
    M --> F["❌ Tests de doc en échec"]
```

> [!success] Le réflexe
> Après **chaque** merge, même sans conflit : `dotnet build` **puis** `dotnet test`. Un merge propre pour Git n'est pas un merge qui marche.

Pour réparer, sur la route ajoutée : `<summary>`, `<remarks>`, un `<response code>` et un `[ProducesResponseType]` par code renvoyé ([[07 Documenter l'API (OpenAPI)]]), l'ajouter à la liste du test 3, puis régénérer `openapi.json`.

---

## ⚠️ Erreurs fréquentes

| Symptôme | Cause | Solution |
|---|---|---|
| `Responses must contain at least one response` | Route sans `[ProducesResponseType]` ni `<response code>` | Documenter chaque code renvoyé |
| `get /x has no summary` | Pas de `/// <summary>` sur la méthode | L'ajouter ; vérifier aussi `GenerateDocumentationFile` |
| La liste des routes a une route en trop | Route ajoutée sans mettre le test à jour | Décider si elle est publique, puis mettre la liste à jour |
| Le contrat diffère « en fin de fichier » | `openapi.json` pas régénéré après la modification | Relancer l'API et refaire le `curl` |
| Le build échoue avec « fichier verrouillé par .NET Host » | L'API tourne déjà et bloque `bin/` | L'arrêter, ou builder ailleurs : `dotnet build --artifacts-path <dossier>` |

---

## 🔗 Liens

- [[07 Documenter l'API (OpenAPI)]] — écrire les `///` et partager le contrat
- [[02 Tests d'intégration et couverture]] — `WebApplicationFactory`
- [[00 Tests .NET]] — sommaire des tests
- [[05 Concevoir des endpoints REST]] — les codes HTTP à documenter

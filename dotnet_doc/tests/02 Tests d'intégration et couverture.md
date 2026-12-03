---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - techno/nunit
  - sujet/tests
  - sujet/qualite
  - statut/a-jour
aliases:
  - Tests d'intégration
  - Couverture de code
  - WebApplicationFactory
cree: 2026-10-26
maj: 2026-10-26
---

# Tests d'intégration et couverture

> [!abstract] En une phrase
> Les tests unitaires vérifient **une classe seule** ([[00 Tests .NET]]). Les **tests d'intégration** lancent **toute l'API en mémoire** et l'appellent en HTTP, comme le ferait le front. La **couverture** mesure **quelle part du code** les tests exécutent, et la **CI** les lance à chaque push.

> [!note] Complété le 26 octobre 2026
> Note ajoutée à partir de la grille d'évaluation API (critère **API-05 Qualité & tests**). La méthode des tests d'intégration est celle de Metrix (`ApiIntegrationTestFactory`).

---

## 🎯 Ce que la grille regarde

| Niveau | On trouve… |
|---|---|
| En cours (9) | un code correct, des tests **manuels** |
| Acquis (15) | un code propre et des tests **automatisés** |
| Maîtrisé (20) | une **couverture de tests significative**, un code **exemplaire** |

> [!warning] Swagger n'est pas un test
> Cliquer sur **Try it out** dans Swagger ou lancer une requête Postman, ce sont des tests **manuels** : la grille les plafonne à **9**. Un test **automatisé**, c'est du code qui se lance avec `dotnet test` et **échoue tout seul** si quelque chose casse.

---

## 🔺 Quel test pour quoi

```mermaid
flowchart TD
    E2E["🧑 Manuels (Swagger, Postman)<br/>peu, pour explorer"]
    INT["🔗 Intégration<br/>quelques-uns : routes, codes HTTP, droits"]
    UNIT["🧩 Unitaires<br/>beaucoup : règles métier"]
    E2E --- INT --- UNIT
```

| Type | Vérifie | Vitesse | Où |
|---|---|---|---|
| **Unitaire** | Une règle métier, un mapping | Très rapide | `Application.Tests` → [[01 Tester sans dépendances externes]] |
| **Intégration** | La route, la sérialisation JSON, `[Authorize]`, les codes HTTP | Rapide (tout en mémoire) | `Api.Tests` |
| **Manuel** | « Ça a l'air de marcher » | Lent, à refaire à chaque fois | Swagger UI |

---

## 🔗 Les tests d'intégration : `WebApplicationFactory`

Le paquet **`Microsoft.AspNetCore.Mvc.Testing`** démarre la **vraie** API (son `Program.cs`, ses middlewares, ses controllers) **en mémoire**, sans ouvrir de port. On remplace seulement ce qui sort de l'API (services, base) par des faux.

```csharp
// MonApi.Api.Tests/ApiFactory.cs
internal sealed class ApiFactory : WebApplicationFactory<Program>
{
    internal const string JwtKey = "integration-test-signing-key-with-more-than-32-characters";
    internal Mock<IOrderService> OrderService { get; } = new();

    internal ApiFactory()
    {
        // Program.cs lit la config JWT AVANT Build() : il faut la donner par variables d'environnement.
        Environment.SetEnvironmentVariable("Jwt__Key", JwtKey);
        Environment.SetEnvironmentVariable("Jwt__Issuer", "MonApi");
        Environment.SetEnvironmentVariable("Jwt__Audience", "MonApiClients");
    }

    protected override void ConfigureWebHost(IWebHostBuilder builder)
    {
        builder.UseEnvironment("Test");
        builder.ConfigureTestServices(services =>
        {
            services.RemoveAll<IOrderService>();
            services.AddSingleton(OrderService.Object);
        });
    }

    internal static string CreateToken(string role)
    {
        var credentials = new SigningCredentials(
            new SymmetricSecurityKey(Encoding.UTF8.GetBytes(JwtKey)), SecurityAlgorithms.HmacSha256);
        var token = new JwtSecurityToken(
            issuer: "MonApi",
            audience: "MonApiClients",
            claims: [new Claim(ClaimTypes.Name, "integration-user"), new Claim(ClaimTypes.Role, role)],
            expires: DateTime.UtcNow.AddMinutes(5),
            signingCredentials: credentials);
        return new JwtSecurityTokenHandler().WriteToken(token);
    }
}
```

| Code | Pourquoi |
|---|---|
| `WebApplicationFactory<Program>` | Démarre l'API **pour de vrai**, en mémoire |
| Variables d'environnement `Jwt__…` | `__` = `:` dans la config. Elles sont lues **dès le début** de `Program.cs`, contrairement à `ConfigureAppConfiguration` qui arrive **trop tard** pour le code exécuté avant `Build()` |
| `UseEnvironment("Test")` | `Program.cs` peut **sauter** ce qui n'a pas de sens en test (migrations, seed) |
| `RemoveAll` + `AddSingleton(mock)` | Le **vrai** service est remplacé par un **mock** Moq : pas de base, pas d'annuaire |
| `CreateToken(role)` | Fabrique un **vrai** JWT, signé avec la clé de test : on teste les **vrais** `[Authorize]` |

> [!tip] `Program` introuvable ?
> Si le projet de test ne voit pas la classe `Program` (elle est générée par les *top-level statements*), ajoute à la fin de `Program.cs` : `public partial class Program;`.

### Un test d'intégration

```csharp
[TestFixture]
public class OrdersAuthorizationTests
{
    private ApiFactory _factory = null!;
    private HttpClient _client = null!;

    [SetUp]
    public void SetUp()
    {
        _factory = new ApiFactory();
        _client = _factory.CreateClient();
    }

    [TearDown]
    public void TearDown()
    {
        _client.Dispose();
        _factory.Dispose();
    }

    [Test]
    public async Task Delete_WithoutToken_Returns401()
    {
        // Act
        HttpResponseMessage response = await _client.DeleteAsync($"/api/v1/orders/{Guid.NewGuid()}");

        // Assert
        Assert.That(response.StatusCode, Is.EqualTo(HttpStatusCode.Unauthorized));
    }

    [Test]
    public async Task Delete_WithUserRole_Returns403()
    {
        // Arrange
        _client.DefaultRequestHeaders.Authorization =
            new AuthenticationHeaderValue("Bearer", ApiFactory.CreateToken("User"));

        // Act
        HttpResponseMessage response = await _client.DeleteAsync($"/api/v1/orders/{Guid.NewGuid()}");

        // Assert
        Assert.That(response.StatusCode, Is.EqualTo(HttpStatusCode.Forbidden));
    }
}
```

👉 Ces deux tests **prouvent** le contrôle des accès : ils servent aussi pour le critère **API-03** ([[06 Authentification et autorisation]]).

---

## 📊 La couverture de code

La **couverture** (*code coverage*) = le **pourcentage de lignes** exécutées pendant les tests. Le paquet **`coverlet.collector`** est déjà dans les projets de test créés par `dotnet new nunit`.

```bash
# 1) Lancer les tests en mesurant la couverture
dotnet test --collect:"XPlat Code Coverage"

# 2) Installer une fois l'outil qui fait un rapport lisible
dotnet tool install -g dotnet-reportgenerator-globaltool

# 3) Générer le rapport HTML
reportgenerator -reports:"**/TestResults/**/coverage.cobertura.xml" -targetdir:"coverage-report" -reporttypes:Html
```

| Étape | Résultat |
|---|---|
| `--collect:"XPlat Code Coverage"` | Un fichier `coverage.cobertura.xml` par projet de test, dans `TestResults/` |
| `reportgenerator` | Une page `coverage-report/index.html` : le % par projet, par classe, et les **lignes jamais testées en rouge** |

> [!tip] Dans Rider
> Fenêtre **Unit Tests** → **Cover All Tests** : Rider (dotCover) colore directement les lignes couvertes dans l'éditeur.

### « Significative », ça veut dire quoi ?

| Projet | Objectif | Pourquoi |
|---|---|---|
| `Application`, `Domain` | **Élevé** (70 à 90 %) | C'est là que sont les **règles métier** |
| `Api` (controllers) | Couvert par les **tests d'intégration** | Codes HTTP et droits |
| `Migrations`, `Program.cs`, DTO | **Exclus** | Du code généré ou sans logique |

```bash
# Exclure les migrations du calcul
dotnet test --collect:"XPlat Code Coverage" -- DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.ExcludeByFile="**/Migrations/*.cs"
```

> [!warning] Le chiffre n'est pas le but
> 100 % de couverture avec des tests sans `Assert` ne prouve **rien**. Mieux vaut 75 % de tests qui vérifient de **vraies règles** (un login raté, un stock vide, un 403).

---

## ⚙️ Les tests dans la CI

Les tests ne servent que s'ils **tournent à chaque push**. Exemple **GitLab CI** (Metrix a déjà un job `test` qui lance `dotnet test`) :

```yaml
test:
  stage: test
  script:
    - dotnet test MonApi.slnx -c Release --collect:"XPlat Code Coverage" --results-directory ./coverage
    - dotnet tool install -g dotnet-reportgenerator-globaltool
    - export PATH="$PATH:$HOME/.dotnet/tools"
    - reportgenerator -reports:"coverage/**/coverage.cobertura.xml" -targetdir:coverage/report -reporttypes:"Cobertura;TextSummary"
    - cat coverage/report/Summary.txt
  coverage: '/Line coverage: \d+(\.\d+)?%/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/report/Cobertura.xml
```

| Ligne | Pourquoi |
|---|---|
| `--collect:"XPlat Code Coverage"` | Mesure la couverture **pendant** les tests de la CI |
| `-reporttypes:"Cobertura;TextSummary"` | **Fusionne** les rapports de tous les projets de test en un seul |
| `coverage: '/Line coverage: …/'` | GitLab lit le % dans le log et l'affiche sur la merge request |
| `coverage_report` | GitLab colore les lignes **testées / non testées** directement dans le diff de la merge request |

---

## ✨ Un code « exemplaire »

| Outil | Ce qu'il apporte |
|---|---|
| **Conventions écrites** (un `CODE_CONVENTIONS.md`, comme Metrix) | Tout le monde écrit de la même façon |
| **`.editorconfig`** | Les règles de style appliquées par l'IDE |
| `dotnet format --verify-no-changes` en CI | La CI **échoue** si le code n'est pas formaté |
| `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>` | Un warning **bloque** le build : on ne les laisse pas s'accumuler |

---

## 🔗 Liens

- [[00 Tests .NET]] — NUnit, Moq, les conventions de nommage
- [[01 Tester sans dépendances externes]] — les doubles de test
- [[06 Authentification et autorisation]] — ce que les tests d'intégration vérifient
- [[Grille API]] — le critère API-05

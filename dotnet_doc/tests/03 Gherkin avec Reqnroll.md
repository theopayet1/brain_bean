---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/tests
  - sujet/qualite
  - statut/a-jour
aliases:
  - Reqnroll
  - Gherkin
  - BDD .NET
cree: 2026-12-01
maj: 2026-12-01
---

# Gherkin avec Reqnroll

> [!abstract] En une phrase
> **Gherkin** décrit un comportement avec des phrases (`Given`, `When`, `Then`). **Reqnroll** relie chaque phrase à une méthode C# et en fait de **vrais tests**, qui tournent avec `dotnet test`. À lire avant : [[00 Tests .NET]].

> [!note] Exemple réel
> Les exemples viennent du **Security Server** (repo `MUSC-API`). Il utilise **xUnit**, alors que les autres notes de la section utilisent **NUnit** : les idées sont les mêmes, seule l'écriture change.

---

## 🧩 Le principe

> [!example] La pièce de théâtre
> Le fichier `.feature` est le **scénario** : tout le monde peut le lire. Les méthodes C# sont les **acteurs** : chacune joue une phrase. **Reqnroll** est le **metteur en scène** : il appelle le bon acteur au bon moment.

```mermaid
flowchart TD
    F["Authorize.feature<br/>les phrases"] -->|à la compilation| G["Authorize.feature.cs<br/>généré, ne pas modifier"]
    G -->|dotnet test| X["xUnit lance le test"]
    X --> R["Reqnroll cherche la méthode<br/>de chaque phrase"]
    R --> S["AuthorizeSteps.cs"]
    S --> C["AuthorizeService"]
```

| Mot | Ce que ça veut dire |
|---|---|
| **`Feature`** | La fonctionnalité décrite par le fichier |
| **`Background`** | Les phrases rejouées **avant chaque cas** |
| **`Given`** | La situation de **départ** |
| **`When`** | L'**action** testée |
| **`Then`** | Le **résultat** attendu |
| **`And`** | Une phrase du même type que la précédente |
| **`Scenario Outline`** + **`Examples`** | Le même scénario, lancé **une fois par ligne** du tableau |

👉 `Given`, `When`, `Then` correspondent à **Arrange, Act, Assert**.

> [!info] Reqnroll et SpecFlow
> **Reqnroll** est le successeur open source de **SpecFlow**. Il ne sert qu'aux **tests** : il n'est pas installé dans l'application.

---

## 📦 Installer

Dans le `.csproj` du projet de test, avec `Microsoft.NET.Test.Sdk` et `xunit.runner.visualstudio` :

```xml
<PackageReference Include="Reqnroll.xUnit" Version="3.3.4" />
<PackageReference Include="xunit" Version="2.9.3" />
```

Et dans le `.gitignore` :

```gitignore
# Reqnroll generated files
*.feature.cs
```

> [!warning] Ajouter le projet à la solution
> La CI lance `dotnet test` sur la **solution** : un projet de test oublié dans le `.slnx` n'est **jamais lancé**.

---

## ✍️ Écrire le scénario

```gherkin
Scenario Outline: An unknown client or redirect URI never causes a redirect
  When the client sends a request with an unknown <parameter>
  Then an error page is shown
  And the user is not redirected
  And no code is issued

  Examples:
    | parameter    |
    | client_id    |
    | redirect_uri |
```

👉 Deux lignes dans `Examples`, donc **deux tests**.

---

## 🔌 Relier les phrases au code

```csharp
[Binding]
public sealed class AuthorizeSteps
{
    // …
    [When("the client sends a request with an unknown {word}")]
    public Task WhenTheClientSendsAnUnknown(string parameter) => SendAsync(parameter switch
    {
        "client_id" => _request with { ClientId = "unknown-client" },
        "redirect_uri" => _request with { RedirectUri = "https://attacker.example/callback" },
        _ => throw new ArgumentOutOfRangeException(nameof(parameter), parameter, "Unknown example"),
    });

    [Then("an error page is shown")]
    public void ThenAnErrorPageIsShown() => Assert.IsType<AuthorizeResult.ErrorPage>(_result);
}
```

| Code | Pourquoi |
|---|---|
| `[Binding]` | Dit à Reqnroll de chercher des phrases dans cette classe |
| `[When("… {word}")]` | Relie la phrase à la méthode. `{word}` récupère **un mot** |
| `{string}` et `{int}` | Récupèrent un **texte entre guillemets** ou un **nombre entier** |
| `_request with { … }` | Part de la demande **valide** et ne change **que** la valeur testée |
| `_ => throw …` | Un exemple inconnu fait **échouer** le test, au lieu de tester autre chose |

> [!tip] Une instance neuve par cas
> Reqnroll crée un **nouvel objet** `AuthorizeSteps` pour chaque cas : aucun ne voit les données d'un autre.

---

## 🎭 Les doubles

| Dépendance | Double |
|---|---|
| La session (`IUserSession`) | `FakeUserSession` : Alice est connectée |
| L'heure (`TimeProvider`) | `FixedTime` : toujours la même heure |
| Les codes (`IAuthorizationCodeRepository`) | `RecordingCodeRepository` : note les codes créés, puis utilise le **vrai** stockage en mémoire |
| La durée de 60 s | **Pas de double** : elle est lue dans le vrai `securityserver.json` |

👉 Ces doubles sont rangés **dans le projet de test**, jamais dans l'application, voir [[01 Tester sans dépendances externes]].

---

## 🧪 Ce que chaque type de test vérifie

| Test | Ce qu'il vérifie |
|---|---|
| **Gherkin** | Les **critères de la story**, avec des phrases lisibles par tous |
| **xUnit** sur `AuthorizeService` | Chaque refus, les adresses presque identiques, les limites, le `state` inchangé |
| **xUnit** sur le stockage et `OpaqueToken` | L'expiration, l'**usage unique** avec 20 appels en parallèle, le format du code et de l'empreinte |
| **xUnit** sur l'endpoint | Le statut HTTP, les en-têtes, la page d'erreur, l'absence du code dans les logs |

```csharp
var result = await new Authorize(_context.Service, _logger).Run(http.Request, CancellationToken.None);
// …
await result.ExecuteResultAsync(new ActionContext(http, routeData, new()));
```

| Code | Pourquoi |
|---|---|
| `new Authorize(…).Run(…)` | Appelle directement la Function avec une fausse requête (`DefaultHttpContext`) |
| `ExecuteResultAsync(…)` | Transforme le résultat en **vraie réponse** : statut, en-têtes et page |

> [!warning] Ce n'est pas un vrai appel réseau
> Le serveur Azure Functions n'est **pas lancé** : la route et le câblage de `Program.cs` ne sont pas testés, **y compris le blocage de `dev-user`** hors du poste de dev. Pour une API ASP.NET Core, on utiliserait `WebApplicationFactory`, voir [[02 Tests d'intégration et couverture]].

---

## ⚠️ Erreurs fréquentes

| Symptôme | Cause | Solution |
|---|---|---|
| `No matching step definition found` | Une phrase n'a **pas de méthode** C# | Écrire la méthode, ou corriger le texte pour qu'il soit **identique** |
| L'IDE affiche des erreurs dans `Authorize.feature.cs`, mais la compilation réussit | L'IDE n'a pas encore chargé les nouveaux paquets | **Recharger le projet** |
| Les changements dans `Authorize.feature.cs` disparaissent | Le fichier est **généré** à la compilation | Modifier le fichier `.feature` |

---

## 🔗 Liens

- [[00 Tests .NET]] — Arrange, Act, Assert
- [[01 Tester sans dépendances externes]] — les doubles
- [[02 OAuth2 — coder la route authorize]] — le code testé ici
- [Documentation de Reqnroll](https://docs.reqnroll.net/)

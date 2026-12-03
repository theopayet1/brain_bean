---
tags:
  - projet/csharp
  - type/concept
  - techno/csharp
  - techno/dotnet
  - sujet/securite
  - sujet/auth
  - statut/a-jour
aliases:
  - IDOR
  - BOLA
  - Authorize ne suffit pas
cree: 2026-11-23
maj: 2026-11-23
---

# Autorisation et isolation des données (IDOR)

> [!abstract] En une phrase
> `[Authorize]` vérifie **qui** appelle la route, pas **à qui appartient** la donnée demandée. Si on s'arrête là, un utilisateur connecté peut lire les données d'un autre en changeant un id dans l'URL : c'est la faille **IDOR**. À lire avant : [[06 Authentification et autorisation]].

---

## 🧩 Le piège

```csharp
[Authorize(Roles = "Employee")]
[HttpGet("api/factures/{id:guid}")]
public async Task<IActionResult> Get(Guid id)
    => Ok(await _dbContext.Invoices.FindAsync(id));   // ❌ aucune vérification d'appartenance
```

1. Paul, employé de l'**agence A**, se connecte : jeton valide, rôle `Employee`.
2. Il appelle `/api/factures/<id d'une facture de l'agence B>` (trouvé dans une URL, un PDF, ou en essayant).
3. `[Authorize]` vérifie : connecté ? employé ? ✅ ça passe.
4. La requête renvoie la facture de l'**agence B**. 💥

> [!info] Définition
> **IDOR** (*Insecure Direct Object Reference*) : l'API donne accès à un objet **juste parce qu'on connaît son identifiant**. L'OWASP l'appelle aussi **BOLA** (*Broken Object Level Authorization*), et c'est la **première** faille de son Top 10 des API.

> [!example] La métaphore
> `[Authorize]`, c'est le **badge pour entrer dans l'immeuble** : tu es bien un employé. La vérification d'appartenance, c'est **la clé de ton bureau** : tu n'ouvres que les tiroirs de ton équipe. Il faut **les deux**.

---

## 🛡️ Les protections, de la plus forte à la plus fragile

| Protection | Comment | Note |
|---|---|---|
| **Filtre global par tenant** | `HasQueryFilter` dans EF : toute requête est limitée au tenant courant | [[05 Multi-tenant — filtre global et intercepteur]] |
| **Id tiré du jeton, pas de l'URL** | `GET /api/moi/commandes` lit l'utilisateur dans le jeton (`sub`) au lieu de `/api/users/{id}/commandes` | Rien à deviner |
| **Vérification dans le service** | `if (invoice.OwnerId != currentUserId) return NotFound;` | À ne jamais oublier |
| **Ids non devinables** | `Guid` plutôt qu'un entier qui se suit (41, 42, 43…) | Ralentit l'attaque, **ne la bloque pas** |

> [!tip] 404 plutôt que 403
> Pour une donnée qui n'appartient pas à l'utilisateur, renvoyer **`404 Not Found`** plutôt que `403` : on ne confirme même pas que l'objet existe.

---

## ✅ Les bons réflexes

> [!success] À faire
> - Se demander, pour **chaque** route qui prend un id : « qu'est-ce qui empêche quelqu'un de mettre l'id d'un autre ? »
> - Quand c'est possible, **tirer l'id du jeton** plutôt que de l'URL.
> - Écrire un **test** : utilisateur A demande l'objet de B → `404`.

> [!failure] À éviter
> - Croire qu'un `Guid` « impossible à deviner » suffit : il fuit dans les logs, les emails, les exports.
> - Mettre la vérification **dans le front** : l'API doit se protéger seule.

---

## 🔗 Liens

- [[06 Authentification et autorisation]] — `[Authorize]`, rôles et politiques
- [[05 Multi-tenant — filtre global et intercepteur]] — l'isolation automatique par tenant
- [[10 Lien d'accès par email (jeton à durée limitée)]] — donner accès à **une** donnée sans compte

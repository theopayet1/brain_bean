---
tags:
  - projet/csharp
  - type/reference
  - techno/csharp
  - techno/dotnet
  - techno/efcore
  - sujet/debug
  - statut/a-jour
aliases:
  - Erreurs fréquentes .NET
  - Pièges .NET
cree: 2026-11-23
maj: 2026-11-23
---

# Pièges ASP.NET Core et EF Core

> [!abstract] En une phrase
> Les erreurs **vraiment rencontrées** en construisant une API, avec leur cause et la correction. À compléter au fil de l'eau.

---

## ⚠️ Erreurs fréquentes

| Symptôme | Cause | Solution |
|---|---|---|
| **500** à chaque appel d'une route, avec `Record type '…' has validation metadata defined on property` | Sur un **`record`**, les attributs de validation écrits `[property: Required]` | Les poser sur les **paramètres** du constructeur : `record LoginRequest([Required, EmailAddress] string Email, …)` |
| `User.FindFirst("sub")` ou `"role"` renvoie `null` alors que le jeton les contient | Par défaut, **JwtBearer renomme** les claims entrants en longues URL Microsoft (`sub` → `ClaimTypes.NameIdentifier`) | Dans `AddJwtBearer` : `options.MapInboundClaims = false;` + `NameClaimType = "sub"`, `RoleClaimType = "role"` |
| `[Authorize(Roles = …)]` répond **403** alors que le rôle est dans le jeton | Même cause : le claim `role` n'est pas reconnu comme rôle | `RoleClaimType = "role"` dans les `TokenValidationParameters` |
| `Argument 1: conversion impossible de 'MimeMessage' en 'FormatOptions'` | **MailKit 5** a changé `SendAsync` | `client.SendAsync(new SendRequest(mime), cancellationToken)` |
| `dotnet tool update` répond « la version demandée est inférieure à la version existante » | L'outil refuse de **redescendre** de version par défaut | Ajouter `--allow-downgrade` |
| Conflit de versions `NU1608` / `NU1107` entre EF Core et le fournisseur MariaDB | Paquets EF en version 10 alors que **Pomelo** n'existe qu'en version 9 | Tout aligner sur la version du fournisseur (voir [[00 EF Core]]) |
| `migrations list` : *Unable to connect to any of the specified MySQL hosts* | Docker Desktop éteint, ou conteneur de la base absent | `docker compose up -d`, puis `docker ps` |

---

## 💡 À savoir

> [!tip] Le paquet en préversion
> Une version `11.0.0-preview.…` dans un `.csproj` en .NET 10, c'est presque toujours un ajout fait trop vite. On prend la **dernière version stable** de la **même majeure** que le framework (ici `10.0.x`).

> [!tip] Durée de vie des tolérances JWT
> `ClockSkew` vaut **5 minutes** par défaut : un jeton « expiré » reste accepté 5 min de plus. On le réduit (ex. 30 s) dans les `TokenValidationParameters`.

---

## 🔗 Liens

- [[06 Authentification et autorisation]] — la config JwtBearer complète
- [[05 Concevoir des endpoints REST]] — DTO et validation automatique
- [[02 Migrations et dotnet ef]] — les autres erreurs liées aux migrations

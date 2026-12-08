---
tags:
  - projet/csharp
  - type/index
  - techno/csharp
  - techno/dotnet
  - statut/a-jour
aliases:
  - CSharp / .NET — MOC
  - Accueil CSharp
cree: 2026-09-30
maj: 2026-12-02
---

# 🗂️ C# / .NET — MOC

> [!abstract] Map of Content
> Page d'accueil de la doc **C# / .NET** : construire une API web propre, de l'architecture jusqu'au lancement dans Docker, et brancher des **API tierces**. Les exemples utilisent une solution fictive appelée **`MonApi`**.

---

## 🎯 Révision

- [[Grille API]] — les 6 critères de la grille d'évaluation API, la note à relire pour chacun, et la checklist du rendu

---

## 🧱 La base du C#

- [[00 Le langage CSharp]] — le langage lui-même *(section à remplir)*

---

## 🏛️ Architecture

- [[00 Architecture .NET]] — une solution découpée en projets, la règle « une flèche ne remonte jamais »
- [[01 Clean architecture en couches]] — le rôle de chaque projet, les `.Contracts`, le projet-feuille
- [[02 Injection de dépendances en .NET]] — un `DependencyInjection.cs` par couche, les durées de vie
- [[03 Résultat d'un cas d'usage (Result)]] — renvoyer un succès ou un code d'erreur, sans `null` ni exception
- [[04 Repository classique ou repository EF]] — SQL à la main ou Entity Framework, et ce que veut dire le préfixe `Ef`

---

## ⚙️ ASP.NET Core

- [[00 ASP.NET Core]] — `Program.cs`, controllers, les mots à connaître
- [[01 Configuration et environnements]] — `appsettings`, l'ordre de priorité, le pattern Options
- [[02 Garder les secrets hors du repo]] — user-secrets, `.gitignore`, `.dockerignore`, `.env`
- [[03 launchSettings et profils de lancement]] — qui lit ce fichier, et qui ne le lit pas
- [[04 Tâches de fond (BackgroundService)]] — un traitement qui tourne toutes les N secondes
- [[05 Concevoir des endpoints REST]] — verbes, codes HTTP, ProblemDetails, versioning
- [[06 Authentification et autorisation]] — annuaire (LDAP), JWT, refresh token, rôles, moindre privilège
- [[07 Documenter l'API (OpenAPI)]] — commentaires `///`, exemples, contrat `openapi.json` partagé
- [[08 Écrire un middleware]] — le pipeline HTTP, l'ordre des étapes, trouver le tenant d'après le domaine
- [[09 Autorisation et isolation des données (IDOR)]] — pourquoi `[Authorize]` ne suffit pas
- [[10 Lien d'accès par email (jeton à durée limitée)]] — jeton aléatoire, empreinte SHA-256, échange contre une session
- [[11 Pièges ASP.NET Core et EF Core]] — erreurs rencontrées, cause et correction
- [[12 Vérifier la doc de l'API par des tests]] — tests sur le document OpenAPI, contrat à jour, piège du merge

---

## 🔐 Authentification

### OAuth2

- [[00 OAuth2]] — se connecter sans donner son mot de passe à l'application, les mots à connaître
- [[01 OAuth2 — le parcours avec PKCE]] — les étapes, PKCE, `state`, `nonce`, `amr` et `acr`
- [[02 OAuth2 — coder la route authorize]] — l'ordre des contrôles, le code à usage unique, l'endpoint
- [[03 OAuth2 — pièges et limites]] — les confusions, ce qui est provisoire, l'état actuel
- [[04 OAuth2 — les règles des normes sur le code]] — MUST, SHOULD, MAY : expiration, usage unique, réutilisation et révocation
- [[05 OAuth2 — la base des codes et des jetons]] — la table des codes, et les tables prévues pour les utilisateurs et les jetons
- [[06 OAuth2 — appeler l'API et trouver le serveur]] — la discovery, le Bearer token, ce que l'API vérifie, la cible de chaque jeton

---

## 🗄️ EF Core

- [[00 EF Core]] — l'ORM : `DbContext`, `DbSet`, suivi des changements
- [[01 Configurer les entités (IEntityTypeConfiguration)]] — une classe de config par entité
- [[02 Migrations et dotnet ef]] — les commandes et les erreurs fréquentes
- [[03 Synchroniser des données externes (upsert)]] — importer des données sans doublon
- [[04 Concevoir le modèle de données]] — relations, normalisation, index, justifier ses choix
- [[05 Multi-tenant — filtre global et intercepteur]] — isoler les données de chaque client sans salir le `DbContext`

---

## 🐳 Docker

- [[00 Docker et .NET]] — image, conteneur, `Dockerfile` ou `docker-compose.yml`
- [[01 Docker Compose — base de données et API]] — la base seule, puis la base et l'API ensemble
- [[02 Mailpit — tester les emails en local]] — un faux serveur mail, et envoyer avec MailKit

---

## 🧪 Tests

- [[00 Tests .NET]] — NUnit, Moq, les conventions de nommage
- [[01 Tester sans dépendances externes]] — faux repositories, base en mémoire, faux serveur HTTP
- [[02 Tests d'intégration et couverture]] — `WebApplicationFactory`, couverture, tests en CI
- [[03 Gherkin avec Reqnroll]] — écrire des scénarios `Given / When / Then` et les lancer comme des tests

---

## 🧰 Outils

- [[00 Outils .NET]] — les outils du quotidien
- [[01 Rider — lancer l'API en local ou dans Docker]] — les configurations de lancement
- [[02 Tester l'API avec un fichier http]] — le fichier `.http` : des requêtes prêtes à lancer depuis l'IDE

---

## 🔌 API tierces

- [[00 API tierces]] — brancher un service externe : projet-feuille, client HTTP typé, appel direct ou synchronisation
- [[01 Cache et résilience]] — retry, circuit breaker, cache, dernière valeur connue

### Zabbix

- [[00 Zabbix]] — l'outil de supervision et ce qu'on en récupère
- [[01 Zabbix — les concepts]] — groupe, hôte, item, trigger, problème, acquittement
- [[02 Zabbix — l'API JSON-RPC]] — s'authentifier, appeler les méthodes, les pièges
- [[03 Zabbix — synchroniser dans sa base]] — le choix d'architecture et la correspondance des données
- [[04 Zabbix — pièges et limites]] — faux positifs, réponses vides, erreurs fréquentes
- [[05 Zabbix — les méthodes utilisées]] — les 4 méthodes appelées par la synchro, avec paramètres et réponses

---

## 🧭 Parcours conseillé

```mermaid
flowchart TD
    B[🧱 La base du C#] --> AR[🏛️ Architecture]
    AR --> A[⚙️ ASP.NET Core]
    A --> EF[🗄️ EF Core]
    EF --> D[🐳 Docker]
    D --> T[🧪 Tests]
    T --> API[🔌 API tierces]
```

---

## 🏷️ Tags du vault

Chaque note a au moins `#projet/csharp`, un `#type/…` et un `#statut/…`.

| Famille | Tags utilisés ici |
|---|---|
| `techno/` | `#techno/csharp` `#techno/dotnet` `#techno/efcore` `#techno/docker` `#techno/sqlserver` `#techno/mariadb` `#techno/zabbix` `#techno/rider` `#techno/nunit` `#techno/git` |
| `sujet/` | `#sujet/architecture` `#sujet/injection-de-dependances` `#sujet/configuration` `#sujet/securite` `#sujet/base-de-donnees` `#sujet/api-tierce` `#sujet/supervision` `#sujet/synchronisation` `#sujet/tests` `#sujet/debug` `#sujet/build` `#sujet/api-rest` `#sujet/auth` `#sujet/documentation` `#sujet/resilience` `#sujet/performance` `#sujet/qualite` `#sujet/evaluation` |
| `type/` | `#type/index` `#type/concept` `#type/guide` `#type/reference` `#type/decision` `#type/archi` `#type/setup` |
| `statut/` | `#statut/a-jour` `#statut/brouillon` |

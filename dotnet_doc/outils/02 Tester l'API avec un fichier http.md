---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - techno/rider
  - sujet/api-rest
  - sujet/tests
  - statut/a-jour
aliases:
  - Fichier .http
  - api.http
cree: 2026-11-23
maj: 2026-11-23
---

# Tester l'API avec un fichier `.http`

> [!abstract] En une phrase
> Un fichier `.http` est un **fichier texte de requêtes HTTP** qu'on lance d'un clic depuis l'IDE : il remplace Postman, il est versionné dans git et il sert d'exemple d'utilisation de l'API. À lire avant : [[00 ASP.NET Core]].

---

## 🧩 C'est quoi

Quand on crée un projet avec `dotnet new webapi`, .NET ajoute tout seul un fichier `MonApi.Api.http` à côté du `Program.cs`. Au départ, il ne teste que la route d'exemple `/weatherforecast`.

**Rider**, **Visual Studio** et **VS Code** (extension *REST Client*) affichent un bouton **▶ Run** à côté de chaque requête du fichier. On clique : la requête part vers l'API lancée en local, et la réponse s'affiche dans un panneau à côté.

> [!example] La métaphore
> Le fichier `.http`, c'est un **carnet de commandes déjà remplies** : au lieu de réécrire la commande au serveur à chaque fois, tu arraches la page et tu la tends.

---

## 🔍 Lire un fichier `.http`

```http
@MonApi_HostAddress = http://localhost:5034

### 1. Se connecter → copier le accessToken de la réponse
POST {{MonApi_HostAddress}}/api/auth/login
Content-Type: application/json

{
  "email": "admin@exemple.fr",
  "password": "<mot de passe de test>"
}

### 2. Une route protégée (remplacer <TOKEN>)
GET {{MonApi_HostAddress}}/api/auth/me
Authorization: Bearer <TOKEN>
```

| Code | Pourquoi |
|---|---|
| `@MonApi_HostAddress = …` | Une **variable**, réutilisée plus bas avec `{{MonApi_HostAddress}}` |
| `###` | **Sépare deux requêtes** ; le texte après sert de titre |
| `POST {{…}}/api/auth/login` | La **méthode** et l'**URL** |
| `Content-Type: …`, `Authorization: …` | Les **en-têtes** (*headers*), un par ligne |
| Ligne vide, puis `{ … }` | Le **corps** (*body*) envoyé, ici du JSON |

👉 Le format est **exactement ce qui circule sur le réseau** : méthode + URL, en-têtes, ligne vide, corps. Lire un `.http`, c'est apprendre HTTP en même temps.

---

## 🛠️ L'utiliser dans Rider

1. Lancer l'API (bouton ▶ de Rider ou `dotnet run`), et la base si besoin (`docker compose up -d`).
2. Ouvrir `MonApi.Api/MonApi.Api.http`.
3. Cliquer sur **▶** à gauche de la requête de login : la réponse contient le `accessToken`.
4. Le coller à la place de `<TOKEN>` dans les requêtes suivantes, puis les lancer une par une.

> [!tip] Simuler un autre domaine
> Une API **multi-tenant** qui choisit le client d'après le domaine (voir [[05 Multi-tenant — filtre global et intercepteur]]) se teste en local avec un en-tête `Host` :
> ```http
> GET {{MonApi_HostAddress}}/api/commandes
> Host: client-a.localhost
> ```

---

## ⚖️ `.http` ou Scalar ?

| Outil | Quand |
|---|---|
| **Fichier `.http`** | On est déjà dans le code ; on veut **rejouer** un scénario (login → action → vérif) ; on veut le **partager** via git |
| **Scalar / Swagger UI** | On découvre l'API ; on veut un **formulaire** généré depuis OpenAPI (voir [[07 Documenter l'API (OpenAPI)]]) |

> [!warning] Pas de vrais secrets dedans
> Le fichier est **versionné** : on n'y met que des identifiants **de test** et des jetons à coller à la main (`<TOKEN>`), jamais un vrai mot de passe ni une clé. Voir [[02 Garder les secrets hors du repo]].

---

## 🔗 Liens

- [[00 Outils .NET]] — les autres outils du quotidien
- [[05 Concevoir des endpoints REST]] — les routes qu'on teste ici
- [[07 Documenter l'API (OpenAPI)]] — l'autre façon de tester : Scalar

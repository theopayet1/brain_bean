---
tags:
  - projet/csharp
  - type/reference
  - techno/csharp
  - techno/dotnet
  - sujet/auth
  - sujet/securite
  - sujet/debug
  - statut/a-jour
aliases:
  - Pièges OAuth2
cree: 2026-12-01
maj: 2026-12-02
---

# OAuth2 — pièges et limites

> [!abstract] En une phrase
> Les mots qu'on confond facilement, les erreurs à éviter, et tout ce qui est **provisoire** dans la route `/authorize` du Security Server. À lire avant : [[02 OAuth2 — coder la route authorize]].

---

## 🔀 À ne pas confondre

| On confond… | …avec | La différence |
|---|---|---|
| Le **code** | L'**access token** | Le code s'échange **une fois** dans `/token`. L'access token sert à appeler l'API |
| L'empreinte du **code** (`CodeHash`) | Le **`code_challenge`** | La première est calculée par le **serveur** à partir du code, la deuxième par le **front** à partir du `code_verifier` |
| **Hacher** | **Signer** | Hacher donne une empreinte. Signer prouve **qui** a créé une donnée. Le code n'est **pas signé**, les JWT le sont |
| **Bits** | **Octets** | Le code fait 32 **octets**, soit 256 **bits** |
| Le **`state`** | Le **`nonce`** | Le `state` protège la **redirection**, le `nonce` protège l'**ID token** |
| **`amr`** | **`acr`** | `amr` dit **comment** on s'est connecté, `acr` dit **quel niveau** est atteint |
| L'**ID token** | L'**access token** | L'ID token est lu par le **front** (qui est connecté). L'API lit `sub` et `role` dans l'**access token**, **jamais** dans l'ID token |
| Un **scope** | Une **info utilisateur** | OAuth2 transporte la liste des scopes. OpenID Connect définit `openid`, `profile`, `email`, dont les infos arrivent dans l'ID token. `dossier.read` est un droit sur l'API, voir [[00 OAuth2]] |

> [!warning] `OpaqueToken` ne crée pas les tokens de connexion
> Malgré son nom, cette classe crée le **code** de `/authorize`. **Opaque** veut dire que la valeur ne contient **aucune information**, contrairement à un JWT.

---

## ⚠️ Les pièges

> [!failure] À éviter
> - Comparer la `redirect_uri` avec `StartsWith` : `https://client.example.pirate.fr` commence comme `https://client.example`.
> - Rediriger une erreur **avant** d'avoir vérifié le client et la `redirect_uri`.
> - Stocker le code **en clair**.
> - Vérifier qu'un code est libre, **puis** le marquer utilisé en **deux** opérations : deux appels en même temps peuvent passer.
> - Compter un paramètre **inconnu** en double comme une erreur : OAuth2 demande d'ignorer les paramètres inconnus.

> [!success] À faire
> - Comparer la `redirect_uri` **caractère par caractère**.
> - Refuser une méthode PKCE **absente** : pour la norme, elle vaut `plain`.
> - Renvoyer le `state` **sans le changer** : on l'encode pour l'URL, et le front retrouve la même valeur en le décodant.
> - Utiliser `303` après l'envoi d'un formulaire de connexion, et **jamais `307`**, qui renverrait le mot de passe au front.

---

## 🚧 Ce qui est provisoire

Dans le code, chaque point est marqué `//#todo`, avec la story ou l'élément attendu.

| Provisoire | Remplacé par | Quand |
|---|---|---|
| `DevelopmentUserSession` : `dev-user` est **toujours connecté** (poste de dev seulement) | La vraie session | DEV-16 |
| `NoUserSession` : hors du poste de dev, **personne n'est connecté** | La vraie session | DEV-16 |
| La page `503` si personne n'est connecté | La page de connexion | DEV-16 |
| `ConfigClientRepository` : clients lus dans `securityserver.json` | Un repository en base, qui refuse les clients **révoqués** | DEV-13 |

> [!note] Réglé le 2 décembre 2026
> Les codes étaient d'abord gardés **en mémoire** (`InMemoryAuthorizationCodeRepository`) : perdus au redémarrage et non partagés entre serveurs. Ils sont maintenant dans SQL Server, avec `EfAuthorizationCodeRepository`.

> [!warning] Jamais de `Development` sur un serveur en ligne
> Avec `AZURE_FUNCTIONS_ENVIRONMENT=Development`, **tout le monde** serait connecté en tant que `dev-user`, sans mot de passe.

---

## 📍 État actuel

État au 2 décembre 2026 :

| Élément | Statut |
|---|---|
| Règles de `/authorize`, endpoint et câblage | **rédigé** |
| Blocage de `dev-user` hors du poste de dev (`NoUserSession`) | **rédigé** |
| Essai avec le vrai serveur | **non démarré** |
| Tests xUnit, de l'endpoint et scénarios Gherkin | **rédigé** (ils passent en local), voir [[03 Gherkin avec Reqnroll]] |
| Tests lancés dans la CI | **non démarré** |
| Stockage partagé des codes (EF Core) | **rédigé** |
| Connexion réelle (DEV-16) et MFA (DEV-18) | **non démarré** |
| Route `/token` (DEV-08) | **non démarré** |

👉 Tant que la session est provisoire, `/authorize` **n'est pas utilisable en ligne**.

**Décision :** le client `caltech-web` est **`public`**. C'est un front dans le navigateur : il ne peut pas garder de **secret**, donc **PKCE est obligatoire** (**MUST**, [RFC 9700 §2.1.1](https://www.rfc-editor.org/rfc/rfc9700#section-2.1.1)), et `/token` ne vérifiera pas de secret.

---

## 🔗 Liens

- [[02 OAuth2 — coder la route authorize]] — le code dont parle cette note
- [[11 Pièges ASP.NET Core et EF Core]] — les autres erreurs déjà rencontrées
- [[00 OAuth2]] — le sommaire de la section

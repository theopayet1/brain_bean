---
tags:
  - projet/csharp
  - type/index
  - techno/csharp
  - techno/dotnet
  - sujet/auth
  - sujet/securite
  - statut/a-jour
aliases:
  - OAuth 2.0
  - CSharp — OAuth2
cree: 2026-12-01
maj: 2026-12-02
---

# OAuth2

> [!abstract] En une phrase
> **OAuth2** permet à une application d'obtenir un accès **sans jamais voir le mot de passe** de l'utilisateur : c'est un **serveur d'autorisation** qui connecte l'utilisateur, puis qui donne des jetons à l'application. À lire avant : [[06 Authentification et autorisation]].

> [!note] D'où viennent les exemples
> Le code vient d'un vrai projet, le **Security Server** (repo `MUSC-API`) : un serveur OAuth2 codé **sans bibliothèque d'authentification**. Côté code, cette section s'arrête à la route `/authorize`. La route `/token` n'est pas encore codée.

---

## 🧥 La métaphore : le vestiaire

> [!example] Se connecter = passer par le vestiaire
> - L'**application** t'envoie au vestiaire : elle ne s'occupe pas elle-même de ton manteau.
> - Le **vestiaire** vérifie qui tu es et te donne un **ticket** : c'est le **code**. Il sert **une seule fois**, et pas longtemps.
> - Tu rapportes le ticket à l'application : c'est la **redirection**.
> - L'application échange le ticket contre les **jetons**. Pour ça, elle doit aussi prouver que c'est bien elle qui t'a envoyé : c'est **PKCE**.

```mermaid
flowchart TD
    F["🌐 Application (front)"] -->|1. envoie le navigateur| A["Serveur d'autorisation<br/>/authorize"]
    A -->|2. redirection avec un code| F
    F -->|3. échange le code| T["Serveur d'autorisation<br/>/token"]
    T -->|4. donne les jetons| F
    F -->|5. appelle avec l'access token| API["API"]
```

---

## 🧩 Les mots à connaître

| Mot                        | Ce que ça veut dire                                                                                    |
| -------------------------- | ------------------------------------------------------------------------------------------------------ |
| **Serveur d'autorisation** | Celui qui connecte l'utilisateur et donne les jetons. Ici, le Security Server                          |
| **Client**                 | L'application qui demande la connexion (`caltech-web`), **pas** la personne                            |
| **`client_id`**            | L'identifiant de l'application, enregistré à l'avance. Il n'est **pas secret**                         |
| **`redirect_uri`**         | L'adresse où renvoyer l'utilisateur, elle aussi enregistrée à l'avance                                 |
| **Scope**                  | Ce que l'application demande (`openid`, `dossier.read`). Voir l'encadré plus bas                       |
| **Code d'autorisation**    | Le ticket à usage unique donné par `/authorize`                                                        |
| **PKCE**                   | La preuve que l'application qui échange le code est celle qui a lancé la connexion                     |
| **Access token**           | Le badge à montrer à l'API                                                                             |
| **ID token**               | Le jeton qui dit **qui** s'est connecté, et **comment**                                                |
| **OpenID Connect** (OIDC)  | Une couche **au-dessus** d'OAuth2, qui ajoute l'identité : le scope `openid`, l'ID token et le `nonce` |

> [!info] OAuth2 ou OpenID Connect ?
> **OAuth2** répond à « cette application a-t-elle **accès** ? ». **OpenID Connect** ajoute « **qui** est connecté ? ». Le Security Server utilise les deux.

> [!info] Qui définit les scopes ?
> - **OAuth2** se contente de **transporter** la liste des scopes ([RFC 6749 §3.3](https://www.rfc-editor.org/rfc/rfc6749#section-3.3)). Il n'en définit **aucun**.
> - **OpenID Connect** définit `openid`, `profile`, `email`, `address` et `phone` ([OIDC Core §5.4](https://openid.net/specs/openid-connect-core-1_0.html#ScopeClaims)). Les infos de l'utilisateur arrivent dans l'**ID token** : `openid` donne le `sub`, `profile` donne le `name`.
> - Un scope comme `dossier.read` est **inventé par chaque appli** : c'est un **droit sur l'API**, qui arrive dans l'**access token**.

| Scope | Défini par | Arrive dans | Lu par |
|---|---|---|---|
| `openid`, `profile`, `email` | OpenID Connect | L'**ID token** | Le **front** |
| `dossier.read` | L'appli | L'**access token** | L'**API** |

---

## 📚 Notes de la section

| Note | Contenu |
|---|---|
| [[01 OAuth2 — le parcours avec PKCE]] | Les étapes d'une connexion, PKCE, `state`, `nonce`, `amr` et `acr` |
| [[02 OAuth2 — coder la route authorize]] | Les couches, l'ordre des contrôles, le code à usage unique, l'endpoint |
| [[03 OAuth2 — pièges et limites]] | Les confusions fréquentes, ce qui est provisoire, ce qu'il reste à faire |
| [[04 OAuth2 — les règles des normes sur le code]] | MUST, SHOULD, MAY, et les règles sur l'expiration, l'usage unique, la réutilisation et la révocation du code |
| [[05 OAuth2 — la base des codes et des jetons]] | La table des codes, et les tables prévues pour les utilisateurs et les jetons |
| [[06 OAuth2 — appeler l'API et trouver le serveur]] | La discovery, l'access token envoyé à l'API, ce que l'API vérifie, et la cible de chaque jeton |

---

## 🔗 Liens

- [[csharp]] — accueil du vault
- [[06 Authentification et autorisation]] — JWT, refresh token et rôles
- [[10 Lien d'accès par email (jeton à durée limitée)]] — la même idée : une valeur aléatoire, dont on garde seulement l'empreinte

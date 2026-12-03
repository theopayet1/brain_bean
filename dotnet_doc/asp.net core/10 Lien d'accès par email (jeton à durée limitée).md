---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/dotnet
  - sujet/securite
  - sujet/auth
  - statut/a-jour
aliases:
  - Lien de suivi
  - Magic link
  - Jeton d'accès par email
cree: 2026-11-23
maj: 2026-11-23
---

# Lien d'accès par email (jeton à durée limitée)

> [!abstract] En une phrase
> Pour donner à quelqu'un **sans compte** l'accès à **une** donnée (son colis, sa commande, son dossier), on lui envoie un lien qui contient un **jeton secret aléatoire**. La base ne garde que **l'empreinte** du jeton, et le front **échange** le jeton contre une session courte. À lire avant : [[06 Authentification et autorisation]].

---

## 🧩 Le principe

```
https://exemple.fr/suivi/Xq7bK2pZ…   (43 caractères aléatoires)
```

> [!example] La métaphore
> C'est le **numéro de suivi d'un colis** : pas de compte, pas de mot de passe. Celui qui a le numéro voit le colis, et seulement ce colis.

**Pourquoi pas directement l'id de la donnée dans l'URL ?**
- Un id **qui se suit** (`/suivi/42`) se devine : on essaie 41, 43… c'est la faille **IDOR** ([[09 Autorisation et isolation des données (IDOR)]]).
- Un **`Guid`** sert déjà partout (URLs d'admin, logs, exports) : s'il fuit, l'accès fuit, et on ne peut pas le « changer ».
- Un **jeton à part** ne contient rien, se **révoque** et a sa **date d'expiration**.

---

## 🔐 Fabriquer le jeton et son empreinte

```csharp
public AccessLinkToken Create()
{
    var bytes = RandomNumberGenerator.GetBytes(32);   // 256 bits d'aléatoire cryptographique
    var token = Base64Url.EncodeToString(bytes);      // utilisable tel quel dans une URL
    return new AccessLinkToken(token, Hash(token));
}

public string Hash(string token)
    => Convert.ToHexStringLower(SHA256.HashData(Encoding.UTF8.GetBytes(token)));
```

| Code | Pourquoi |
|---|---|
| `RandomNumberGenerator` | Le générateur **cryptographique** (jamais `Random`, prévisible) |
| `Base64Url` | Pas de `+`, `/` ni `=` : rien à encoder dans l'URL |
| `SHA256` | La base ne stocke **que l'empreinte** : si elle fuit, aucun lien n'est utilisable |

> [!info] Pourquoi SHA-256 et pas BCrypt ?
> BCrypt est **volontairement lent** pour protéger les **mots de passe**, souvent courts et devinables. Ici le jeton est **long et totalement aléatoire** : il n'y a rien à deviner, un hachage rapide suffit.

La table :

| Colonne | Rôle |
|---|---|
| `token_hash` (unique) | L'empreinte, pour retrouver le lien |
| `resource_id` | La donnée à laquelle le lien donne accès (une seule) |
| `expires_at` | Fin de validité |
| `revoked_at` | `NULL` = actif ; renseigné quand on désactive le lien |

---

## 🔁 Échanger le jeton contre une session

```mermaid
sequenceDiagram
    participant C as Client (navigateur)
    participant F as Front
    participant A as API
    C->>F: ouvre /suivi/{jeton}
    F->>A: POST /api/suivi/session { token }
    A->>A: hash → lien actif et non expiré ?
    A-->>F: JWT 1 h (claim resource_id)
    F->>F: efface le jeton de l'URL (history.replaceState)
    F->>A: GET /api/suivi/ressource (Authorization: Bearer …)
    A-->>F: la donnée, et seulement elle
```

**Pourquoi ne pas renvoyer le jeton de l'URL à chaque appel ?** Une URL **fuit facilement** :

| Où | Exemple |
|---|---|
| Historique du navigateur | Ordinateur partagé |
| Logs serveur et proxy | Les URL y sont écrites en clair |
| En-tête `Referer` | La page charge une ressource externe |
| Captures d'écran, copier-coller | « Regarde ma commande » |

Avec l'échange, le jeton ne sert **qu'une fois par visite** ; ce qui circule ensuite est **court** (1 h), **limité** à une seule donnée, et **hors des URL**.

---

## ♻️ Usage unique ou réutilisable ?

| Cas | Choix |
|---|---|
| **Connexion** sans mot de passe (*magic link*) | **Usage unique**, durée courte (15 min à 24 h) |
| **Suivi** d'une donnée (colis, dossier) | **Réutilisable** jusqu'à expiration, **un seul lien actif** : en renvoyer un révoque l'ancien |

> [!tip] Usage unique sans course
> Pour qu'un double clic ne consomme pas le lien deux fois, on le marque utilisé avec un `UPDATE … WHERE id = @id AND is_used = 0` (`ExecuteUpdateAsync`) : si **0 ligne** est modifiée, quelqu'un est passé avant. C'est la **base** qui garantit l'unicité.

> [!success] Les autres protections
> - **Rate limiting** sur la route d'échange (voir [[06 Authentification et autorisation]]).
> - Même message d'erreur pour « inconnu », « expiré » et « révoqué ».
> - Si la personne se crée un **compte** plus tard : révoquer ses liens.

---

## 🔗 Liens

- [[09 Autorisation et isolation des données (IDOR)]] — pourquoi pas l'id dans l'URL
- [[06 Authentification et autorisation]] — JWT et rate limiting
- [[02 Mailpit — tester les emails en local]] — voir l'email envoyé pendant le dev

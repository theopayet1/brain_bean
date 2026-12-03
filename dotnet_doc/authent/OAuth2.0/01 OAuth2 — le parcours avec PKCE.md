---
tags:
  - projet/csharp
  - type/concept
  - techno/dotnet
  - sujet/auth
  - sujet/securite
  - statut/a-jour
aliases:
  - PKCE
  - Authorization Code Flow
  - code_challenge
  - nonce
cree: 2026-12-01
maj: 2026-12-02
---

# OAuth2 — le parcours avec PKCE

> [!abstract] En une phrase
> Le front envoie le navigateur sur le serveur d'autorisation, qui connecte l'utilisateur puis le **renvoie avec un code**. Le front échange ensuite ce code contre des jetons, en prouvant avec **PKCE** que c'est bien lui qui a lancé la connexion. À lire avant : [[00 OAuth2]].

---

## 🔁 Le parcours complet

Ce parcours s'appelle l'**Authorization Code Flow** (*parcours par code d'autorisation*).

```mermaid
sequenceDiagram
    actor U as Utilisateur (navigateur)
    participant F as Front
    participant S as Security Server
    F->>F: crée code_verifier, state et nonce
    F->>U: redirige vers /authorize (code_challenge, state, nonce)
    U->>S: GET /authorize
    S->>S: client_id et redirect_uri connus ?
    U->>S: se connecte
    S->>S: crée le code, stocke son empreinte (60 s)
    S-->>U: 302 vers redirect_uri?code&state
    U->>F: ouvre redirect_uri?code&state
    F->>F: le state est-il le mien ?
    F->>S: POST /token (code + code_verifier)
    S->>S: code valide ? SHA256(verifier) = challenge ?
    S-->>F: access token + ID token + refresh token
    F->>F: le nonce de l'ID token est-il le mien ?
```

| Étape | Route | Ce qu'elle fait |
|---|---|---|
| Demander la connexion | `/authorize` | Vérifie la demande, puis **donne un code** |
| Échanger le code | `/token` | Vérifie le code et PKCE, puis **donne les jetons** |

> [!info] Comment le front reçoit-il le code ?
> Le serveur n'appelle **jamais** le front. Il répond au **navigateur** « va à cette adresse » (`302`), et le code est **dans l'adresse**. C'est le même principe que « Se connecter avec Google » : on part chez Google, puis on revient sur le site.

---

## ⏱️ Les 60 secondes

Le code est créé **après** la connexion : l'utilisateur peut prendre son temps pour taper son mot de passe. Les **60 secondes** servent seulement au **front** pour échanger le code, ce qu'il fait tout seul.

| Élément | Durée (`securityserver.json`) |
|---|---|
| **Code** | 60 secondes |
| **Access token** | 10 minutes |
| **ID token** | 10 minutes |
| **Refresh token** | 14 jours |

> [!note] Des choix du projet, pas de la norme
> La norme dit seulement que le code doit être **court** (**MUST**), avec **10 minutes au maximum** (**SHOULD**). Les autres durées sont libres. Le détail est dans [[04 OAuth2 — les règles des normes sur le code]].

👉 Si le code a expiré, `/token` devra répondre `invalid_grant`, et le front relancera `/authorize`.

---

## 🔐 PKCE : prouver que c'est le même front

> [!example] Le billet déchiré
> On déchire un billet en deux : on en donne une moitié au départ et on garde l'autre. Pour récupérer le colis, il faut présenter la moitié qui **correspond**. Le **`code_challenge`** est la moitié donnée au départ, le **`code_verifier`** est celle que le front garde.

```mermaid
flowchart TD
    V["code_verifier<br/>secret aléatoire, gardé par le front"] -->|SHA-256 + Base64Url| C["code_challenge<br/>son empreinte"]
    C -->|envoyé à /authorize| S["Stocké avec le code"]
    V -->|envoyé plus tard à /token| R["Le serveur recalcule l'empreinte"]
    S --> Q{"Les deux sont-elles identiques ?"}
    R --> Q
    Q -->|oui| OK["✅ on donne les jetons"]
    Q -->|non| KO["❌ invalid_grant"]
```

**Pourquoi ?** Un code volé ne suffit plus : il faut aussi le `code_verifier`, qui n'est jamais passé par `/authorize`.

| `code_challenge_method` | Ce que ça veut dire | Security Server |
|---|---|---|
| `S256` | Le challenge est **l'empreinte** SHA-256 du secret | ✅ accepté |
| `plain` | Le challenge **est le secret**, en clair | ❌ `invalid_request` |
| absent | Vaut `plain` d'après la norme | ❌ `invalid_request` |

---

## 🧩 State, nonce, amr et acr

> [!example] Le ticket du pressing
> Tu déposes une veste et tu gardes le ticket **123**. La même étiquette est accrochée à la veste. Si on te rend une veste qui porte le **456**, tu la refuses. Le **`nonce`** fonctionne pareil : le front choisit un numéro et vérifie qu'il le retrouve dans l'**ID token**.

| Valeur      | Qui la crée | Où elle revient     | À quoi elle sert                                                                          | Niveau |
| ----------- | ----------- | ------------------- | ----------------------------------------------------------------------------------------- | ------ |
| **`state`** | Le front    | Dans la redirection | Vérifier que la **réponse** correspond à **sa** demande (protection **CSRF**)             | **SHOULD** (RFC 6749 §4.1.1) |
| **`nonce`** | Le front    | Dans l'ID token     | Vérifier que l'**ID token** correspond à **cette** connexion (protection contre le rejeu) | **MAY** dans le flux code (OIDC Core §3.1.2.1) |
| **`amr`**   | Le serveur  | Dans l'ID token     | **Comment** l'utilisateur s'est connecté (`pwd`, `otp`, `mfa`)                            | — |
| **`acr`**   | Le serveur  | Dans l'ID token     | Le **niveau** de sécurité atteint                                                         | — |

👉 Le sens de **SHOULD** et **MAY** est expliqué dans [[04 OAuth2 — les règles des normes sur le code]].

> [!warning] `amr` et `acr` ne viennent jamais du front
> Ils viennent de la **session** de l'utilisateur. Si le front pouvait les choisir, il pourrait faire croire qu'une MFA a été validée.

---

## 🔗 Liens

- [[02 OAuth2 — coder la route authorize]] — le code de la première moitié du parcours
- [[03 OAuth2 — pièges et limites]] — les mots à ne pas confondre
- [[06 OAuth2 — appeler l'API et trouver le serveur]] — la suite : utiliser l'access token
- [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749) — la norme OAuth2
- [RFC 7636](https://www.rfc-editor.org/rfc/rfc7636) — la norme PKCE
- [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) — le `nonce` et l'ID token

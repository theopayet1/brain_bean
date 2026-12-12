---
tags:
  - projet/vue
  - type/concept
  - techno/typescript
  - sujet/api
  - sujet/auth
  - statut/a-jour
aliases:
  - AdminHttpClient
  - AuthenticationHttpClient
  - Intercepteur en Vue
  - Héritage HttpClient
cree: 2026-12-11
maj: 2026-12-11
---

# Un client HTTP par rôle — hériter de `HttpClient`

> [!abstract] En une phrase
> Chaque partie de l'app a **son** client, une **sous-classe** de `HttpClient` qui n'ajoute que ce que son serveur exige : les cookies et le CSRF d'un côté, le jeton Bearer de l'autre. C'est l'équivalent d'un **intercepteur** Angular. Lire [[01 Le client HTTP commun]] avant.

---

## 🧩 Qui ajoute quoi

```mermaid
flowchart TD
    B["HttpClient (shared/http)"] --> A["AuthenticationHttpClient (authentication/api)"]
    B --> D["AdminHttpClient (admin/api)"]
    A --> A1["+ credentials: 'include'<br/>+ postFormWithCsrf()"]
    D --> D1["+ prepare() : Authorization: Bearer"]
```

| Client | Serveur | Ce qu'il ajoute | Instance |
|---|---|---|---|
| `AuthenticationHttpClient` | Le serveur d'authentification, pour ses propres pages | Les cookies `__Host-` sur chaque appel ; un formulaire protégé par le jeton anti-CSRF | `authenticationHttp` |
| `AdminHttpClient` | L'API d'administration | Le jeton d'accès en `Authorization: Bearer`, rafraîchi avant expiration | `adminHttp` |

> [!info] Un rôle n'utilise que son client
> `authentication/` importe `authenticationHttp`, `admin/` importe `adminHttp`. La classe de base est dans `shared/` justement pour que les deux en héritent **sans s'importer l'un l'autre**.

---

## 🔐 Ajouter un header : surcharger `prepare`

```ts
// admin/api/AdminHttpClient.ts
export type AccessTokenProvider = () => Promise<string | null>

export class AdminHttpClient extends HttpClient {
  private readonly getAccessToken: AccessTokenProvider

  constructor(baseUrl: string, getAccessToken: AccessTokenProvider = getFreshAccessToken) {
    super(baseUrl)
    this.getAccessToken = getAccessToken
  }

  protected override async prepare(request: PreparedRequest): Promise<PreparedRequest> {
    const token = await this.getAccessToken()
    if (token) {
      request.headers.set('Authorization', `Bearer ${token}`)
    }
    return request
  }
}

export const adminHttp = new AdminHttpClient(import.meta.env.VITE_API_BASE_URL)
```

| Code | Pourquoi |
|---|---|
| `extends HttpClient` | Récupère `get`, `post`, `put`, `delete` et tout le tronc commun |
| `super(baseUrl)` | Appelle le constructeur de la classe de base, obligatoire avant d'utiliser `this` |
| `protected override prepare` | `override` dit à TypeScript qu'on remplace une méthode existante : une faute de nom devient une erreur |
| Le fournisseur de jeton en paramètre | Le vrai par défaut ; un faux dans les tests, sans rien simuler d'autre |
| `export const adminHttp = new …` | **Une** instance pour tout le rôle, comme un service `providedIn: 'root'` |

> [!tip] Pourquoi un champ et pas `constructor(private readonly x)`
> Les **propriétés de paramètre** de TypeScript ne sont pas du JavaScript standard : elles ne passent pas avec l'option `erasableSyntaxOnly` qu'on retrouve de plus en plus. On déclare le champ, puis on l'affecte.

---

## 🍪 Ajouter des options et une méthode

```ts
// authentication/api/AuthenticationHttpClient.ts
export class AuthenticationHttpClient extends HttpClient {
  constructor(baseUrl: string) {
    super(baseUrl, { credentials: 'include' })     // 👈 cookies sur un appel vers une autre origine
  }

  async postFormWithCsrf(path: string, fields: Record<string, string>): Promise<void> {
    const { csrfToken } = await this.get('/login/csrf', isCsrfTokenResponse)
    await this.post(path, new URLSearchParams({ ...fields, csrf_token: csrfToken }), ignoreBody)
  }
}

export const authenticationHttp = new AuthenticationHttpClient(import.meta.env.VITE_AUTH_ISSUER)
```

| Code | Pourquoi |
|---|---|
| `credentials: 'include'` | La page et le serveur sont sur deux origines : sans ça, le navigateur n'envoie ni ne garde les cookies |
| `postFormWithCsrf` | Une méthode **construite sur** `get` et `post` : elle ne refait pas de `fetch` |
| Double submit | `/login/csrf` pose un cookie et renvoie la même valeur ; le serveur refuse si le champ `csrf_token` et le cookie diffèrent |

---

## ⚖️ Héritage ou options ?

| Besoin | Où le mettre |
|---|---|
| Une valeur fixe (`credentials`, timeout) | Les **options** du constructeur de `HttpClient` |
| Un header calculé à chaque requête (jeton) | Surcharger **`prepare`** |
| Un enchaînement d'appels propre à un serveur (CSRF puis formulaire) | Une **méthode** de la sous-classe, construite sur les 4 de base |

---

## 🔗 Liens

- [[03 Les modules API et les type guards]] — utiliser ces clients
- [[04 Les guards]] — le guard du router, à ne pas confondre avec un type guard

---
tags:
  - projet/vue
  - type/concept
  - techno/typescript
  - sujet/api
  - sujet/architecture
  - statut/a-jour
aliases:
  - HttpClient
  - Wrapper fetch
  - Erreurs HTTP typées
cree: 2026-12-11
maj: 2026-12-11
---

# Le client HTTP commun — `HttpClient`

> [!abstract] En une phrase
> Une classe qui enveloppe `fetch` pour **un serveur** : 4 méthodes visibles en haut (`get`, `post`, `put`, `delete`), un **tronc commun** `send` qu'elles appellent toutes, et des **erreurs typées**. Elle vit dans `shared/` car les deux rôles s'en servent. Lire [[00 Appeler une API dans Vue]] avant.

---

## 🧩 Pourquoi pas `fetch` directement

`fetch` tout seul ne gère ni le timeout, ni les erreurs HTTP (un 400 n'est **pas** une erreur pour `fetch`), ni la vérification des données. Sans client commun, chaque appel recopie ces 20 lignes.

| `fetch` brut | Avec `HttpClient` |
|---|---|
| Un 400 ou un 500 « réussit » | Lève une `HttpError` avec le statut |
| Peut attendre sans fin | Timeout de 10 s → `TimeoutError` |
| `await res.json() as User` : un cast, rien n'est vérifié | Un **type guard** vérifie la forme → sinon `InvalidResponseError` |
| Headers, cookies, JSON recopiés à chaque appel | Écrits une fois |

---

## 🔁 Le fichier, lu de haut en bas

```ts
export class HttpClient {
  constructor(baseUrl: string, options: HttpClientOptions = {}) { … }

  // ─── The four HTTP methods ───
  get<T>(path: string, guard: ResponseGuard<T>): Promise<T> {
    return this.send('GET', path, guard)
  }
  post<T>(path: string, body: RequestBody, guard: ResponseGuard<T>): Promise<T> {
    return this.sendWithBody('POST', path, body, guard)
  }
  put<T>(path: string, body: RequestBody, guard: ResponseGuard<T>): Promise<T> {
    return this.sendWithBody('PUT', path, body, guard)
  }
  delete<T>(path: string, guard: ResponseGuard<T>): Promise<T> {
    return this.send('DELETE', path, guard)
  }

  // ─── Hook for subclasses ───
  protected prepare(request: PreparedRequest): PreparedRequest | Promise<PreparedRequest> {
    return request
  }

  // ─── Shared by the four methods ───
  private sendWithBody<T>(method, path, body, guard): Promise<T> {
    return this.send(method, path, guard, encode(body))       // ce que POST et PUT ajoutent
  }

  private async send<T>(method, path, guard, content = {}): Promise<T> {
    const request = await this.prepare({ method, headers, body, credentials, signal: AbortSignal.timeout(…) })
    const response = await fetchOrThrow(new URL(path, this.baseUrl), request)
    const data = await readJson(response)
    if (!response.ok) throw new HttpError(response.status, data)
    if (!guard(data)) throw new InvalidResponseError()
    return data
  }
}
```

```mermaid
flowchart TD
    G["get / delete"] --> S["send : préparer, envoyer, vérifier"]
    P["post / put"] --> W["sendWithBody : encoder le corps"]
    W --> S
    S --> H["prepare : le hook des sous-classes"]
    S --> F["fetchOrThrow : fetch + NetworkError / TimeoutError"]
```

| Pièce | Pourquoi |
|---|---|
| Les 4 méthodes en haut, **une ligne chacune** | On voit l'API publique d'un coup d'œil ; tout le reste est en dessous |
| `send` | Le seul endroit où l'on construit, envoie et vérifie : **aucun code dupliqué** entre les 4 méthodes |
| `sendWithBody` | Ce que POST et PUT ont **en plus** : encoder le corps |
| `protected prepare` | Le seul point qu'une sous-classe surcharge (voir [[02 Un client HTTP par rôle]]) |
| `private` | Une sous-classe ne peut pas contourner le tronc commun |
| `AbortSignal.timeout(ms)` | Annule la requête au bout du délai |
| `new URL(path, baseUrl)` | Construit l'URL proprement à partir de l'adresse du serveur |

> [!info] Toujours un guard
> Chaque méthode prend un **type guard** : la réponse est vérifiée avant d'être utilisée. Quand la réponse ne sert à rien (un 204), on passe `ignoreBody`. Pas de surcharges : les 4 méthodes ont la même forme.

---

## 📦 Le corps de la requête

```ts
function encode(body: RequestBody): EncodedBody {
  return body instanceof URLSearchParams
    ? { body }                                                  // formulaire
    : { body: JSON.stringify(body), headers: { 'Content-Type': 'application/json' } }
}
```

| On passe | C'est envoyé en | Content-Type |
|---|---|---|
| Un objet `{ name: 'a' }` | JSON | `application/json`, ajouté par le client |
| `new URLSearchParams({ email })` | Formulaire | `application/x-www-form-urlencoded`, ajouté par `fetch` lui-même |

---

## ⚠️ Les erreurs typées

```ts
export abstract class HttpClientError extends Error {
  abstract readonly kind: 'network' | 'timeout' | 'http' | 'invalid-response'
}
```

| Erreur | `kind` | Quand |
|---|---|---|
| `NetworkError` | `'network'` | Pas de réponse : hors ligne, DNS, refus CORS |
| `TimeoutError` | `'timeout'` | Pas de réponse avant le délai |
| `HttpError` | `'http'` | Statut hors 200-299 ; garde `status` et `body` (souvent un ProblemDetails) |
| `InvalidResponseError` | `'invalid-response'` | 2xx, mais la forme ne passe pas le guard |

Toutes héritent de `HttpClientError` : un seul `instanceof HttpClientError` les attrape toutes, et `kind` permet un `switch`.

> [!warning] `fetch` ne dit pas pourquoi il a échoué
> Un refus CORS, une coupure réseau et un serveur éteint donnent tous la même `TypeError`. D'où une seule `NetworkError` : inutile de deviner.

---

## 🔗 Liens

- [[02 Un client HTTP par rôle]] — ajouter cookies, CSRF ou Bearer
- [[03 Les modules API et les type guards]] — écrire un guard

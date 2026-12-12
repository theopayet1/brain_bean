---
tags:
  - projet/vue
  - type/guide
  - techno/vitest
  - techno/typescript
  - sujet/tests
  - sujet/api
  - statut/a-jour
aliases:
  - stubFetch
  - Mock fetch Vitest
cree: 2026-12-11
maj: 2026-12-11
---

# Tester un client HTTP — un faux `fetch` dans Vitest

> [!abstract] En une phrase
> On ne lance pas de serveur pour tester un client HTTP : on **remplace `fetch`** par une fausse fonction qui renvoie des réponses écrites à l'avance, puis on vérifie **ce qui a été envoyé** et **ce qui a été renvoyé**. Lire [[03 Les modules API et les type guards]] avant.

---

## 🧩 Le faux `fetch`, écrit une fois

```ts
// shared/http/__tests__/fakeFetch.ts
import { vi } from 'vitest'

export function answer(status: number, body?: unknown): Response {
  return new Response(body === undefined ? null : JSON.stringify(body), { status })
}

export function stubFetch(...answers: (Response | Error)[]) {
  const fetchMock = vi.fn<typeof fetch>()
  for (const next of answers) {
    if (next instanceof Error) fetchMock.mockRejectedValueOnce(next)
    else fetchMock.mockResolvedValueOnce(next)
  }
  vi.stubGlobal('fetch', fetchMock)
  return fetchMock
}

export function sentRequest(fetchMock: ReturnType<typeof stubFetch>, call = 0) {
  const [url, init] = fetchMock.mock.calls[call] ?? []
  return { url: String(url), init: init ?? {} }
}
```

| Code | Pourquoi |
|---|---|
| `new Response(…)` | Une vraie réponse du navigateur (Node la fournit aussi) : `ok`, `status`, `json()` marchent comme en vrai |
| `mockResolvedValueOnce` | Chaque appel prend la réponse suivante : on teste un enchaînement (CSRF **puis** formulaire) |
| `mockRejectedValueOnce(new TypeError())` | Simule une coupure réseau |
| `vi.stubGlobal('fetch', …)` | Remplace le `fetch` global pour le test |
| `sentRequest` | Relit l'URL et les options envoyées pour les vérifier |

> [!info] Un seul fichier d'aide pour tous les tests
> Les tests du client commun, de `AuthenticationHttpClient` et de `AdminHttpClient` importent le même `fakeFetch.ts` : pas de faux `fetch` recopié.

---

## 🔁 Les cas à couvrir

```ts
afterEach(() => vi.unstubAllGlobals())      // 👈 remet le vrai fetch après chaque test

it('turns a non-2xx answer into an HttpError', async () => {
  stubFetch(answer(400, { title: 'Sign-in failed.' }))

  const error = await client.delete('/items/1', ignoreBody).catch((caught: unknown) => caught)

  expect(error).toBeInstanceOf(HttpError)
  expect(error).toMatchObject({ status: 400, body: { title: 'Sign-in failed.' } })
})

it('turns the timeout abort into a TimeoutError', async () => {
  stubFetch(new DOMException('The operation timed out.', 'TimeoutError'))
  await expect(client.get('/items/1', isItem)).rejects.toBeInstanceOf(TimeoutError)
})
```

| Pièce testée | Cas |
|---|---|
| Les 4 méthodes | Bonne méthode HTTP, bonne URL, réponse vérifiée par le guard |
| Le corps | Objet → JSON + `Content-Type` ; `URLSearchParams` → formulaire, sans `Content-Type` JSON |
| Les erreurs | 4xx → `HttpError`, guard refusé → `InvalidResponseError`, `TypeError` → `NetworkError`, timeout → `TimeoutError` |
| Client d'authentification | CSRF puis formulaire avec `csrf_token`, cookies sur les deux ; pas de formulaire si la réponse CSRF est mal formée |
| Client admin | Bearer présent avec un jeton, absent sans jeton (fournisseur de jeton passé au constructeur) |

> [!tip] Tester le cas qui échoue
> Les cas d'erreur sont les plus utiles : c'est là qu'un client mal écrit laisse passer un 400 comme un succès.

---

## 🔗 Liens

- [[01 Le client HTTP commun]] — ce qu'on teste
- [[00 Tests web]] — Vitest *(lien valable dans brain_bean)*

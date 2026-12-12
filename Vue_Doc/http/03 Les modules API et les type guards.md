---
tags:
  - projet/vue
  - type/guide
  - techno/vue
  - techno/typescript
  - sujet/api
  - statut/a-jour
aliases:
  - loginApi
  - usersApi
  - Type guard
  - isRecord
cree: 2026-12-11
maj: 2026-12-11
---

# Les modules API et les type guards — utiliser le client dans un écran

> [!abstract] En une phrase
> Un écran n'appelle jamais le client HTTP directement : il appelle un **module API** (`loginApi.ts`, `usersApi.ts`) qui connaît l'URL, **vérifie la réponse** avec un type guard et transforme les erreurs en message métier. Lire [[02 Un client HTTP par rôle]] avant.

---

## 🧩 Un type guard : vérifier au lieu de caster

Une donnée qui vient du réseau est **inconnue** (`unknown`) : le serveur peut changer, se tromper, ou être un autre serveur. `as User` ne vérifie rien, il fait juste taire TypeScript.

```ts
// shared/isRecord.ts : la première marche de chaque guard
export function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}
```

```ts
export interface User { id: string; email: string }

const isUser = (data: unknown): data is User =>
  isRecord(data) && typeof data.id === 'string' && typeof data.email === 'string'

const isUserList = (data: unknown): data is User[] => Array.isArray(data) && data.every(isUser)
```

| Code | Pourquoi |
|---|---|
| `data is User` | Le **prédicat de type** : si la fonction renvoie `true`, TypeScript traite `data` comme un `User` |
| `isRecord(data)` d'abord | Après ça, on peut lire `data.id` sans erreur de type |
| `data.every(isUser)` | Un guard se compose : la liste réutilise celui d'un élément |
| `ignoreBody` | Le guard « tout passe », pour une réponse qu'on n'utilise pas |

> [!failure] À éviter
> `const user = (await res.json()) as User` : si le serveur renvoie autre chose, l'erreur apparaît trois écrans plus loin, au lieu d'ici.

---

## 🔁 Le module API

```ts
// admin/api/usersApi.ts
import { adminHttp } from './AdminHttpClient'
import { ignoreBody } from '@/shared/http/HttpClient'

export const listUsers = () => adminHttp.get('/users', isUserList)
export const deleteUser = (id: string) => adminHttp.delete(`/users/${id}`, ignoreBody)
```

```ts
// authentication/api/loginApi.ts
import { authenticationHttp } from './AuthenticationHttpClient'
import { HttpClientError } from '@/shared/http/httpErrors'

export class SignInFailedError extends Error {}

export async function signIn(email: string, password: string): Promise<void> {
  try {
    await authenticationHttp.postFormWithCsrf('/login', { email, password })
  } catch (error) {
    if (error instanceof HttpClientError) throw new SignInFailedError()
    throw error
  }
}
```

| Choix | Pourquoi |
|---|---|
| Des **fonctions** exportées, nommées par l'action (`listUsers`, `signIn`) | L'écran lit ce qu'il fait, pas comment c'est envoyé |
| Le fichier en camelCase (`loginApi.ts`) | Il exporte des fonctions, pas une classe ([[03 Conventions de nommage Vue]]) |
| `catch` → `SignInFailedError` | Réseau, délai ou 400 : pour l'utilisateur c'est la même chose, un échec de connexion. Le module traduit les erreurs techniques en erreur **métier** |
| `throw error` pour le reste | Un vrai bug (une erreur de programmation) ne doit pas être caché derrière « mauvais mot de passe » |

---

## 🖥️ Dans la vue

```vue
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { listUsers, type User } from '@/admin/api/usersApi'

const users = ref<User[]>([])
const error = ref<string | null>(null)

onMounted(async () => {
  try {
    users.value = await listUsers()     // Bearer ajouté tout seul par adminHttp
  } catch {
    error.value = 'The users could not be loaded. Try again later.'
  }
})
</script>
```

| Étage | Sait | Ne sait pas |
|---|---|---|
| La vue | Quoi afficher, quel message | L'URL, les headers, `fetch` |
| Le module API | L'URL, la forme des données, l'erreur métier | Comment on s'authentifie |
| Le client | Cookies, jeton, timeout | Ce que l'écran affiche |

> [!warning] Le message affiché ne vient pas du serveur
> On ne montre pas `error.body.title` tel quel : le texte affiché est choisi par le front, en clair, avec une action (« Try again later »). Le détail technique va dans la console, jamais un jeton ni un mot de passe.

---

## 🔗 Liens

- [[04 Tester un client HTTP]] — tester un module API sans serveur
- [[03 TypeScript dans Vue]] — pourquoi pas de `any` ni de cast

---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - sujet/architecture
  - statut/a-jour
aliases:
  - Singleton Vue
  - Pinia
  - État global Vue
cree: 2026-12-10
maj: 2026-12-10
---

# Partager un état — singleton ou Pinia

> [!abstract] En une phrase
> Pour que **toute l'app voie la même donnée** (l'utilisateur connecté, par exemple), on déclare le `ref` **hors de la fonction**, au niveau du module. C'est le `providedIn: 'root'` de Vue. Lire [[01 Les composables]] avant.

---

## 🧩 Pourquoi ça marche

Un module ES n'est **exécuté qu'une seule fois**, au premier `import`. Une variable déclarée en haut du fichier est donc **la même pour tous** ceux qui l'importent.

```ts
// useCurrentUser.ts
import { ref, computed } from 'vue'

const user = ref<User | null>(null)           // 👈 hors de la fonction : partagé

export function useCurrentUser() {
  const isSignedIn = computed(() => user.value !== null)

  function setUser(next: User | null) {
    user.value = next
  }

  return { user, isSignedIn, setUser }
}
```

| Où est le `ref` | Résultat | Équivalent Angular |
|---|---|---|
| **Dans** la fonction | Un état par composant | Service dans `providers` du composant |
| **Hors** de la fonction | Un état unique pour toute l'app | Service `providedIn: 'root'` |

> [!example] Métaphore
> Un `ref` dans la fonction, c'est **un carnet par élève**. Un `ref` hors de la fonction, c'est **le tableau de la classe** : tout le monde lit et écrit au même endroit.

---

## 🔁 Quand passer à Pinia

**Pinia** est le *store* officiel de Vue. Il fait la même chose, avec en plus les outils de debug (Vue DevTools) et une structure imposée.

| Situation | Choix |
|---|---|
| Un ou deux petits états partagés | Un module avec un `ref` en haut, comme ci-dessus |
| Beaucoup d'états partagés, plusieurs personnes dessus | **Pinia** |

> [!warning] Données sensibles
> Un état partagé vit **en mémoire** : il disparaît au rechargement de la page. C'est voulu pour des secrets comme un jeton d'accès, qu'on ne met **jamais** dans `localStorage`, lisible par n'importe quel script de la page.

---

## 🔗 Liens

- [[00 Les composables]] — le sommaire de la section
- [[04 Les guards]] — un guard lit souvent cet état partagé

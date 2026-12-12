---
tags:
  - projet/vue
  - type/concept
  - techno/vue
  - sujet/cycle-de-vie
  - statut/a-jour
aliases:
  - onMounted
  - Hooks de cycle de vie Vue
cree: 2026-12-10
maj: 2026-12-10
---

# Le cycle de vie d'un composant

> [!abstract] En une phrase
> Un composant **naît, s'affiche, se met à jour puis disparaît**. Les fonctions `onMounted`, `onUnmounted`… permettent d'agir à chaque étape, comme `ngOnInit` et `ngOnDestroy`. Lire [[04 Props et emits]] avant.

---

## 🧩 Les étapes

```mermaid
stateDiagram-v2
    [*] --> Setup : script setup exécuté
    Setup --> Monte : onMounted
    Monte --> Monte : onUpdated (une donnée a changé)
    Monte --> Demonte : onUnmounted
    Demonte --> [*]
```

| Vue | Angular | Quand l'utiliser |
|---|---|---|
| Le corps de `<script setup>` | `constructor` | Créer les `ref`, préparer l'état |
| `onMounted` | `ngOnInit` / `ngAfterViewInit` | Charger des données, toucher le DOM |
| `onUpdated` | `ngAfterViewChecked` | Rarement utile |
| `onUnmounted` | `ngOnDestroy` | Nettoyer : timers, écouteurs, requêtes en cours |

---

## 🔁 Exemple : charger puis nettoyer

```vue
<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

const users = ref<User[]>([])
const controller = new AbortController()

onMounted(async () => {
  users.value = await fetchUsers(controller.signal)
})

onUnmounted(() => {
  controller.abort()   // 👈 on quitte l'écran : on annule la requête
})
</script>
```

| Code | Pourquoi |
|---|---|
| `onMounted(async () => …)` | Le composant est affiché : on peut charger ses données |
| `AbortController` | Permet d'**annuler** la requête si on quitte l'écran avant la réponse |
| `onUnmounted` | Sans nettoyage, la réponse arriverait sur un composant qui n'existe plus |

> [!tip] Réagir à un changement
> Pour lancer du code quand une donnée change (≈ `ngOnChanges`), on utilise `watch(source, (nouveau) => { … })`.

---

## 🔗 Liens

- [[00 Les composants Vue]] — le sommaire de la section
- [[01 Les composables]] — un composable peut aussi utiliser `onMounted`

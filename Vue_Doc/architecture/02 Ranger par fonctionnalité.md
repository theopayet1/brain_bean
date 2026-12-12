---
tags:
  - projet/vue
  - type/guide
  - techno/vue
  - sujet/architecture
  - statut/a-jour
aliases:
  - Arborescence Vue
  - Feature folders Vue
  - Où mettre un service Vue
cree: 2026-12-10
maj: 2026-12-11
---

# Ranger par fonctionnalité — les dossiers d'un projet Vue

> [!abstract] En une phrase
> On regroupe **ce qui change ensemble** dans un dossier par fonctionnalité, plutôt que tout trier par type à l'échelle de l'app (`views/`, `services/`…). **À l'intérieur** d'une fonctionnalité, un petit tri par type (`api/`, `components/`) garde le dossier lisible. Lire [[01 View ou component]] avant.

---

## 🧩 Par type ou par fonctionnalité

| Par type pour toute l'app (modèle de départ) | Par fonctionnalité |
|---|---|
| `views/`, `components/`, `services/` | `admin/`, `authentication/`, `shared/` |
| Une modification touche 3 dossiers | Une modification reste **dans un dossier** |
| `views/` et `services/` grossissent sans fin | Chaque dossier reste petit |
| N'importe quel écran peut importer n'importe quel service | Une fonctionnalité **n'importe pas** une autre |

---

## 🗂️ L'arborescence

```text
src/
├── main.ts                   # démarre l'app
├── App.vue                   # <RouterView /> seulement
├── router/index.ts           # assemble les routes des fonctionnalités, ne connaît aucun écran
├── shared/                   # code de toute l'app : http/HttpClient.ts, isRecord.ts
├── components/               # BaseField, BaseButton, BaseAlert… + icons/
├── assets/styles/            # tokens, outils SCSS, style global
└── authentication/           # une fonctionnalité
    ├── routes.ts             # = AuthRoutingModule
    ├── api/                  # les « services » de la fonctionnalité
    │   ├── AuthenticationHttpClient.ts   # son client HTTP (sous-classe de HttpClient)
    │   └── loginApi.ts
    ├── components/           # pièces partagées par plusieurs écrans de la fonctionnalité
    └── signin/               # un dossier par écran
        ├── SignInView.vue    # la page, seule à la racine du dossier
        ├── components/       # pièces de cette page seulement
        │   ├── SignInBrandPanel.vue
        │   └── SignInFormPanel.vue
        └── __tests__/
```

> [!example] Exemple réel
> C'est l'arborescence de **MUSC-FRONT**. Son dossier `admin/` a exactement la même forme : `routes.ts`, `api/`, `home/HomeView.vue`.

---

## 🔁 Où va chaque fichier

| Le fichier sert à… | Il va dans | Équivalent Angular |
|---|---|---|
| Toute l'app (appel HTTP, erreurs) | `shared/` | Service `providedIn: 'root'` d'un `CoreModule` |
| Toutes les pages, comme brique d'interface | `components/BaseXxx.vue` | `SharedModule` |
| Une fonctionnalité, pour parler à l'API | `<fonctionnalité>/api/xxxApi.ts` | Service fourni dans le `FeatureModule` |
| Plusieurs écrans d'une même fonctionnalité | `<fonctionnalité>/components/` | Composant déclaré dans le `FeatureModule` |
| Un seul écran | `<écran>/components/` | — |

> [!info] Un « service » Vue, c'est quoi ici
> Deux pièces dans `api/` : le **client HTTP du rôle** (une classe qui hérite de `HttpClient`) et des **modules** `xxxApi.ts` = des fonctions exportées, sans état, qui l'utilisent. L'état (erreur, chargement) reste dans la **vue**. Voir [[00 Appeler une API dans Vue]], et [[01 Les composables]] pour la différence avec un composable.

---

## ❓ Les questions qu'on se pose

| Question | Réponse |
|---|---|
| Faut-il un fichier « module » ? | **Non**, le dossier suffit |
| Faut-il un `routes.ts` ? | Oui dès que la fonctionnalité a **plusieurs routes** ([[01 Déclarer les routes]]) |
| Pourquoi pas un `services/` pour toute l'app ? | Il mélangerait les appels de fonctionnalités qui ne doivent pas se connaître. Le regroupement se fait **dans** la fonctionnalité (`api/`), et ce qui est vraiment commun dans `shared/` |
| Sous-dossier ou fichier direct ? | **Sous-dossier** dès qu'un écran a plusieurs fichiers à lui |
| Deux fonctionnalités ont besoin du même code ? | Il monte dans `shared/` ou `components/`. Elles ne s'importent **pas** entre elles |
| Où vont les tests ? | À côté du code testé, dans `__tests__/xxx.spec.ts` |

> [!failure] À éviter
> - Un dossier `services/` ou `views/` pour toute l'app.
> - Une fonctionnalité qui importe le dossier d'une autre : leur code s'emmêle.
> - Une vue noyée au milieu de ses composants et de ses appels API : elle doit être seule à la racine de son dossier.

---

## 🔗 Liens

- [[03 Conventions de nommage Vue]] — comment nommer les fichiers
- [[07 Les composants de base]] — ce qui va dans `src/components/`
- [[00 Architecture d'un projet Vue]] — le sommaire de la section

---
tags:
  - projet/brain-bean
  - type/index
  - sujet/injection-de-dependances
  - statut/a-jour
genere: true
---

# 🧠 Sujet — injection-de-dependances

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/injection-de-dependances` : **9 notes** dans **4 vaults** (Vue_Doc, doc_C-plus, doc_kotlin, dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/composables/01 Les composables|01 Les composables]] — Un composable est une simple fonction useXxx() qui regroupe des ref, des computed et des fonctions, pour les réutiliser dans plusieurs co…

---

## 📁 doc_C-plus

- [[doc_C-plus/06 Architecture/03 Les ports (interfaces)|03 Les ports (interfaces)]] — Un port est une interface (classe abstraite C++) rangée dans application/ports/, qui dit ce dont l'application a besoin du monde extérieu…
- [[doc_C-plus/06 Architecture/04 Les services (cas d'usage)|04 Les services (cas d'usage)]] — Un service regroupe les cas d'usage d'un domaine fonctionnel (« ajouter un livre », « marquer comme lu ») : il reçoit ses ports par son c…
- [[doc_C-plus/06 Architecture/06 La racine de composition|06 La racine de composition]] — La racine de composition est le seul endroit qui connaît toutes les couches : le main() de src/app/.
- [[doc_C-plus/09 Tests/02 Tester un service avec des faux|02 Tester un service avec des faux]] — Un service reçoit ses ports par son constructeur (04 Les services (cas d'usage)).
- [[doc_C-plus/10 Tutoriel/05 Étape 5 — le service|05 Étape 5 — le service]] — On crée la couche application : les ports (IBooks, IClock) et le service BookService qui les utilise.

---

## 📁 doc_kotlin

- [[doc_kotlin/architecture/00 Architecture|00 Architecture]] — La Clean Architecture range l'app en 3 couches : UI (afficher), Domain (le métier) et Data (les données).
- [[doc_kotlin/architecture/05 Koin (injection de dépendances)|05 Koin (injection de dépendances)]] — Koin est une bibliothèque qui fait l'injection de dépendances (DI) : au lieu que chaque classe fabrique elle-même les objets dont elle a…

---

## 📁 dotnet_doc

- [[dotnet_doc/architecture/02 Injection de dépendances en .NET|02 Injection de dépendances en .NET]] — .NET a un conteneur d'injection de dépendances intégré : au démarrage, on déclare « quand quelqu'un demande IUserRepository, donne-lui un…

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

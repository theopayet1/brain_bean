---
tags:
  - projet/brain-bean
  - type/index
  - sujet/tests
  - statut/a-jour
genere: true
---

# 🧠 Sujet — tests

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/tests` : **16 notes** dans **3 vaults** (Vue_Doc, doc_C-plus, dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/http/04 Tester un client HTTP|04 Tester un client HTTP]] — On ne lance pas de serveur pour tester un client HTTP : on remplace fetch par une fausse fonction qui renvoie des réponses écrites à l'av…

---

## 📁 doc_C-plus

- [[doc_C-plus/05 Construire/08 Script de vérification avant commit|08 Script de vérification avant commit]] — Un script PowerShell lance tout ce qui doit être vert avant un commit — format C++, vérifications du frontend, build debug avec AddressSa…
- [[doc_C-plus/06 Architecture/07 Vérifier les couches automatiquement|07 Vérifier les couches automatiquement]] — Une règle d'architecture qui n'est pas vérifiée finit par être violée.
- [[doc_C-plus/07 Interface/12 Travailler l'interface sans le C++|12 Travailler l'interface sans le C++]] — Recompiler le C++ à chaque retouche de CSS serait très lent.
- [[doc_C-plus/09 Tests/00 Tests C++|00 Tests C++]] — Chaque couche a son exécutable de tests, qui ne lie que cette couche : les tests du domaine tournent sans base ni fenêtre, ceux de l'appl…
- [[doc_C-plus/09 Tests/01 doctest — premiers tests|01 doctest — premiers tests]] — doctest est une bibliothèque de tests en un seul en-tête : on écrit TEST_CASE("ce qu'on vérifie"), on y met des CHECK(condition), et il f…
- [[doc_C-plus/09 Tests/02 Tester un service avec des faux|02 Tester un service avec des faux]] — Un service reçoit ses ports par son constructeur (04 Les services (cas d'usage)).
- [[doc_C-plus/09 Tests/03 Tester la base de données|03 Tester la base de données]] — Les dépôts SQLite se testent sur une vraie base, dans un fichier temporaire unique par test, supprimé à la fin.
- [[doc_C-plus/09 Tests/04 Tester le pont|04 Tester le pont]] — Comme le pont reçoit un texte et renvoie un texte, on le teste sans fenêtre : on lui passe une demande JSON et on compare la réponse cara…

---

## 📁 dotnet_doc

- [[dotnet_doc/asp.net core/12 Vérifier la doc de l'API par des tests|12 Vérifier la doc de l'API par des tests]] — Une doc écrite à la main finit toujours par mentir : quelqu'un ajoute une route et oublie ses ///.
- [[dotnet_doc/docker/02 Mailpit — tester les emails en local|02 Mailpit — tester les emails en local]] — Mailpit est un faux serveur mail lancé dans Docker : l'API lui envoie ses emails comme à un vrai serveur, mais rien ne part ; on les lit…
- [[dotnet_doc/outils/02 Tester l'API avec un fichier http|02 Tester l'API avec un fichier http]] — Un fichier .http est un fichier texte de requêtes HTTP qu'on lance d'un clic depuis l'IDE : il remplace Postman, il est versionné dans gi…
- [[dotnet_doc/tests/00 Tests .NET|00 Tests .NET]] — Un test unitaire vérifie un petit morceau de code tout seul, sans base de données ni réseau.
- [[dotnet_doc/tests/01 Tester sans dépendances externes|01 Tester sans dépendances externes]] — Un test unitaire ne doit dépendre ni d'une API tierce, ni de la base, ni de l'heure qu'il est.
- [[dotnet_doc/tests/02 Tests d'intégration et couverture|02 Tests d'intégration et couverture]] — Les tests unitaires vérifient une classe seule (00 Tests .NET).
- [[dotnet_doc/tests/03 Gherkin avec Reqnroll|03 Gherkin avec Reqnroll]] — Gherkin décrit un comportement avec des phrases (Given, When, Then).

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

---
tags:
  - projet/brain-bean
  - type/index
  - sujet/architecture
  - statut/a-jour
genere: true
---

# 🧠 Sujet — architecture

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/architecture` : **46 notes** dans **4 vaults** (Vue_Doc, doc_C-plus, doc_kotlin, dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/architecture/00 Architecture d'un projet Vue|00 Architecture d'un projet Vue]] — Vue n'impose aucune arborescence : cette section explique comment ranger un projet pour qu'il reste lisible.
- [[Vue_Doc/architecture/01 View ou component|01 View ou component]] — Techniquement tout est un composant.
- [[Vue_Doc/architecture/02 Ranger par fonctionnalité|02 Ranger par fonctionnalité]] — On regroupe ce qui change ensemble dans un dossier par fonctionnalité, plutôt que tout trier par type à l'échelle de l'app (views/, servi…
- [[Vue_Doc/architecture/03 Conventions de nommage Vue|03 Conventions de nommage Vue]] — Le Style Guide officiel de Vue ne parle pas de dossiers, seulement de noms.
- [[Vue_Doc/composables/00 Les composables|00 Les composables]] — Ce qui remplace les services Angular : des fonctions qu'on importe, sans classe ni injection.
- [[Vue_Doc/composables/01 Les composables|01 Les composables]] — Un composable est une simple fonction useXxx() qui regroupe des ref, des computed et des fonctions, pour les réutiliser dans plusieurs co…
- [[Vue_Doc/composables/02 Partager un état|02 Partager un état]] — Pour que toute l'app voie la même donnée (l'utilisateur connecté, par exemple), on déclare le ref hors de la fonction, au niveau du module.
- [[Vue_Doc/http/01 Le client HTTP commun|01 Le client HTTP commun]] — Une classe qui enveloppe fetch pour un serveur : 4 méthodes visibles en haut (get, post, put, delete), un tronc commun send qu'elles appe…
- [[Vue_Doc/la base/01 Vue pour un dev Angular|01 Vue pour un dev Angular]] — Chaque brique d'Angular (version avec NgModule) a son équivalent Vue, presque toujours plus simple.
- [[Vue_Doc/scss/04 Organiser les fichiers SCSS|04 Organiser les fichiers SCSS]] — Les outils (tokens, mixins, points de rupture) sont des partials qui ne génèrent aucun CSS, rassemblés par _tools.scss.

---

## 📁 doc_C-plus

- [[doc_C-plus/02 Le langage/12 Héritage et interfaces|12 Héritage et interfaces]] — Le C++ n'a pas de mot-clé interface : on écrit une classe abstraite, dont toutes les méthodes sont virtual ...
- [[doc_C-plus/05 Construire/02 CMake — une bibliothèque par couche|02 CMake — une bibliothèque par couche]] — Chaque couche de l'architecture (01 Les couches et la règle des dépendances) devient une bibliothèque statique CMake qui ne lie que les c…
- [[doc_C-plus/06 Architecture/00 Architecture C++|00 Architecture C++]] — Une application propre est découpée en couches, chacune avec un seul rôle : les données et règles (domaine), ce que l'appli sait faire (a…
- [[doc_C-plus/06 Architecture/01 Les couches et la règle des dépendances|01 Les couches et la règle des dépendances]] — Cinq couches, une règle : une couche basse ne connaît jamais une couche haute.
- [[doc_C-plus/06 Architecture/02 Le domaine|02 Le domaine]] — Le domaine contient les données de l'application (des structs simples) et les règles qui sont vraies partout (« un livre a un titre », «…
- [[doc_C-plus/06 Architecture/03 Les ports (interfaces)|03 Les ports (interfaces)]] — Un port est une interface (classe abstraite C++) rangée dans application/ports/, qui dit ce dont l'application a besoin du monde extérieu…
- [[doc_C-plus/06 Architecture/04 Les services (cas d'usage)|04 Les services (cas d'usage)]] — Un service regroupe les cas d'usage d'un domaine fonctionnel (« ajouter un livre », « marquer comme lu ») : il reçoit ses ports par son c…
- [[doc_C-plus/06 Architecture/05 L'infrastructure|05 L'infrastructure]] — L'infrastructure contient tout ce qui touche au monde réel : la base SQLite, les fichiers, l'horloge du système, les API Windows.
- [[doc_C-plus/06 Architecture/06 La racine de composition|06 La racine de composition]] — La racine de composition est le seul endroit qui connaît toutes les couches : le main() de src/app/.
- [[doc_C-plus/06 Architecture/07 Vérifier les couches automatiquement|07 Vérifier les couches automatiquement]] — Une règle d'architecture qui n'est pas vérifiée finit par être violée.
- [[doc_C-plus/07 Interface/05 Le pont C++ JavaScript — le protocole|05 Le pont C++ JavaScript — le protocole]] — Le JavaScript envoie un message JSON { id, function, request } ; le C++ répond { id, ok: true, data } ou { id, ok: false, code, message }.
- [[doc_C-plus/08 Données/03 Un dépôt SQLite|03 Un dépôt SQLite]] — Un dépôt (*repository*) est la classe de l'infrastructure qui implémente un port avec du SQL : BooksSqlite implémente IBooks.
- [[doc_C-plus/10 Tutoriel/04 Étape 4 — le domaine|04 Étape 4 — le domaine]] — On écrit les données et les règles : le résultat d'une opération (Result), les codes d'erreur, les identifiants typés, les dates, et le l…
- [[doc_C-plus/10 Tutoriel/05 Étape 5 — le service|05 Étape 5 — le service]] — On crée la couche application : les ports (IBooks, IClock) et le service BookService qui les utilise.
- [[doc_C-plus/11 Référence/05 Ajouter une fonctionnalité|05 Ajouter une fonctionnalité]] — Une fonctionnalité traverse toutes les couches, du bas vers le haut : domaine → migration → port → service → dépôt → pont → TypeScript →…

---

## 📁 doc_kotlin

- [[doc_kotlin/architecture/00 Architecture|00 Architecture]] — La Clean Architecture range l'app en 3 couches : UI (afficher), Domain (le métier) et Data (les données).
- [[doc_kotlin/architecture/01 Architecture (Screen - ViewModel - Model)|01 Architecture (Screen - ViewModel - Model)]] — Trois couches : le screen affiche, le view model fait le lien, le model porte les données.
- [[doc_kotlin/architecture/02 La couche Domain|02 La couche Domain]] — Le Domain, c'est le cœur métier de l'app : ce qu'elle manipule (les modèles) et ce qu'elle sait faire (les contrats Repository), écrit en…
- [[doc_kotlin/architecture/03 La couche Data|03 La couche Data]] — La couche Data sait où sont les données (une API distante, une base locale) et comment les récupérer.
- [[doc_kotlin/architecture/04 La couche UI (MVI et UDF)|04 La couche UI (MVI et UDF)]] — Dans la couche UI, l'état descend du ViewModel vers l'écran, et les actions de l'utilisateur remontent de l'écran vers le ViewModel : c'e…
- [[doc_kotlin/la base/1 l'app/06 Organisation du projet|06 Organisation du projet]] — Un projet Android, c'est un module app qui contient 3 choses : le manifest, le code (rangé en packages) et les ressources, plus les fichi…
- [[doc_kotlin/la base/2 système et matériel/04 Les capacités natives (Managers)|04 Les capacités natives (Managers)]] — Pour utiliser le matériel du téléphone (vibreur, son, GPS, capteurs, caméra…), on passe par le Context, et on range tout ce code dans un…
- [[doc_kotlin/la base/2 système et matériel/4.1 Le vibreur pas à pas|4.1 Le vibreur pas à pas]] — Ajouter une capacité native de A à Z, avec la plus simple : le vibreur (permission normale, pas de popup).
- [[doc_kotlin/la base/2 système et matériel/4.2 La localisation pas à pas|4.2 La localisation pas à pas]] — Comme 4.1 Le vibreur pas à pas, mais avec une permission dangereuse : il faut déclarer dans le manifest et demander à l'utilisateur (la p…

---

## 📁 dotnet_doc

- [[dotnet_doc/api tierces/00 API tierces|00 API tierces]] — Une API tierce est un service externe que notre API appelle (un outil de supervision, un paiement, un envoi de mails…).
- [[dotnet_doc/api tierces/zabbix/03 Zabbix — synchroniser dans sa base|03 Zabbix — synchroniser dans sa base]] — Plutôt que d'appeler Zabbix à chaque requête du front, une tâche de fond copie dans notre base, toutes les 60 secondes, les groupes d'hôt…
- [[dotnet_doc/architecture/00 Architecture .NET|00 Architecture .NET]] — Une API .NET propre est découpée en plusieurs projets dans une même solution, chacun avec un seul rôle.
- [[dotnet_doc/architecture/01 Clean architecture en couches|01 Clean architecture en couches]] — Chaque projet de la solution a un seul rôle, et chaque implémentation est cachée derrière une interface rangée dans un projet .Contracts.
- [[dotnet_doc/architecture/02 Injection de dépendances en .NET|02 Injection de dépendances en .NET]] — .NET a un conteneur d'injection de dépendances intégré : au démarrage, on déclare « quand quelqu'un demande IUserRepository, donne-lui un…
- [[dotnet_doc/architecture/03 Résultat d'un cas d'usage (Result)|03 Résultat d'un cas d'usage (Result)]] — Un service de Application renvoie un Result<T> : soit un succès qui porte une valeur, soit un échec qui porte un code d'erreur métier.
- [[dotnet_doc/architecture/04 Repository classique ou repository EF|04 Repository classique ou repository EF]] — Un repository est une classe qui cache l'accès aux données.
- [[dotnet_doc/asp.net core/05 Concevoir des endpoints REST|05 Concevoir des endpoints REST]] — Une API REST expose des ressources (des noms : orders, users) et utilise les verbes HTTP pour dire quoi en faire, et les codes HTTP pour…
- [[dotnet_doc/asp.net core/08 Écrire un middleware|08 Écrire un middleware]] — Un middleware est une étape que chaque requête HTTP traverse avant d'arriver au controller.
- [[dotnet_doc/authent/OAuth2.0/02 OAuth2 — coder la route authorize|02 OAuth2 — coder la route authorize]] — GET /authorize vérifie la demande dans un ordre précis, crée un code aléatoire à usage unique, ne garde que son empreinte, puis redirige…
- [[dotnet_doc/ef core/04 Concevoir le modèle de données|04 Concevoir le modèle de données]] — Avant d'écrire les entités, on dessine le schéma : les tables, leurs relations, puis on vérifie qu'il est normalisé (aucune info en doubl…
- [[dotnet_doc/ef core/05 Multi-tenant — filtre global et intercepteur|05 Multi-tenant — filtre global et intercepteur]] — Quand une seule base sert plusieurs clients, chaque ligne porte un tenant_id.

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

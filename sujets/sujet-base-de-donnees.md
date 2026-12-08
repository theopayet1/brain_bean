---
tags:
  - projet/brain-bean
  - type/index
  - sujet/base-de-donnees
  - statut/a-jour
genere: true
---

# 🧠 Sujet — base-de-donnees

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/base-de-donnees` : **16 notes** dans **2 vaults** (doc_C-plus, dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 doc_C-plus

- [[doc_C-plus/08 Données/00 Données en C++|00 Données en C++]] — Les données de l'application vivent dans une base SQLite : un simple fichier, sans serveur, idéal pour une appli de bureau.
- [[doc_C-plus/08 Données/01 SQLite — enveloppe RAII|01 SQLite — enveloppe RAII]] — SQLite s'utilise par une API C (sqlite3_open, sqlite3_prepare, sqlite3_step…) où il faut tout libérer à la main et tester chaque code de…
- [[doc_C-plus/08 Données/02 Migrations de schéma|02 Migrations de schéma]] — Le schéma de la base (les tables) évolue avec l'application.
- [[doc_C-plus/08 Données/03 Un dépôt SQLite|03 Un dépôt SQLite]] — Un dépôt (*repository*) est la classe de l'infrastructure qui implémente un port avec du SQL : BooksSqlite implémente IBooks.
- [[doc_C-plus/08 Données/04 Transactions|04 Transactions]] — Une transaction regroupe plusieurs écritures : toutes sont enregistrées (COMMIT), ou aucune (ROLLBACK).
- [[doc_C-plus/08 Données/06 Base chiffrée (SQLCipher)|06 Base chiffrée (SQLCipher)]] — Si les données sont sensibles, le fichier .db ne doit pas être lisible par quiconque copie le disque.
- [[doc_C-plus/09 Tests/03 Tester la base de données|03 Tester la base de données]] — Les dépôts SQLite se testent sur une vraie base, dans un fichier temporaire unique par test, supprimé à la fin.
- [[doc_C-plus/10 Tutoriel/06 Étape 6 — la base SQLite|06 Étape 6 — la base SQLite]] — On crée la couche infrastructure : l'enveloppe RAII de SQLite, les migrations, le dépôt BooksSqlite qui implémente IBooks, l'horloge syst…

---

## 📁 dotnet_doc

- [[dotnet_doc/architecture/04 Repository classique ou repository EF|04 Repository classique ou repository EF]] — Un repository est une classe qui cache l'accès aux données.
- [[dotnet_doc/authent/OAuth2.0/05 OAuth2 — la base des codes et des jetons|05 OAuth2 — la base des codes et des jetons]] — La base du Security Server contient une seule vraie table, AuthorizationCodes.
- [[dotnet_doc/ef core/00 EF Core|00 EF Core]] — Entity Framework Core (EF Core) traduit des classes C# en tables SQL, et des requêtes LINQ en requêtes SQL : c'est un ORM.
- [[dotnet_doc/ef core/01 Configurer les entités (IEntityTypeConfiguration)|01 Configurer les entités (IEntityTypeConfiguration)]] — Plutôt qu'un énorme OnModelCreating, chaque entité a sa propre classe de configuration dans le dossier Configurations/, et le DbContext l…
- [[dotnet_doc/ef core/02 Migrations et dotnet ef|02 Migrations et dotnet ef]] — Une migration décrit un changement de la base (une table, une colonne, un index).
- [[dotnet_doc/ef core/03 Synchroniser des données externes (upsert)|03 Synchroniser des données externes (upsert)]] — Pour copier régulièrement les données d'un autre système sans créer de doublons, on garde l'identifiant de l'autre système dans une colon…
- [[dotnet_doc/ef core/04 Concevoir le modèle de données|04 Concevoir le modèle de données]] — Avant d'écrire les entités, on dessine le schéma : les tables, leurs relations, puis on vérifie qu'il est normalisé (aucune info en doubl…
- [[dotnet_doc/ef core/05 Multi-tenant — filtre global et intercepteur|05 Multi-tenant — filtre global et intercepteur]] — Quand une seule base sert plusieurs clients, chaque ligne porte un tenant_id.

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

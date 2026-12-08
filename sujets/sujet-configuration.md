---
tags:
  - projet/brain-bean
  - type/index
  - sujet/configuration
  - statut/a-jour
genere: true
---

# 🧠 Sujet — configuration

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/configuration` : **5 notes** dans **1 vault** (dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 dotnet_doc

- [[dotnet_doc/asp.net core/01 Configuration et environnements|01 Configuration et environnements]] — Une API .NET lit ses réglages dans plusieurs sources empilées (fichiers appsettings, user-secrets, variables d'environnement…).
- [[dotnet_doc/asp.net core/02 Garder les secrets hors du repo|02 Garder les secrets hors du repo]] — Un secret (mot de passe, clé de signature, token d'API) ne doit jamais être commité ni embarqué dans une image Docker.
- [[dotnet_doc/asp.net core/03 launchSettings et profils de lancement|03 launchSettings et profils de lancement]] — Properties/launchSettings.json décrit comment lancer l'API depuis l'IDE : les ports et l'environnement.
- [[dotnet_doc/docker/01 Docker Compose — base de données et API|01 Docker Compose — base de données et API]] — Un docker-compose.yml à la racine de la solution lance la base de données, puis, quand on veut être au plus près de la prod, l'API elle-m…
- [[dotnet_doc/docker/02 Mailpit — tester les emails en local|02 Mailpit — tester les emails en local]] — Mailpit est un faux serveur mail lancé dans Docker : l'API lui envoie ses emails comme à un vrai serveur, mais rien ne part ; on les lit…

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

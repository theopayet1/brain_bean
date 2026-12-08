---
tags:
  - projet/brain-bean
  - type/index
  - sujet/securite
  - statut/a-jour
genere: true
---

# 🧠 Sujet — securite

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/securite` : **18 notes** dans **4 vaults** (claude-skilljar, doc_C-plus, doc_kotlin, dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 claude-skilljar

- [[claude-skilljar/01 desktop/cowork/03 Cowork — computer use et plugins|03 Cowork — computer use et plugins]] — Le computer use permet à l'assistant de piloter ton ordi (clics, saisie).
- [[claude-skilljar/02 recherche/03 Enterprise Search|03 Enterprise Search]] — Un projet préconfiguré pour toute l'organisation, optimisé pour retrouver une info dans les outils de l'entreprise (docs, messagerie, mai…

---

## 📁 doc_C-plus

- [[doc_C-plus/07 Interface/09 Sécuriser la webview|09 Sécuriser la webview]] — Une webview est un vrai navigateur : sans précaution, une page pourrait charger un script externe, naviguer vers un site, retenir les sai…
- [[doc_C-plus/08 Données/06 Base chiffrée (SQLCipher)|06 Base chiffrée (SQLCipher)]] — Si les données sont sensibles, le fichier .db ne doit pas être lisible par quiconque copie le disque.
- [[doc_C-plus/10 Tutoriel/09 Étape 9 — livrer|09 Étape 9 — livrer]] — On construit la version release (optimisée, sans outils de développement), on vérifie la checklist de sécurité, et on obtient un seul .ex…

---

## 📁 doc_kotlin

- [[doc_kotlin/la base/2 système et matériel/03 Les Permissions|03 Les Permissions]] — Pour qu'un composant ait le droit de faire quelque chose (vibrer, aller sur internet, ouvrir la caméra…), il faut que ce soit déclaré dan…

---

## 📁 dotnet_doc

- [[dotnet_doc/asp.net core/02 Garder les secrets hors du repo|02 Garder les secrets hors du repo]] — Un secret (mot de passe, clé de signature, token d'API) ne doit jamais être commité ni embarqué dans une image Docker.
- [[dotnet_doc/asp.net core/06 Authentification et autorisation|06 Authentification et autorisation]] — S'authentifier, c'est prouver qui on est (l'annuaire vérifie le mot de passe, l'API donne un jeton).
- [[dotnet_doc/asp.net core/08 Écrire un middleware|08 Écrire un middleware]] — Un middleware est une étape que chaque requête HTTP traverse avant d'arriver au controller.
- [[dotnet_doc/asp.net core/09 Autorisation et isolation des données (IDOR)|09 Autorisation et isolation des données (IDOR)]] — [Authorize] vérifie qui appelle la route, pas à qui appartient la donnée demandée.
- [[dotnet_doc/asp.net core/10 Lien d'accès par email (jeton à durée limitée)|10 Lien d'accès par email (jeton à durée limitée)]] — Pour donner à quelqu'un sans compte l'accès à une donnée (son colis, sa commande, son dossier), on lui envoie un lien qui contient un jet…
- [[dotnet_doc/authent/OAuth2.0/00 OAuth2|00 OAuth2]] — OAuth2 permet à une application d'obtenir un accès sans jamais voir le mot de passe de l'utilisateur : c'est un serveur d'autorisation qu…
- [[dotnet_doc/authent/OAuth2.0/01 OAuth2 — le parcours avec PKCE|01 OAuth2 — le parcours avec PKCE]] — Le front envoie le navigateur sur le serveur d'autorisation, qui connecte l'utilisateur puis le renvoie avec un code.
- [[dotnet_doc/authent/OAuth2.0/02 OAuth2 — coder la route authorize|02 OAuth2 — coder la route authorize]] — GET /authorize vérifie la demande dans un ordre précis, crée un code aléatoire à usage unique, ne garde que son empreinte, puis redirige…
- [[dotnet_doc/authent/OAuth2.0/03 OAuth2 — pièges et limites|03 OAuth2 — pièges et limites]] — Les mots qu'on confond facilement, les erreurs à éviter, et tout ce qui est provisoire dans la route /authorize du Security Server.
- [[dotnet_doc/authent/OAuth2.0/04 OAuth2 — les règles des normes sur le code|04 OAuth2 — les règles des normes sur le code]] — Ce que les normes obligent ou conseillent de faire avec le code d'autorisation : expiration, usage unique, réutilisation et révocation.
- [[dotnet_doc/authent/OAuth2.0/06 OAuth2 — appeler l'API et trouver le serveur|06 OAuth2 — appeler l'API et trouver le serveur]] — Avant la connexion, le front trouve le serveur grâce à sa config et à la discovery.
- [[dotnet_doc/ef core/05 Multi-tenant — filtre global et intercepteur|05 Multi-tenant — filtre global et intercepteur]] — Quand une seule base sert plusieurs clients, chaque ligne porte un tenant_id.

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

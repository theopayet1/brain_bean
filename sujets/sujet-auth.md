---
tags:
  - projet/brain-bean
  - type/index
  - sujet/auth
  - statut/a-jour
genere: true
---

# 🧠 Sujet — auth

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/auth` : **12 notes** dans **2 vaults** (Vue_Doc, dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/http/02 Un client HTTP par rôle|02 Un client HTTP par rôle]] — Chaque partie de l'app a son client, une sous-classe de HttpClient qui n'ajoute que ce que son serveur exige : les cookies et le CSRF d'u…
- [[Vue_Doc/router/04 Les guards|04 Les guards]] — Un guard est une fonction appelée avant chaque changement de page : elle laisse passer, annule ou redirige.

---

## 📁 dotnet_doc

- [[dotnet_doc/asp.net core/06 Authentification et autorisation|06 Authentification et autorisation]] — S'authentifier, c'est prouver qui on est (l'annuaire vérifie le mot de passe, l'API donne un jeton).
- [[dotnet_doc/asp.net core/09 Autorisation et isolation des données (IDOR)|09 Autorisation et isolation des données (IDOR)]] — [Authorize] vérifie qui appelle la route, pas à qui appartient la donnée demandée.
- [[dotnet_doc/asp.net core/10 Lien d'accès par email (jeton à durée limitée)|10 Lien d'accès par email (jeton à durée limitée)]] — Pour donner à quelqu'un sans compte l'accès à une donnée (son colis, sa commande, son dossier), on lui envoie un lien qui contient un jet…
- [[dotnet_doc/authent/OAuth2.0/00 OAuth2|00 OAuth2]] — OAuth2 permet à une application d'obtenir un accès sans jamais voir le mot de passe de l'utilisateur : c'est un serveur d'autorisation qu…
- [[dotnet_doc/authent/OAuth2.0/01 OAuth2 — le parcours avec PKCE|01 OAuth2 — le parcours avec PKCE]] — Le front envoie le navigateur sur le serveur d'autorisation, qui connecte l'utilisateur puis le renvoie avec un code.
- [[dotnet_doc/authent/OAuth2.0/02 OAuth2 — coder la route authorize|02 OAuth2 — coder la route authorize]] — GET /authorize vérifie la demande dans un ordre précis, crée un code aléatoire à usage unique, ne garde que son empreinte, puis redirige…
- [[dotnet_doc/authent/OAuth2.0/03 OAuth2 — pièges et limites|03 OAuth2 — pièges et limites]] — Les mots qu'on confond facilement, les erreurs à éviter, et tout ce qui est provisoire dans la route /authorize du Security Server.
- [[dotnet_doc/authent/OAuth2.0/04 OAuth2 — les règles des normes sur le code|04 OAuth2 — les règles des normes sur le code]] — Ce que les normes obligent ou conseillent de faire avec le code d'autorisation : expiration, usage unique, réutilisation et révocation.
- [[dotnet_doc/authent/OAuth2.0/05 OAuth2 — la base des codes et des jetons|05 OAuth2 — la base des codes et des jetons]] — La base du Security Server contient une seule vraie table, AuthorizationCodes.
- [[dotnet_doc/authent/OAuth2.0/06 OAuth2 — appeler l'API et trouver le serveur|06 OAuth2 — appeler l'API et trouver le serveur]] — Avant la connexion, le front trouve le serveur grâce à sa config et à la discovery.

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

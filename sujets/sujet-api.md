---
tags:
  - projet/brain-bean
  - type/index
  - sujet/api
  - statut/a-jour
genere: true
---

# 🧠 Sujet — api

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/api` : **5 notes** dans **1 vault** (Vue_Doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/http/00 Appeler une API dans Vue|00 Appeler une API dans Vue]] — Vue n'a pas d'HttpClient comme Angular : on écrit son propre client autour de fetch, une seule fois, et chaque partie de l'app l'utilise…
- [[Vue_Doc/http/01 Le client HTTP commun|01 Le client HTTP commun]] — Une classe qui enveloppe fetch pour un serveur : 4 méthodes visibles en haut (get, post, put, delete), un tronc commun send qu'elles appe…
- [[Vue_Doc/http/02 Un client HTTP par rôle|02 Un client HTTP par rôle]] — Chaque partie de l'app a son client, une sous-classe de HttpClient qui n'ajoute que ce que son serveur exige : les cookies et le CSRF d'u…
- [[Vue_Doc/http/03 Les modules API et les type guards|03 Les modules API et les type guards]] — Un écran n'appelle jamais le client HTTP directement : il appelle un module API (loginApi.ts, usersApi.ts) qui connaît l'URL, vérifie la…
- [[Vue_Doc/http/04 Tester un client HTTP|04 Tester un client HTTP]] — On ne lance pas de serveur pour tester un client HTTP : on remplace fetch par une fausse fonction qui renvoie des réponses écrites à l'av…

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

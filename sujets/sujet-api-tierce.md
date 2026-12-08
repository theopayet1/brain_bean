---
tags:
  - projet/brain-bean
  - type/index
  - sujet/api-tierce
  - statut/a-jour
genere: true
---

# 🧠 Sujet — api-tierce

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/api-tierce` : **9 notes** dans **1 vault** (dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 dotnet_doc

- [[dotnet_doc/api tierces/00 API tierces|00 API tierces]] — Une API tierce est un service externe que notre API appelle (un outil de supervision, un paiement, un envoi de mails…).
- [[dotnet_doc/api tierces/01 Cache et résilience|01 Cache et résilience]] — Appeler un service externe, c'est dépendre de quelqu'un d'autre.
- [[dotnet_doc/api tierces/zabbix/00 Zabbix|00 Zabbix]] — Zabbix est un outil de supervision : il surveille des machines (CPU, RAM, disques, services…) et ouvre un problème quand quelque chose dé…
- [[dotnet_doc/api tierces/zabbix/01 Zabbix — les concepts|01 Zabbix — les concepts]] — Zabbix mesure des valeurs sur des machines (les items), les compare à des règles (les triggers) et ouvre un problème quand une règle est…
- [[dotnet_doc/api tierces/zabbix/02 Zabbix — l'API JSON-RPC|02 Zabbix — l'API JSON-RPC]] — L'API Zabbix n'a qu'une seule adresse (/api_jsonrpc.php) : on lui envoie en POST le nom de la méthode et ses paramètres.
- [[dotnet_doc/api tierces/zabbix/03 Zabbix — synchroniser dans sa base|03 Zabbix — synchroniser dans sa base]] — Plutôt que d'appeler Zabbix à chaque requête du front, une tâche de fond copie dans notre base, toutes les 60 secondes, les groupes d'hôt…
- [[dotnet_doc/api tierces/zabbix/04 Zabbix — pièges et limites|04 Zabbix — pièges et limites]] — Ce qui peut surprendre quand on branche une API sur Zabbix : des alertes qui n'en sont pas, des réponses vides sans erreur, et quelques e…
- [[dotnet_doc/api tierces/zabbix/05 Zabbix — les méthodes utilisées|05 Zabbix — les méthodes utilisées]] — La liste des appels à l'API Zabbix faits par la synchronisation, présentés comme dans un Swagger : la route, les headers, le corps envoyé…
- [[dotnet_doc/ef core/03 Synchroniser des données externes (upsert)|03 Synchroniser des données externes (upsert)]] — Pour copier régulièrement les données d'un autre système sans créer de doublons, on garde l'identifiant de l'autre système dans une colon…

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

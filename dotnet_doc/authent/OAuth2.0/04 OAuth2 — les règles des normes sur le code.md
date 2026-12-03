---
tags:
  - projet/csharp
  - type/reference
  - techno/csharp
  - techno/dotnet
  - sujet/auth
  - sujet/securite
  - statut/a-jour
aliases:
  - MUST SHOULD MAY
  - Règles du code d'autorisation
  - Réutilisation du code
cree: 2026-12-02
maj: 2026-12-02
---

# OAuth2 — les règles des normes sur le code

> [!abstract] En une phrase
> Ce que les normes **obligent** ou **conseillent** de faire avec le code d'autorisation : expiration, usage unique, réutilisation et révocation. Pour chaque règle, la note indique son **niveau** et ce que fait le Security Server. À lire avant : [[02 OAuth2 — coder la route authorize]].

---

## 🧩 MUST, SHOULD, MAY : le niveau d'une règle

Dans une norme, certains mots **en majuscules** ont un sens précis. Ils sont définis par la [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) et la [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), utilisées par toutes les normes OAuth.

| Mot | En français | Ce que ça veut dire |
|---|---|---|
| **MUST** / REQUIRED / SHALL | **Doit** | **Obligatoire**, sans exception |
| **MUST NOT** / SHALL NOT | **Ne doit pas** | **Interdit**, sans exception |
| **SHOULD** / RECOMMENDED | **Devrait** | **Fortement conseillé** : on peut s'en passer avec une **bonne raison**, en connaissant les conséquences |
| **SHOULD NOT** / NOT RECOMMENDED | **Ne devrait pas** | **Fortement déconseillé**, sauf bonne raison |
| **MAY** / OPTIONAL | **Peut** | **Au choix**, sans justification |

> [!info] Définition — conforme
> Une implémentation est **conforme** si elle respecte **tous les MUST**. Ne pas suivre un **SHOULD** reste conforme, mais il faut pouvoir **expliquer pourquoi**.

> [!tip] Minuscules ou majuscules
> En minuscules (« must », « should »), ces mots ont leur **sens normal**, sans valeur officielle.

---

## 📜 Ce que disent les normes sur le code

| Règle | Niveau | Source |
|---|---|---|
| Le code doit **expirer peu après sa création** | **MUST** | [RFC 6749 §4.1.2](https://www.rfc-editor.org/rfc/rfc6749#section-4.1.2) |
| Durée de vie maximale : **10 minutes** | RECOMMENDED | RFC 6749 §4.1.2 |
| L'appli **ne doit pas utiliser** le code plus d'une fois | **MUST NOT** | RFC 6749 §4.1.2 |
| Si le code sert une 2e fois, le serveur le **refuse** | **MUST** | RFC 6749 §4.1.2, OAuth 2.1 |
| Le code est **invalidé** après sa première utilisation dans `/token` | **MUST** | [RFC 9700 §4.2.4](https://www.rfc-editor.org/rfc/rfc9700#section-4.2.4) |
| Si le code est réutilisé, **révoquer, quand c'est possible**, les jetons déjà créés avec | SHOULD | RFC 6749 §4.1.2, RFC 9700 §4.2.4, OAuth 2.1 |
| `/token` vérifie que le code a été donné **à ce client** et que la `redirect_uri` est **identique** | **MUST** | [RFC 6749 §4.1.3](https://www.rfc-editor.org/rfc/rfc6749#section-4.1.3) |
| Garder le `code_challenge` **lié au code** | **MUST** | [RFC 7636 §4.4](https://www.rfc-editor.org/rfc/rfc7636#section-4.4) |
| Dans `/token`, refuser un `code_verifier` qui ne correspond pas (`invalid_grant`) | **MUST** | [RFC 7636 §4.6](https://www.rfc-editor.org/rfc/rfc7636#section-4.6) |
| Une appli sans secret (client **public**) **doit** utiliser PKCE | **MUST** | [RFC 9700 §2.1.1](https://www.rfc-editor.org/rfc/rfc9700#section-2.1.1) |
| Vérifier, « if possible », que le code n'a **pas déjà servi** | Conseillé | [OpenID Connect §3.1.3.2](https://openid.net/specs/openid-connect-core-1_0.html#TokenRequestValidation) |

> [!note] OAuth 2.1
> **OAuth 2.1** regroupe OAuth2 et ses bonnes pratiques. Au 2 décembre 2026, c'est encore un **brouillon** (*draft*), pas une RFC.

---

## ✅ Ce que fait la route authorize (DEV-07)

| Règle | Niveau | Security Server |
|---|---|---|
| Expiration courte | **MUST** | ✅ 60 secondes (`AuthorizationCodeLifetimeSeconds`) |
| 10 minutes au maximum | RECOMMENDED | ✅ 60 secondes |
| Code lié au client, à la `redirect_uri` et au challenge | **MUST** | ✅ Enregistrés avec l'empreinte du code |
| Refuser une 2e utilisation | **MUST** | ✅ Prévu dans `TryConsumeAsync`, que `/token` appellera |
| Révoquer les jetons si le code est réutilisé | SHOULD | ❌ Pas encore : `/token` n'existe pas (DEV-08) |

---

## ⏱️ Après 60 secondes : refusé, mais pas supprimé

**Le code n'est jamais supprimé**, ni après 60 secondes, ni plus tard. On enregistre seulement **sa date de fin** :

```csharp
// SecurityServer.Application/Authorization/AuthorizeService.cs
ExpiresAt = time.GetUtcNow().AddSeconds(config.Tokens.AuthorizationCodeLifetimeSeconds),
```

Puis on le **refuse** s'il est expiré ou déjà utilisé :

```csharp
// SecurityServer.Infrastructure/Authorization/EfAuthorizationCodeRepository.cs
.Where(c => c.CodeHash == codeHash && c.ConsumedAt == null && c.ExpiresAt > now)
.ExecuteUpdateAsync(update => update.SetProperty(c => c.ConsumedAt, (DateTimeOffset?)now), ct);
```

| Code | Pourquoi |
|---|---|
| `ConsumedAt == null` | Refuse un code **déjà utilisé** |
| `ExpiresAt > now` | Refuse un code **expiré** |
| `ExecuteUpdateAsync` | Vérifie **et** marque le code en **une seule requête SQL** : si deux appels arrivent ensemble, un seul réussit |

| Après 60 secondes | Réponse |
|---|---|
| Le code est-il encore **utilisable** ? | ❌ Non, il est refusé |
| La ligne est-elle **supprimée** de la base ? | ❌ Non, elle reste |

> [!warning] La table grossit
> Tant que le **nettoyage** n'est pas codé, chaque connexion ajoute une ligne. En local, ce n'est pas grave. Il faudra le faire **avant la production**. Un `#todo` le rappelle dans `EfAuthorizationCodeRepository`.

> [!info] Pourquoi pas une suppression à 60 secondes pile ?
> La base ne supprime rien **toute seule** : il faudrait une **tâche planifiée**, ou un nettoyage pendant les appels.

---

## ♻️ Garder ou supprimer un code déjà utilisé ?

Dans les deux cas, un code réutilisé est **refusé** : la partie **obligatoire** (MUST) est respectée.

| Si quelqu'un réutilise le code | On garde la ligne | On supprime la ligne |
|---|---|---|
| Le code est-il refusé ? | ✅ Oui, « déjà utilisé » | ✅ Oui, « inconnu » |
| Le serveur sait-il que c'est une réutilisation ? | ✅ Oui | ❌ Non |
| Peut-il révoquer les jetons créés avec (SHOULD) ? | ✅ Oui | ❌ Non |
| La table reste-t-elle petite ? | ❌ Il faut un nettoyage | ✅ Oui |

Garder la ligne sert **seulement** dans ce cas :

```mermaid
flowchart TD
    A["Un pirate vole le code ET le verifier<br/>(faille XSS dans le front)"] --> B["Il échange le code avant le vrai front<br/>et reçoit des jetons"]
    B --> C["Le vrai front essaie ensuite"]
    C --> D{"Le serveur sait-il<br/>que le code a déjà servi ?"}
    D -->|oui| E["Il révoque les jetons du pirate"]
    D -->|non| F["Il refuse, mais les jetons du pirate<br/>restent valables"]
```

> [!example] Le ticket de vestiaire
> Garder la ligne, c'est garder le **talon** des tickets déjà rendus : si quelqu'un revient avec le même ticket, on sait qu'il y a **un problème** et on peut réagir. Sans talon, on dit juste « ce ticket n'existe pas ».

👉 Sans le `code_verifier`, le pirate est **déjà bloqué par PKCE**. Ce cas est donc **rare**, et ne pas le gérer reste **conforme**.

---

## 🔒 Ce qu'il faudra révoquer

**Choix proposé le 2 décembre 2026, pour DEV-08 :** **aucun lien** entre le code et les jetons en base. Si un code est réutilisé, le serveur révoque **toutes les connexions de cet utilisateur pour cette appli**, grâce à l'utilisateur et au `ClientId`.

| Choix | Si un code est réutilisé | Complexité |
|---|---|---|
| Un lien entre le code et ses jetons | On révoque **exactement** les jetons de ce code | Une colonne et une clé étrangère en plus |
| **Pas de lien** (proposé) | On révoque **toutes les connexions** de l'utilisateur **pour cette appli** | **Rien à ajouter** |
| Ne rien révoquer | On refuse seulement le code | Le plus simple, mais moins prudent |

**Pourquoi c'est suffisant :** les jetons du pirate sont révoqués avec les autres. L'utilisateur devra seulement **se reconnecter** à cette appli, et uniquement en cas d'attaque. Le schéma des tables est dans [[05 OAuth2 — la base des codes et des jetons]].

> [!question] À confirmer avec l'équipe
> - Garder les codes utilisés pour **détecter** une réutilisation, ou les **supprimer** dès qu'ils ont servi ?
> - Si on les garde : pendant **combien de temps** avant le nettoyage ?

---

## 📍 État actuel

État au 2 décembre 2026 :

| Élément | Statut |
|---|---|
| Expiration (60 s) et refus d'un code déjà utilisé | **rédigé** (DEV-07) |
| Usage unique testé sur un vrai SQL Server, même avec des appels simultanés | **rédigé** |
| Révocation des jetons si un code est réutilisé | **non démarré** (DEV-08) |
| Note de rappel dans le code pour cette révocation | **rédigé** : un `#todo DEV-08` dans `IAuthorizationCodeRepository` |
| Nettoyage des anciens codes | **non démarré** |

---

## 🔗 Liens

- [[02 OAuth2 — coder la route authorize]] — le code qui crée le code et son empreinte
- [[05 OAuth2 — la base des codes et des jetons]] — les tables, réelles et prévues
- [[01 OAuth2 — le parcours avec PKCE]] — pourquoi un code volé ne suffit pas
- [[03 OAuth2 — pièges et limites]] — les confusions fréquentes
- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) — le sens de MUST, SHOULD et MAY

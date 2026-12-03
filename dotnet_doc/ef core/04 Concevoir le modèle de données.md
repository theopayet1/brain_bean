---
tags:
  - projet/csharp
  - type/guide
  - techno/csharp
  - techno/efcore
  - sujet/base-de-donnees
  - sujet/architecture
  - statut/a-jour
aliases:
  - Modèle de données
  - Normalisation
cree: 2026-10-26
maj: 2026-10-26
---

# Concevoir le modèle de données

> [!abstract] En une phrase
> Avant d'écrire les entités, on **dessine** le schéma : les **tables**, leurs **relations**, puis on vérifie qu'il est **normalisé** (aucune info en double), on pose les **index** utiles, et on **justifie** chaque choix. À lire avant : [[00 EF Core]] et [[01 Configurer les entités (IEntityTypeConfiguration)]].

> [!note] Complété le 26 octobre 2026
> Note ajoutée à partir de la grille d'évaluation API (critère **API-01 Modèle de données**). Les exemples utilisent la solution fictive `MonApi` : des utilisateurs qui passent des commandes de produits.

---

## 🎯 Ce que la grille regarde

| Niveau | Le modèle est… |
|---|---|
| En cours (9) | fonctionnel mais **non normalisé** |
| Acquis (15) | **cohérent** et **normalisé** |
| Maîtrisé (20) | **optimisé**, **indexé** et **justifié** |

---

## 🗺️ Dessiner le schéma d'abord

```mermaid
erDiagram
    USER ||--o{ ORDER : passe
    ORDER ||--|{ ORDER_LINE : contient
    PRODUCT ||--o{ ORDER_LINE : "apparaît dans"
    USER {
        uuid id PK
        string email UK
        string password_hash
    }
    ORDER {
        uuid id PK
        uuid user_id FK
        datetime created_at
        string status
    }
    ORDER_LINE {
        uuid order_id PK
        uuid product_id PK
        int quantity
        decimal unit_price
    }
    PRODUCT {
        uuid id PK
        string name
        decimal price
    }
```

Lire le schéma :
- `||--o{` : **un** … **zéro ou plusieurs** (1-n) : un utilisateur a 0 à N commandes ;
- `||--|{` : **un** … **un ou plusieurs** : une commande a au moins une ligne ;
- `PK` / `FK` / `UK` : clé primaire / clé étrangère / valeur unique.

> [!tip] Le schéma est un livrable
> Ce diagramme (Mermaid, draw.io ou UML) sert **aussi** pour la documentation ([[07 Documenter l'API (OpenAPI)]]) et pour **justifier** le modèle à l'oral.

---

## 🔗 Les relations

| Relation | Exemple | Comment on la fait |
|---|---|---|
| **1-n** | Un utilisateur → ses commandes | Une **clé étrangère** `user_id` dans `order` |
| **n-n** | Une commande ↔ ses produits | Une **table de liaison** `order_line` |
| **1-1** | Un utilisateur → son profil | Une clé étrangère **unique** |

### En EF Core

```csharp
// EntitiesContext/Configurations/OrderConfiguration.cs
builder.HasOne(order => order.User)
       .WithMany(user => user.Orders)
       .HasForeignKey(order => order.UserId)
       .OnDelete(DeleteBehavior.Restrict);

// EntitiesContext/Configurations/OrderLineConfiguration.cs
builder.HasKey(line => new { line.OrderId, line.ProductId });
builder.Property(line => line.UnitPrice).HasPrecision(18, 2);
```

| Code | Pourquoi |
|---|---|
| `HasOne(...).WithMany(...)` | Déclare la relation **1-n** dans les deux sens |
| `HasForeignKey(order => order.UserId)` | La colonne qui **pointe** vers l'utilisateur |
| `OnDelete(DeleteBehavior.Restrict)` | La base **refuse** de supprimer un utilisateur qui a des commandes |
| `HasKey(line => new { … })` | Clé **composée** : une ligne = un produit dans une commande, jamais deux fois |
| `HasPrecision(18, 2)` | Un montant en `decimal` avec 2 décimales, jamais en `double` (erreurs d'arrondi) |

### Que faire à la suppression ?

| `OnDelete` | Effet | Quand |
|---|---|---|
| `Restrict` | Suppression **refusée** s'il reste des enfants | Par défaut, le plus sûr : on ne perd rien par accident |
| `Cascade` | Les enfants sont **supprimés avec** le parent | Les enfants n'ont **aucun sens** seuls (les lignes d'une commande, les jetons d'un utilisateur) |
| `SetNull` | La clé étrangère passe à `null` | L'enfant **survit** sans parent (un hôte sans groupe) |

---

## 🧹 La normalisation

**Normaliser**, c'est faire en sorte que **chaque information soit stockée à un seul endroit**. Sinon, on la modifie à un endroit et on oublie l'autre : la base se **contredit**.

| Forme | La règle | Contre-exemple | Correction |
|---|---|---|---|
| **1FN** | Une colonne = **une seule valeur** | `order.products = "1,4,7"` | Une table `order_line`, une ligne par produit |
| **2FN** | Avec une clé composée, chaque colonne dépend de **toute** la clé | `order_line.product_name` dépend seulement de `product_id` | Le nom reste dans `product` |
| **3FN** | Une colonne ne dépend **que de la clé**, pas d'une autre colonne | `order.user_email` dépend de `user_id` | On retrouve l'email par la relation `order → user` |

> [!example] Le carnet d'adresses
> Si l'adresse d'un ami est recopiée sur chaque lettre que tu lui as écrite, le jour où il déménage, il faut corriger toutes les lettres. Normaliser, c'est garder l'adresse **une seule fois**, dans le carnet, et faire **pointer** les lettres vers lui.

### La dénormalisation volontaire

Parfois, on **copie exprès** une valeur, et c'est **justifié** :

| Copie | Pourquoi ce n'est pas une erreur |
|---|---|
| `order_line.unit_price` (copié de `product.price`) | Le prix **au moment de la commande** doit rester le même, même si le produit change de prix demain |

👉 La règle : une copie est **acceptable** seulement si elle est **voulue** et **écrite** dans la justification.

---

## ⚡ Les index

Un **index**, c'est le **sommaire** d'une table : la base trouve une ligne **sans tout lire**. Il **accélère les lectures** mais **ralentit un peu les écritures** et prend de la place.

| Colonne | Index ? | Pourquoi |
|---|---|---|
| Clé primaire | ✅ automatique | — |
| Clé étrangère (`user_id`) | ✅ **automatique avec EF Core** | Les jointures et « les commandes de l'utilisateur X » |
| `user.email` | ✅ **unique** | Recherché à chaque connexion, et la règle métier « un email = un compte » |
| `order.created_at` | ✅ si on trie ou filtre souvent par date | « Les 20 dernières commandes » |
| `order.status` seul | ❌ en général | Peu de valeurs différentes : l'index aide peu |
| `product.description` (texte long) | ❌ | Jamais cherché par égalité |

```csharp
// L'utilisateur consulte "mes commandes, de la plus récente à la plus ancienne"
builder.HasIndex(order => new { order.UserId, order.CreatedAt });
```

| Code | Pourquoi |
|---|---|
| Index **composé** `(UserId, CreatedAt)` | Couvre **en un seul index** le filtre (`WHERE user_id = …`) **et** le tri (`ORDER BY created_at`) |
| `UserId` **en premier** | Un index composé se lit **de gauche à droite** : il sert aussi pour `WHERE user_id = …` seul |

> [!tip] Index unique filtré
> Pour imposer l'unicité **seulement sur certaines lignes** (ex. l'identifiant externe, quand il n'est pas `null`), voir [[03 Synchroniser des données externes (upsert)]].

---

## 📝 Justifier le modèle

Pour « Maîtrisé », chaque choix important a une **raison écrite**. Un tableau suffit, dans la doc ou le README :

| Choix | Justification |
|---|---|
| Identifiants en `Guid` | Générés côté appli, pas devinables dans une URL |
| `OnDelete(Restrict)` sur `order → user` | On ne perd jamais l'historique des commandes par accident |
| `unit_price` copié dans `order_line` | Le prix payé ne doit pas changer si le catalogue change |
| Index `(user_id, created_at)` | L'écran « mes commandes » est le plus utilisé |
| `status` stocké en texte (`HasConversion<string>()`) | Lisible en base, et ajouter un statut ne décale pas les valeurs existantes |

---

## 🔗 Liens

- [[01 Configurer les entités (IEntityTypeConfiguration)]] — où écrire ces règles
- [[02 Migrations et dotnet ef]] — transformer le modèle en tables
- [[03 Synchroniser des données externes (upsert)]] — l'index unique filtré
- [[Grille API]] — le critère API-01

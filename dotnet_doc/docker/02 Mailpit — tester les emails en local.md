---
tags:
  - projet/csharp
  - type/setup
  - techno/csharp
  - techno/docker
  - techno/dotnet
  - sujet/tests
  - sujet/configuration
  - statut/a-jour
aliases:
  - Mailpit
  - MailKit
  - Envoyer un email en .NET
cree: 2026-11-23
maj: 2026-11-23
---

# Mailpit — tester les emails en local

> [!abstract] En une phrase
> **Mailpit** est un **faux serveur mail** lancé dans Docker : l'API lui envoie ses emails comme à un vrai serveur, mais **rien ne part** ; on les lit dans une page web. Côté .NET, on envoie avec **MailKit**. À lire avant : [[01 Docker Compose — base de données et API]].

---

## 🐳 Le lancer avec Compose

```yaml
services:
  mailpit:
    image: axllent/mailpit:latest
    container_name: monapi-mailpit
    restart: unless-stopped
    ports:
      - "1025:1025"   # SMTP : là où l'API envoie
      - "8025:8025"   # interface web : http://localhost:8025
```

> [!example] La métaphore
> Mailpit, c'est une **boîte aux lettres dans ton bureau** : tu postes la lettre normalement, mais elle atterrit dans ta propre boîte au lieu de partir à La Poste. Aucun risque d'écrire à un vrai client pendant les tests.

---

## ✉️ Envoyer avec MailKit

> [!info] Pourquoi MailKit ?
> La classe `SmtpClient` de .NET est **déconseillée par Microsoft** pour du nouveau code. **MailKit** (et **MimeKit** pour construire le message) est la bibliothèque de référence.

On la range dans un **projet-feuille** `MonApi.Emailing` (voir [[01 Clean architecture en couches]]) : une interface `IEmailSender`, des options, une implémentation SMTP.

```csharp
public async Task SendAsync(EmailMessage message, CancellationToken cancellationToken = default)
{
    var mime = new MimeMessage();
    mime.From.Add(new MailboxAddress(_options.FromName, _options.FromAddress));
    mime.To.Add(new MailboxAddress(message.ToName ?? "", message.ToAddress));
    mime.Subject = message.Subject;
    mime.Body = new BodyBuilder { HtmlBody = message.HtmlBody, TextBody = message.TextBody }.ToMessageBody();

    using var client = new SmtpClient();   // celui de MailKit
    await client.ConnectAsync(_options.SmtpHost, _options.SmtpPort,
        _options.UseTls ? SecureSocketOptions.StartTls : SecureSocketOptions.None, cancellationToken);

    if (!string.IsNullOrEmpty(_options.Username))
        await client.AuthenticateAsync(_options.Username, _options.Password ?? "", cancellationToken);

    await client.SendAsync(new SendRequest(mime), cancellationToken);   // 👈 MailKit 5
    await client.DisconnectAsync(quit: true, cancellationToken);
}
```

| Code | Pourquoi |
|---|---|
| `HtmlBody` **et** `TextBody` | Les messageries qui bloquent le HTML affichent la version texte |
| `UseTls` | `false` pour Mailpit en local, `true` en prod |
| `new SendRequest(mime)` | Depuis **MailKit 5**, le message est emballé dans une `SendRequest` (voir [[11 Pièges ASP.NET Core et EF Core]]) |

Configuration :

```json
// appsettings.Development.json
"Email": { "SmtpHost": "localhost", "SmtpPort": 1025, "UseTls": false }
```

> [!warning] Les identifiants SMTP de prod
> Jamais dans `appsettings.json` : en **user-secrets** ou en variables d'environnement. Voir [[02 Garder les secrets hors du repo]].

> [!warning] Encoder ce qu'on met dans le HTML
> Un nom saisi par un utilisateur peut contenir des balises. On passe tout texte variable dans `WebUtility.HtmlEncode(...)` avant de l'insérer dans `HtmlBody`.

---

## 🧪 Lire les emails

- **À la main** : ouvrir http://localhost:8025.
- **Dans un script de test** : Mailpit a une API, par exemple `GET http://localhost:8025/api/v1/message/latest` (le dernier email) et `DELETE http://localhost:8025/api/v1/messages` (tout vider).

---

## 🔗 Liens

- [[01 Docker Compose — base de données et API]] — ajouter un service à côté de la base
- [[10 Lien d'accès par email (jeton à durée limitée)]] — un cas d'usage typique
- [[01 Clean architecture en couches]] — le projet-feuille

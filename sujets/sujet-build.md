---
tags:
  - projet/brain-bean
  - type/index
  - sujet/build
  - statut/a-jour
genere: true
---

# 🧠 Sujet — build

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/build` : **21 notes** dans **4 vaults** (Vue_Doc, doc_C-plus, doc_kotlin, dotnet_doc).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/la base/02 Créer et lancer un projet Vue|02 Créer et lancer un projet Vue]] — npm create vue génère le projet, main.ts le démarre, et trois commandes suffisent au quotidien.
- [[Vue_Doc/la base/03 TypeScript dans Vue|03 TypeScript dans Vue]] — Un projet Vue est en TypeScript grâce à quatre éléments ajoutés par npm create vue.

---

## 📁 doc_C-plus

- [[doc_C-plus/01 Démarrer/02 Installer les outils C++|02 Installer les outils C++]] — Sous Windows, il faut le compilateur de Microsoft (via Visual Studio ou ses Build Tools), CMake et Ninja pour construire, vcpkg pour les…
- [[doc_C-plus/05 Construire/00 Construire un projet C++|00 Construire un projet C++]] — Dès qu'un projet a plus d'un fichier, on ne compile plus à la main : CMake décrit le projet (quels fichiers, quelles bibliothèques), vcpk…
- [[doc_C-plus/05 Construire/01 CMake — les bases|01 CMake — les bases]] — CMake lit des fichiers CMakeLists.txt qui décrivent des cibles (un exe, une bibliothèque) avec leurs sources et leurs liens, puis génère…
- [[doc_C-plus/05 Construire/02 CMake — une bibliothèque par couche|02 CMake — une bibliothèque par couche]] — Chaque couche de l'architecture (01 Les couches et la règle des dépendances) devient une bibliothèque statique CMake qui ne lie que les c…
- [[doc_C-plus/05 Construire/03 CMakePresets|03 CMakePresets]] — CMakePresets.json range les configurations toutes prêtes (générateur, compilateur, toolchain vcpkg, options) sous un nom court : cmake --…
- [[doc_C-plus/05 Construire/04 vcpkg — les dépendances|04 vcpkg — les dépendances]] — vcpkg est le gestionnaire de bibliothèques C++ de Microsoft : on liste ce qu'on veut dans vcpkg.json, et au premier cmake --preset, il té…
- [[doc_C-plus/05 Construire/05 Options de compilation et avertissements|05 Options de compilation et avertissements]] — Le compilateur sait repérer beaucoup de bugs (conversions qui perdent de l'info, variables non initialisées, résultats ignorés) si on lui…
- [[doc_C-plus/05 Construire/06 clang-format et clang-tidy|06 clang-format et clang-tidy]] — clang-format remet le code en forme tout seul (indentation, accolades, ordre des #include) : plus jamais de débat de style.
- [[doc_C-plus/05 Construire/08 Script de vérification avant commit|08 Script de vérification avant commit]] — Un script PowerShell lance tout ce qui doit être vert avant un commit — format C++, vérifications du frontend, build debug avec AddressSa…
- [[doc_C-plus/07 Interface/04 Embarquer le frontend dans l'exe|04 Embarquer le frontend dans l'exe]] — CMake lance npm run build, puis CMakeRC transforme chaque fichier de frontend/dist/ en tableau d'octets compilé dans l'exe.
- [[doc_C-plus/10 Tutoriel/01 Étape 1 — le squelette|01 Étape 1 — le squelette]] — On pose la structure du projet — CMake, presets, vcpkg, options de compilation, formatage — et on fait passer un premier test.
- [[doc_C-plus/10 Tutoriel/09 Étape 9 — livrer|09 Étape 9 — livrer]] — On construit la version release (optimisée, sans outils de développement), on vérifie la checklist de sécurité, et on obtient un seul .ex…

---

## 📁 doc_kotlin

- [[doc_kotlin/gradle/00 Gradle|00 Gradle]] — Gradle est l'outil qui fabrique l'application : il récupère les bibliothèques, compile le code et assemble le tout en APK.
- [[doc_kotlin/gradle/01 Les fichiers Gradle|01 Les fichiers Gradle]] — Un projet Android a plusieurs fichiers Gradle, et chacun a un seul rôle.
- [[doc_kotlin/gradle/02 Ajouter une dépendance|02 Ajouter une dépendance]] — Ajouter une lib au projet (par exemple Koin ou navigation-compose) en passant par le catalogue de versions, comme dans Metrix.
- [[doc_kotlin/gradle/03 Le bloc android|03 Le bloc android]] — Le bloc android { } de app/build.gradle.kts est la fiche technique de l'app : son identifiant, les versions d'Android qu'elle supporte, e…
- [[doc_kotlin/gradle/04 Commandes et erreurs Gradle|04 Commandes et erreurs Gradle]] — Les commandes pour lancer Gradle à la main, et un tableau des erreurs les plus fréquentes avec leur solution.
- [[doc_kotlin/la base/1 l'app/06 Organisation du projet|06 Organisation du projet]] — Un projet Android, c'est un module app qui contient 3 choses : le manifest, le code (rangé en packages) et les ressources, plus les fichi…

---

## 📁 dotnet_doc

- [[dotnet_doc/docker/01 Docker Compose — base de données et API|01 Docker Compose — base de données et API]] — Un docker-compose.yml à la racine de la solution lance la base de données, puis, quand on veut être au plus près de la prod, l'API elle-m…

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

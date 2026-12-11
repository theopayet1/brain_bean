---
tags:
  - projet/brain-bean
  - type/index
  - sujet/ui
  - statut/a-jour
genere: true
---

# 🧠 Sujet — ui

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/ui` : **25 notes** dans **3 vaults** (Vue_Doc, doc_C-plus, doc_kotlin).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 Vue_Doc

- [[Vue_Doc/02 Les composants Vue|02 Les composants Vue]] — Un composant Vue tient dans un seul fichier .vue : le code, le HTML et le style.

---

## 📁 doc_C-plus

- [[doc_C-plus/07 Interface/00 Interface graphique en C++|00 Interface graphique en C++]] — L'interface est une page web (HTML, CSS, TypeScript avec Preact) affichée dans une fenêtre native par saucer (qui utilise le moteur WebVi…
- [[doc_C-plus/07 Interface/01 Choisir sa techno d'interface|01 Choisir sa techno d'interface]] — Le C++ n'a pas d'interface graphique « officielle ».
- [[doc_C-plus/07 Interface/02 saucer — ouvrir une fenêtre|02 saucer — ouvrir une fenêtre]] — Avec saucer, on crée une application (saucer::application::init), puis une fenêtre avec navigateur (saucer::webview), on règle sa taille…
- [[doc_C-plus/07 Interface/03 Le frontend (Vite, TypeScript, Preact)|03 Le frontend (Vite, TypeScript, Preact)]] — Le dossier frontend/ est un petit projet web indépendant : Preact pour les composants, TypeScript strict pour les types, Vite pour constr…
- [[doc_C-plus/07 Interface/04 Embarquer le frontend dans l'exe|04 Embarquer le frontend dans l'exe]] — CMake lance npm run build, puis CMakeRC transforme chaque fichier de frontend/dist/ en tableau d'octets compilé dans l'exe.
- [[doc_C-plus/07 Interface/05 Le pont C++ JavaScript — le protocole|05 Le pont C++ JavaScript — le protocole]] — Le JavaScript envoie un message JSON { id, function, request } ; le C++ répond { id, ok: true, data } ou { id, ok: false, code, message }.
- [[doc_C-plus/07 Interface/06 Le pont côté C++|06 Le pont côté C++]] — La classe Bridge reçoit un texte JSON et renvoie un texte JSON.
- [[doc_C-plus/07 Interface/07 Le pont côté TypeScript|07 Le pont côté TypeScript]] — client.ts transforme le va-et-vient de messages en promesses : call('addBook', ...) envoie le message, garde la promesse sous son id, et…
- [[doc_C-plus/07 Interface/08 Le fil de travail|08 Le fil de travail]] — Le fil de l'interface ne doit jamais attendre la base de données, sinon la fenêtre se fige.
- [[doc_C-plus/07 Interface/09 Sécuriser la webview|09 Sécuriser la webview]] — Une webview est un vrai navigateur : sans précaution, une page pourrait charger un script externe, naviguer vers un site, retenir les sai…
- [[doc_C-plus/07 Interface/10 Écrans et composants Preact|10 Écrans et composants Preact]] — Un composant Preact est une fonction qui reçoit des props et renvoie du JSX (du HTML dans le code).
- [[doc_C-plus/07 Interface/11 CSS et thème|11 CSS et thème]] — Toutes les couleurs, polices et tailles sont des variables CSS déclarées une seule fois dans :root (base.css) ; le reste du CSS n'utilise…
- [[doc_C-plus/07 Interface/12 Travailler l'interface sans le C++|12 Travailler l'interface sans le C++]] — Recompiler le C++ à chaque retouche de CSS serait très lent.
- [[doc_C-plus/09 Tests/04 Tester le pont|04 Tester le pont]] — Comme le pont reçoit un texte et renvoie un texte, on le teste sans fenêtre : on lui passe une demande JSON et on compare la réponse cara…
- [[doc_C-plus/10 Tutoriel/02 Étape 2 — la fenêtre|02 Étape 2 — la fenêtre]] — On ajoute la couche app avec un main minimal : une fenêtre saucer qui affiche une page web.
- [[doc_C-plus/10 Tutoriel/03 Étape 3 — le frontend embarqué|03 Étape 3 — le frontend embarqué]] — On crée le projet frontend/ (Vite + TypeScript + Preact), on le fait construire par CMake, on l'embarque avec CMakeRC, et la fenêtre l'af…
- [[doc_C-plus/10 Tutoriel/07 Étape 7 — le pont|07 Étape 7 — le pont]] — On crée la couche bridge (DTO, messages, Bridge, Worker), on la teste sans fenêtre, puis on assemble tout dans le main : base, service, p…
- [[doc_C-plus/10 Tutoriel/08 Étape 8 — les écrans|08 Étape 8 — les écrans]] — On écrit le côté TypeScript du pont (client.ts, api.ts, types.ts, simulation.ts), puis les écrans (liste, ajout, confirmation) et le CSS.

---

## 📁 doc_kotlin

- [[doc_kotlin/compose/00 Compose|00 Compose]] — Compose, c'est construire l'UI avec des fonctions (pas des balises), en empilant des composants comme des Lego.
- [[doc_kotlin/compose/01 UI déclarative|01 UI déclarative]]
- [[doc_kotlin/compose/02 Les composants|02 Les composants]]
- [[doc_kotlin/compose/03 Le modifier|03 Le modifier]]
- [[doc_kotlin/compose/04 MainActivity|04 MainActivity]] — Tu as déjà un projet qui run.
- [[doc_kotlin/compose/05 Les previews|05 Les previews]] — Une preview, c'est un aperçu d'un composable directement dans Android Studio, sans lancer l'émulateur.

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

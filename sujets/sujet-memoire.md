---
tags:
  - projet/brain-bean
  - type/index
  - sujet/memoire
  - statut/a-jour
genere: true
---

# 🧠 Sujet — memoire

> [!abstract] En une phrase
> Toutes les notes taguées `#sujet/memoire` : **8 notes** dans **1 vault** (doc_C-plus).

> [!warning] Note générée
> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.

---

## 📁 doc_C-plus

- [[doc_C-plus/02 Le langage/06 Références et pointeurs|06 Références et pointeurs]] — Une référence (T&) est un autre nom pour un objet qui existe déjà ; un pointeur (T*) est une adresse qui peut être vide (nullptr) et chan…
- [[doc_C-plus/03 Mémoire/00 La mémoire en C++|00 La mémoire en C++]] — En C++, il n'y a pas de ramasse-miettes : chaque objet est détruit à un moment précis, connu à l'avance.
- [[doc_C-plus/03 Mémoire/01 Pile et tas|01 Pile et tas]] — Les variables locales vivent sur la pile (*stack*) : rapide, automatique, détruit à la fin du bloc.
- [[doc_C-plus/03 Mémoire/02 RAII|02 RAII]] — RAII (« l'acquisition d'une ressource est une initialisation ») : on confie chaque ressource à un objet dont le constructeur la prend et…
- [[doc_C-plus/03 Mémoire/03 Pointeurs intelligents|03 Pointeurs intelligents]] — Un pointeur intelligent est un pointeur qui libère tout seul ce qu'il pointe.
- [[doc_C-plus/03 Mémoire/04 Copie et déplacement|04 Copie et déplacement]] — Copier un objet duplique tout son contenu ; le déplacer (std::move) transfère son contenu sans copie et laisse l'original vide.
- [[doc_C-plus/03 Mémoire/05 Durée de vie et pièges|05 Durée de vie et pièges]] — Le bug mémoire typique du C++ moderne n'est plus la fuite, c'est la référence pendante : on garde une référence, un pointeur ou une vue v…
- [[doc_C-plus/08 Données/01 SQLite — enveloppe RAII|01 SQLite — enveloppe RAII]] — SQLite s'utilise par une API C (sqlite3_open, sqlite3_prepare, sqlite3_step…) où il faut tout libérer à la main et tester chaque code de…

---

## 🔗 Liens

- [[brain_bean]] — la carte de tous les vaults et sujets

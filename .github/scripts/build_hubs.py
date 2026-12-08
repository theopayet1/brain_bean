"""Build the topic hubs of brain_bean.

Reads every note of the synced vaults, groups them by `sujet/` tag and writes:
- sujets/sujet-<name>.md : one hub per topic, linking every note of that topic, all vaults mixed;
- brain_bean.md          : the central map, linking each vault's table of contents and every hub.

These files are regenerated on each sync: never edit them by hand.
Usage: python build_hubs.py <brain_bean root>
"""
import os
import re
import shutil
import sys
import unicodedata
from collections import defaultdict

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
HUB_DIR = "sujets"
MAP_FILE = "brain_bean.md"
SKIPPED_DIRS = {".git", ".github", ".obsidian", ".trash", "node_modules", HUB_DIR}
MIN_NOTES = 2  # a topic with a single note links nothing: no hub for it


def nfc(text):
    return unicodedata.normalize("NFC", text)


def hub_name(topic):
    return "sujet-" + re.sub(r"[^\w-]", "-", topic)


def parse_tags(text):
    """Tags from the front-matter, plus inline #tags outside code."""
    tags = set()
    front = re.match(r"^---\n(.*?)\n---", text, re.S)
    if front:
        block = re.search(r"^tags:[ \t]*\n((?:[ \t]+-.*\n?)+)", front.group(1) + "\n", re.M)
        if block:
            tags.update(re.findall(r"-[ \t]*[\"']?([^\"'\n#]+?)[\"']?[ \t]*$", block.group(1), re.M))
        inline = re.search(r"^tags:[ \t]*\[(.*)\]", front.group(1), re.M)
        if inline:
            tags.update(t.strip().strip("\"'") for t in inline.group(1).split(","))
    body = text[front.end():] if front else text
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    body = re.sub(r"`[^`\n]*`", "", body)
    tags.update(re.findall(r"(?<![\w&/#])#([a-z][\w-]*/[\w/-]+)", body))
    return {t.strip().lstrip("#") for t in tags if t.strip()}


def parse_summary(text):
    """First sentence of the `> [!abstract]` callout, kept short."""
    match = re.search(r"^>\s*\[!abstract\][^\n]*\n((?:>.*\n?)+)", text, re.M | re.I)
    if not match:
        return ""
    summary = " ".join(line.lstrip(">").strip() for line in match.group(1).splitlines())
    summary = re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", summary)  # [[a|b]] -> b
    summary = re.sub(r"\*\*|`", "", summary).strip()
    summary = re.split(r"(?<=[.!?])\s", summary)[0]
    return summary if len(summary) <= 140 else summary[:137].rstrip() + "…"


def read_notes():
    notes = []
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIPPED_DIRS)
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            rel = nfc(os.path.relpath(path, ROOT).replace(os.sep, "/"))
            if rel == MAP_FILE:
                continue
            with open(path, encoding="utf-8", errors="replace") as f:
                text = nfc(f.read().replace("\r\n", "\n"))
            notes.append({
                "rel": rel,
                "link": rel[:-3],
                "title": nfc(name[:-3]),
                "vault": rel.split("/")[0] if "/" in rel else None,
                "tags": parse_tags(text),
                "summary": parse_summary(text),
            })
    return notes


def wiki(note):
    """Link by full path: names like README exist in several vaults."""
    return f"[[{note['link']}|{note['title']}]]"


def bullet(note):
    return f"- {wiki(note)}" + (f" — {note['summary']}" if note["summary"] else "")


def front_matter(extra_tags=()):
    tags = ["projet/brain-bean", "type/index", *extra_tags, "statut/a-jour"]
    lines = ["---", "tags:", *[f"  - {t}" for t in tags], "genere: true", "---", ""]
    return "\n".join(lines)


GENERATED = (
    "> [!warning] Note générée\n"
    "> Écrite par la synchro (`.github/scripts/build_hubs.py`) : toute modification à la main sera écrasée. "
    "Pour changer son contenu, change les tags `sujet/` des notes dans leur vault d'origine.\n"
)


def build_hub(topic, members):
    by_vault = defaultdict(list)
    for note in members:
        by_vault[note["vault"] or "brain_bean"].append(note)
    vaults = sorted(by_vault)
    lines = [
        front_matter([f"sujet/{topic}"]),
        f"# 🧠 Sujet — {topic}",
        "",
        "> [!abstract] En une phrase",
        f"> Toutes les notes taguées `#sujet/{topic}` : **{len(members)} notes** dans "
        f"**{len(vaults)} {'vaults' if len(vaults) > 1 else 'vault'}** ({', '.join(vaults)}).",
        "",
        GENERATED,
    ]
    for vault in vaults:
        lines += ["---", "", f"## 📁 {vault}", ""]
        lines += [bullet(n) for n in sorted(by_vault[vault], key=lambda n: n["rel"])]
        lines.append("")
    lines += ["---", "", "## 🔗 Liens", "", f"- [[{MAP_FILE[:-3]}]] — la carte de tous les vaults et sujets", ""]
    return "\n".join(lines)


def table_of_contents(vault_notes):
    """The vault's own index: a root note tagged type/index, README as last resort."""
    roots = [n for n in vault_notes if n["rel"].count("/") == 1]
    for pick in (
        lambda n: "type/index" in n["tags"] and n["title"] != "README",
        lambda n: n["title"] == "README",
        lambda n: True,
    ):
        found = [n for n in roots if pick(n)]
        if found:
            return found[0]
    return None


def build_map(notes, hubs):
    vaults = defaultdict(list)
    for note in notes:
        if note["vault"]:
            vaults[note["vault"]].append(note)
    lines = [
        front_matter(),
        "# 🗺️ brain_bean — la carte",
        "",
        "> [!abstract] En une phrase",
        "> Le point d'entrée du graphe : le sommaire de chaque vault, puis les **sujets** qui relient les vaults entre eux.",
        "",
        GENERATED,
        "---",
        "",
        "## 📚 Les vaults",
        "",
        "| Dossier | Sommaire | Notes |",
        "|---|---|---|",
    ]
    tocs = set()
    for vault in sorted(vaults):
        toc = table_of_contents(vaults[vault])
        if toc:
            tocs.add(toc["rel"])
        cell = wiki(toc).replace("|", "\\|") if toc else "—"  # a bare | would split the table cell
        lines.append(f"| {vault} | {cell} | {len(vaults[vault])} |")
    # READMEs are GitHub landing pages, rarely linked from inside a vault: list them so none floats alone.
    readmes = [n for n in notes if n["vault"] and n["title"] == "README" and n["rel"] not in tocs]
    if readmes:
        lines += ["", "---", "", "## 📄 README des repos", ""]
        for note in sorted(readmes, key=lambda n: n["rel"]):
            folder = note["rel"].rsplit("/", 1)[0]  # every title is README: name it by its folder
            lines.append(f"- [[{note['link']}|{folder}]]" + (f" — {note['summary']}" if note["summary"] else ""))
    shared = [(t, m) for t, m in hubs if len({n["vault"] for n in m}) > 1]
    local = [(t, m) for t, m in hubs if len({n["vault"] for n in m}) <= 1]
    lines += ["", "---", "", "## 🔀 Sujets qui relient plusieurs vaults", ""]
    for topic, members in shared:
        names = sorted({n["vault"] or "brain_bean" for n in members})
        lines.append(f"- [[{HUB_DIR}/{hub_name(topic)}|{topic}]] — {len(members)} notes, {', '.join(names)}")
    if not shared:
        lines.append("_Aucun pour l'instant : réutilise les mêmes tags `sujet/` d'un vault à l'autre._")
    lines += ["", "---", "", "## 🧩 Sujets d'un seul vault", ""]
    for topic, members in local:
        lines.append(f"- [[{HUB_DIR}/{hub_name(topic)}|{topic}]] — {len(members)} notes, {members[0]['vault'] or 'brain_bean'}")
    lines += ["", "---", "", "## 🔗 Liens", "", "- [[guide/04-ecrire-une-note]] — comment taguer une note pour qu'elle rejoigne un sujet", ""]
    return "\n".join(lines)


def main():
    notes = read_notes()
    topics = defaultdict(list)
    for note in notes:
        for tag in note["tags"]:
            if tag.startswith("sujet/") and len(tag) > len("sujet/"):
                topics[tag[len("sujet/"):]].append(note)
    hubs = sorted(
        ((t, m) for t, m in topics.items() if len(m) >= MIN_NOTES),
        key=lambda tm: (-len({n["vault"] for n in tm[1]}), -len(tm[1]), tm[0]),
    )

    hub_dir = os.path.join(ROOT, HUB_DIR)
    shutil.rmtree(hub_dir, ignore_errors=True)  # drop hubs of topics that no longer exist
    os.makedirs(hub_dir)
    for topic, members in hubs:
        with open(os.path.join(hub_dir, f"{hub_name(topic)}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(build_hub(topic, members))
    with open(os.path.join(ROOT, MAP_FILE), "w", encoding="utf-8", newline="\n") as f:
        f.write(build_map(notes, hubs))
    print(f"{len(notes)} notes, {len(hubs)} sujet hubs written to {HUB_DIR}/ and {MAP_FILE}")


if __name__ == "__main__":
    main()

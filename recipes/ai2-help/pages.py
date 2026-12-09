#!/usr/bin/env python3
"""Turn AI-2's manual pages and README into the plain text this Knowledge
Pack is built from: the markup goes, the words stay.

    python3 pages.py /path/to/ai-2 pages/

`/path/to/ai-2` is a checkout of https://github.com/ProWoos-Devs/ai-2 at the
release the pack is built for. One .txt per manual page (manual/*.md, which
the public wiki is a copy of) plus README.txt. A table becomes one line per
row, a heading a line of its own, a link its text."""
import pathlib
import re
import sys


def plain(markdown: str) -> str:
    out, fenced = [], False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            fenced = not fenced
            out.append("")
            continue
        if fenced:
            out.append(line.rstrip())
            continue
        if re.fullmatch(r"\s*\|?[\s:|-]+\|[\s:|-]*", line):      # the rule under a table's head
            continue
        if re.fullmatch(r"\s*<!--.*-->\s*", line):
            continue
        line = re.sub(r"<[^>]+>", " ", line)                      # HTML, such as the logo
        line = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", line)         # pictures
        line = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\1", line)  # [[text|Page]]
        line = re.sub(r"\[\[([^\]]+)\]\]", r"\1", line)           # [[Page]]
        line = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",                 # [text](address): keep an address not in the text
                      lambda m: m.group(1) if m.group(1) == m.group(2) or not m.group(2).startswith("http")
                      else f"{m.group(1)} ({m.group(2)})", line)
        line = re.sub(r"^\s{0,3}#{1,6}\s*", "", line)             # headings
        line = re.sub(r"^(\s*)[*+-]\s+", r"\1", line)             # bullets
        line = re.sub(r"(\*\*|__)(.+?)\1", r"\2", line)           # bold
        line = line.replace("`", "")
        if "|" in line and line.strip().startswith("|"):          # a table row
            line = "  ".join(c.strip() for c in line.strip().strip("|").split("|"))
        out.append(re.sub(r"[ \t]+", " ", line).rstrip())
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    return text + "\n"


def main(repo: str, dest: str) -> None:
    repo, dest = pathlib.Path(repo), pathlib.Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    for page in sorted((repo / "manual").glob("*.md")):
        title = page.stem.replace("-", " ")
        (dest / f"{page.stem}.txt").write_text(f"{title}\n\n{plain(page.read_text(encoding='utf-8'))}",
                                               encoding="utf-8")
    # The README's last section, About, says who made AI-2 and with which
    # tools. It answers no question about using AI-2, so it stays out; the
    # manifest's attribution names the author.
    readme = (repo / "README.md").read_text(encoding="utf-8").split("\n## About\n")[0]
    (dest / "README.txt").write_text("AI-2, what it is\n\n" + plain(readme), encoding="utf-8")
    print(f"{len(list(dest.glob('*.txt')))} pages in {dest}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

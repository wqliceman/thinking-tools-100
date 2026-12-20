"""Check the catalogue and its discoverability. Run with Python 3.9+."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


entry = read(root / "SKILL.md")
name = re.search(r"^name: ([a-z0-9-]+)$", entry, re.M).group(1)
for path in ("README.md", "agents/openai.yaml"):
    require("$" + name in read(root / path), f"Wrong invocation in {path}")

links = re.findall(r"\]\((references/[^)]+\.md)\)", entry)
files = {p.relative_to(root).as_posix() for p in (root / "references").glob("*.md")}
require(len(links) == len(set(links)) and set(links) == files,
        f"Unlinked, duplicate or missing reference: {files ^ set(links)}")

counts = [6, 15, 16, 10, 10, 14, 10, 8, 10]
expected = {f"{i}.{j}" for i, n in enumerate(counts, 1) for j in range(1, n + 1)}
expected.add("100")
ids, names = set(), set()
for path in links:
    rows = read(root / path).splitlines()[4:]
    require(any(rows), f"No tools in {path}")
    for line, row in enumerate(rows, 5):
        where = f"{path}:{line}"
        cells = [x.strip() for x in row.strip("|").split("|")]
        require(row.startswith("| ") and row.endswith(" |") and len(cells) == 5
                and all(cells), f"{where} expected five nonempty columns")
        number, title = cells[:2]
        require(number not in ids, f"{where} duplicate ID {number}")
        require(title not in names, f"{where} duplicate tool {title}")
        ids.add(number)
        names.add(title)
require(ids == expected, f"Missing {expected - ids}, unexpected {ids - expected}")
print(f"OK: {name}, {len(files)} linked files, {len(ids)} distinct tools")

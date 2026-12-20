"""Check local files, or verify and fast-forward from the personal repo."""
import argparse
import io
import re
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGIN = "https://github.com/wqliceman/thinking-tools-100.git"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check(root):
    def read(path):
        return path.read_text(encoding="utf-8")

    entry = read(root / "SKILL.md")
    name = "thinking-tools-100"
    require(entry.startswith(f"---\nname: {name}\ndescription: ") and "\n---\n" in entry,
            "Check SKILL.md name and description")
    for path in ("README.md", "agents/openai.yaml"):
        require("$" + name in read(root / path), f"Wrong invocation in {path}")

    links = re.findall(r"\]\((references/[^)]+\.md)\)", entry)
    files = {"references/" + p.name for p in (root / "references").iterdir()
             if p.name.endswith(".md")}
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


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8").strip()


def update():
    require(git("remote", "get-url", "origin") == ORIGIN, "更新来源不是个人仓库，已停止。")
    require(git("branch", "--show-current") == "main", "请先确认当前分支是 main。")
    require(not git("status", "--porcelain"), "有本地修改，请先检查并提交，已停止更新。")
    git("fetch", "origin", "main")
    old, new = git("rev-parse", "HEAD"), git("rev-parse", "origin/main")
    require(git("merge-base", old, new) == old, "本地有独立提交，请先核对历史。")

    # Inspect the exact candidate as data before changing any working files.
    data = subprocess.check_output(["git", "archive", "--format=zip", new], cwd=ROOT)
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        check(zipfile.Path(archive))
    if old == new:
        print("已是最新版本", old[:8])
        return
    require(not git("status", "--porcelain") and git("rev-parse", "HEAD") == old
            and git("branch", "--show-current") == "main", "检查期间工作区发生变化，已停止。")
    print(git("merge", "--ff-only", new))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--update", action="store_true", help="校验自己的远端 main，再快进更新")
    if parser.parse_args().update:
        update()
    else:
        check(ROOT)

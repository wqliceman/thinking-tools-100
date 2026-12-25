"""Check local files, or verify and fast-forward from the personal repo."""
import argparse
import hashlib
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
    version = re.search(r'^metadata:\n  version: "([0-9]+\.[0-9]+\.[0-9]+)"$', entry.split("\n---\n", 1)[0], re.M)
    require(version, "Expected metadata.version in SKILL.md")
    for path in ("README.md", "agents/openai.yaml"):
        require("$" + name in read(root / path), f"Wrong invocation in {path}")

    links = re.findall(r"\]\((references/[^)]+\.md)\)", entry)
    files = {"references/" + p.name for p in (root / "references").iterdir()
             if p.name.endswith(".md")}
    require(len(links) == 10 and len(set(links)) == 10 and set(links) == files,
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
    print(f"OK: {name} v{version[1]}, {len(files)} linked files, {len(ids)} distinct tools")
    return version[1], links


def package(output):
    version, links = check(ROOT)
    name = "thinking-tools-100"
    files = {p: (ROOT / p).read_text(encoding="utf-8") for p in ["SKILL.md", "README.md", *links]}
    header, body = files["SKILL.md"].split("\n---\n", 1)
    # WorkBuddy 展示字段仅放在专用包，避免通用客户端拒绝额外的顶层字段。
    workbuddy = header.split("\nmetadata:", 1)[0] + f"""
display_name: 现代思维工具 100
display_name_en: Thinking Tools 100
description_zh: 用 100 个思维工具澄清问题、比较选择、练习与复盘。
description_en: Use 100 thinking tools to clarify questions, compare options, practice and reflect.
version: "{version}"
author: wqliceman
---
""" + re.sub(r"\[([^\]]+)\]\((references/[^)]+\.md)\)", r"\1 @\2", body)

    output.mkdir(parents=True, exist_ok=False)
    checksums = []
    for suffix in ("", "-workbuddy"):
        path = output / f"{name}{suffix}.zip"
        contents = files.copy()
        if suffix:
            contents["SKILL.md"] = workbuddy
        else:
            contents["agents/openai.yaml"] = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
        with zipfile.ZipFile(path, "x") as archive:
            for key, text in contents.items():
                archive.writestr(zipfile.ZipInfo(f"{name}/{key}"), text, zipfile.ZIP_DEFLATED)
        checksums.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n")
    (output / "SHA256SUMS").write_text("".join(checksums), encoding="utf-8", newline="\n")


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
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--package", type=Path, help="在新目录生成通用和 WorkBuddy 发行包")
    actions.add_argument("--update", action="store_true", help="校验自己的远端 main，再快进更新")
    args = parser.parse_args()
    if args.update:
        update()
    elif args.package:
        package(args.package)
    else:
        check(ROOT)

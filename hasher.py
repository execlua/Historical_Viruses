import hashlib
from pathlib import Path

ROOT = Path(".")
OUTPUT = ROOT / "hashes.md"

SKIP_DIR_NAMES = {
    ".git",
    "cih source",
    "mydoom src",
    "wannacry decompiled",
    "wannacrydecompiled",
}

SKIP_EXTS = {
    ".c", ".cpp", ".h", ".hpp", ".asm", ".rc", ".idb",
    ".md", ".txt", ".py", ".sh", ".gitignore",
}

SKIP_FILES = {
    "hashes.md",
    "makefile",
    ".ds_store",
    ".gitignore",
}

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def should_skip(path: Path) -> bool:
    rel_parts = [p.lower() for p in path.relative_to(ROOT).parts[:-1]]
    if any(part in SKIP_DIR_NAMES for part in rel_parts):
        return True
    name_lower = path.name.lower()
    if name_lower in SKIP_FILES:
        return True
    if path.suffix.lower() in SKIP_EXTS:
        return True
    return False

def main():
    entries = []
    for p in sorted(ROOT.rglob("*"), key=lambda x: x.as_posix().lower()):
        if not p.is_file() or should_skip(p):
            continue
        rel = p.relative_to(ROOT).as_posix()
        entries.append((rel, sha256_file(p)))

    lines = [
        "# SHA-256 Hashes",
        "",
        f"Total files hashed: {len(entries)}",
        "",
        "| Path | SHA-256 |",
        "| :--- | :--- |",
    ]
    for rel, digest in entries:
        lines.append(f"| `{rel}` | `{digest}` |")

    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(entries)} entries to {OUTPUT}")

if __name__ == "__main__":
    main()

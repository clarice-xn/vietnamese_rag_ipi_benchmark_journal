#!/usr/bin/env python3
import argparse, hashlib
from pathlib import Path
def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest()
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    root = Path(__file__).resolve().parent.parent
    sf = root / "SHA256SUMS.txt"
    if args.verify:
        for line in sf.read_text(encoding="utf-8").splitlines():
            if line.strip():
                exp, rel = line.split("  ", 1)
                act = sha256_file(root / rel)
                assert act == exp, f"Mismatch: {rel}"
        print("All SHA-256 checksums verified OK.")
    else:
        lines = [f"{sha256_file(p)}  {p.relative_to(root).as_posix()}" for p in sorted(root.rglob("*")) if p.is_file() and p.name != "SHA256SUMS.txt" and ".git" not in p.parts]
        sf.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"Wrote {len(lines)} checksums.")
if __name__ == "__main__":
    main()

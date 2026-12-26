"""Regenerate SHA256SUMS.txt for every file of the repository folder (run from the repository root:
python tools/update_sha256sums.py)."""
import hashlib, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
lines = []
for p in sorted(x for x in root.rglob("*") if x.is_file() and ".git" not in x.parts and x.name != "SHA256SUMS.txt"):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    lines.append(f"{h.hexdigest()}  {p.relative_to(root).as_posix()}")
(root / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"SHA256SUMS.txt written: {len(lines)} files")

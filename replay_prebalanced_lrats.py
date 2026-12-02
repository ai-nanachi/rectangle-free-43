"""Replay the selected pre-balanced certificates with a separately supplied LRAT checker."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing the extracted pre-balanced ZIP")
    parser.add_argument("checker", type=Path, help="Executable supporting textual LRAT and a VERIFIED marker")
    parser.add_argument("--cited-only", action="store_true", help="Replay the ten cited high-degree leaves")
    args = parser.parse_args()
    root = args.directory.resolve() / "20261129" / "extension-20261130"
    evidence = json.loads((root / "P100-PREBALANCED-291-HIGH-EVIDENCE.json").read_text(encoding="utf-8-sig"))
    roles = {"cited computational subcase"}
    if not args.cited_only:
        roles.update(("companion LRAT to independently exact clique census",
                      "checkable alternative to explicit negative integral weights"))
    leaves = [s for s in evidence["sat_leaves"] if s["role"] in roles]
    if len(leaves) != (10 if args.cited_only else 69):
        raise ValueError("Unexpected evidence roster")
    for leaf in leaves:
        inputs = []
        for key in ("original_cnf", "proof"):
            item = leaf[key]
            p = (root / item["path"]).resolve()
            p.relative_to(args.directory.resolve())
            if digest(p) != item["sha256"].lower():
                raise ValueError(f"{leaf['id']}: input SHA-256 mismatch")
            inputs.append(p)
        result = subprocess.run([args.checker.resolve(), *inputs], capture_output=True, check=True)
        if not any(line.strip() == b"c VERIFIED" for line in result.stdout.splitlines()):
            raise ValueError(f"{leaf['id']}: no affirmative checker verdict")
        print(leaf["id"], "VERIFIED", flush=True)

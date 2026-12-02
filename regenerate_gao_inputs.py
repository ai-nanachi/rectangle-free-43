"""Regenerate two upstream inputs in an extracted balanced evidence directory."""

import hashlib
import json
import sys
import tarfile
from pathlib import Path
from urllib.request import urlopen

URL = "https://arxiv.org/src/1611.00084"
SOURCE = "f940c9c5da84a21e758c9aa619335b056f6673322ddef736d46521bb0f8c9793"
MASKS = "c4c9b3706c04990e0d1da886571a09c19261ec61796d0bf21714daea58f20ead"
WORDS = "ec77f1f2561433cb205b90470281618e6a6e18569556784f3da922d64c685051"


def main(directory):
    sys.path.insert(0, str(directory))
    from gao_extract_marked_fans import run
    archive = directory / "GAO-1611.00084-SOURCE.tar.gz"
    if archive.exists():
        data = archive.read_bytes()
    else:
        with urlopen(URL, timeout=30) as source:
            data = source.read()
    if hashlib.sha256(data).hexdigest() != SOURCE:
        raise ValueError("Gao source archive digest mismatch")
    if not archive.exists():
        archive.write_bytes(data)
    rows = []
    with tarfile.open(archive, "r:gz") as source:
        for case, expected in (("case1-1-phase2",36), ("case1-2-phase2",30), ("case2-phase1",2166)):
            lines = source.extractfile("mycases/"+case+"_SPPP.txt").read().decode("ascii").splitlines()
            seeds = [json.loads(line) for line in lines if line.startswith("[[")]
            if len(seeds) != expected:
                raise ValueError(f"Unexpected parent count for {case}")
            for i, seed in enumerate(seeds):
                rows.append(" ".join(map(str, [case,i,len(seed),*(sum(1<<p for p in r) for r in seed)])))
    masks = ("\r\n".join(rows)+"\r\n").encode("ascii")
    if hashlib.sha256(masks).hexdigest() != MASKS:
        raise ValueError("Parent masks digest mismatch")
    mask_path = directory / "GAO-TWO-HIGH-ROSTER-MASKS-20261203.txt"
    if mask_path.exists() and mask_path.read_bytes() != masks:
        raise ValueError("Existing parent masks differ")
    if not mask_path.exists():
        mask_path.write_bytes(masks)
    words = directory / "GAO-MARKED-FAN-PARENTS-WORDS.txt"
    if not words.exists():
        run(archive, words)
    if hashlib.sha256(words.read_bytes()).hexdigest() != WORDS:
        raise ValueError("Marked fan parent digest mismatch")
    print("Both upstream-derived inputs match their original SHA-256 commitments.")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())

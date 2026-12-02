"""Reconstruct and check a symmetric maximizer using the Afzaly–McKay graph data."""

import argparse
import hashlib
from itertools import combinations
from pathlib import Path
from urllib.request import urlopen

CATALOGUE = "https://users.cecs.anu.edu.au/~bdm/data/extremal/c4_n43e142.maybe.s6"
CATALOGUE_SHA256 = "ef0147e772b7991edb4da46596cada35c3988a0e2f94d7d19cc4ac83fbeceecd"
MATRIX_SHA256 = "846c14b935ad607e1c157b62c10d97582eda4945ec61ef8aff8341964cc53630"
DIAGONAL = (24, 34, 39, 40, 41, 43)  # one-based vertex labels


def symmetric_matrix(data):
    if hashlib.sha256(data).hexdigest() != CATALOGUE_SHA256:
        raise ValueError("The input differs from the cited catalogue")
    graph = data.decode("ascii").splitlines()[2]  # third graph, one-based
    if not graph.startswith(":j"):
        raise ValueError("Expected a 43-vertex sparse6 graph")
    rows = [set() for _ in range(43)]
    bits = "".join(f"{ord(c)-63:06b}" for c in graph[2:])
    v = 0
    for offset in range(0, len(bits)-6, 7):
        v += int(bits[offset])
        x = int(bits[offset+1:offset+7], 2)
        if x >= 43 or v >= 43:
            break
        if x > v:
            v = x
        else:
            rows[v].add(x+1)
            rows[x].add(v+1)
    if sum(map(len, rows)) != 284 or any(i in r for i, r in enumerate(rows, 1)):
        raise ValueError("Expected 142 loopless undirected edges")
    for i in DIAGONAL:
        rows[i-1].add(i)
    columns = [{i for i, row in enumerate(rows, 1) if j in row} for j in range(1, 44)]
    if rows != columns or sum(map(len, rows)) != 290:
        raise ValueError("Symmetry or weight check failed")
    for family in (rows, columns):
        if any(len(a & b) > 1 for a, b in combinations(family, 2)):
            raise ValueError("A rectangle was found")
    # The original hash receipt uses CRLF line endings for its one-based row lists.
    matrix = "".join(f"{i}: " + " ".join(map(str, sorted(row))) + "\r\n"
                     for i, row in enumerate(rows, 1)).encode("ascii")
    if hashlib.sha256(matrix).hexdigest() != MATRIX_SHA256:
        raise ValueError("The row list differs from the verified witness")
    return matrix


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalogue", type=Path, nargs="?", help="Optional local sparse6 catalogue")
    parser.add_argument("--output", type=Path, help="Save the verified one-based row lists")
    args = parser.parse_args()
    if args.catalogue:
        source = args.catalogue.read_bytes()
    else:
        with urlopen(CATALOGUE, timeout=30) as response:
            source = response.read()
    result = symmetric_matrix(source)
    if args.output:
        with args.output.open("xb") as stream:
            stream.write(result)
    print(f"43 x 43, 290 ones, symmetric, 903 row pairs and 903 column pairs checked; SHA-256 {MATRIX_SHA256}")

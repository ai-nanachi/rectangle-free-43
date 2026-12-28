# The 43 × 43 rectangle-free matrix problem

We submit for independent review a computer-assisted argument that the largest number of ones in a 43 × 43 binary matrix with no all-one 2 × 2 submatrix is **290**. The contribution here is the upper bound. MathOverflow user48028 published the matrix attaining 290 in 2015. We checked its weight and all 903 row pairs and 903 column pairs. [Original construction](https://mathoverflow.net/a/201418) · [MinMax Arena P100](https://minmaxarena.com/en/problems/rectangle-free-matrices)

**Review status, 28 December 2026.** [MinMax Arena](https://minmaxarena.com/en/proofs/rectangle-free-matrices-n43) verified the 290 construction and the case of a single degree-eight vertex with every other degree at most seven. The reviewers also replayed the 69 certificate pairs and the balanced search. They still list optimality as open. [Follow the case reductions and the 69-row evidence index](review/README.md).

### Proof outline

1. By deleting ones it suffices to exclude exactly 291. Degree and intersection counts, structural case reductions, and finite certificates reduce such a board to ten rows of degree six and 33 of degree seven, with the same distribution on the columns.
2. The 33 full rows would give seven-element subsets of a 43-point set. Two rows meet in at most one point, and at most 18 pairs of full rows are disjoint. We prove there are two distinct points each lying on six full rows such that the union of those two families is pairwise intersecting.
3. Preserve those rows and extend them to a maximal pairwise-intersecting family in the board. Its size lies between 15 and 19. Saturating a seed on the 43-point ground set allows us to use Gao's classification with two points of multiplicity seven. Its use and the canonical relabelings are documented in the evidence. [Gao's paper](https://doi.org/10.37236/6473) · [Author's source archive](https://arxiv.org/src/1611.00084)
4. For each representative, test whether it can extend to the required 33 full rows. All five searches were negative. At size 16 an extension would contain a core of 16 additional mutually meeting rows, each missing precisely one seed line. A second implementation checked all 114,464 representatives and also found no such core.

| Seed size | Representatives tested | Feasible full packings |
|---:|---:|---:|
| 15 | 13,951 | 0 |
| 16 | 114,464 | 0 |
| 17 | 305,850 | 0 |
| 18 | 250,148 | 0 |
| 19 | 68,757 | 0 |
| **Total** | **753,170** | **0** |

### Evidence

The versioned release contains the degree/profile evidence and the balanced endgame as separate ZIP archives. Start with the reviewer map and the README inside each archive. Compare the downloaded assets against `SHA256SUMS` before replay. The earlier branches include structural proofs, exact enumeration, and textual LRAT evidence. The archive distinguishes the cited computational leaves from alternative certificates. [Release and evidence downloads](https://github.com/ai-nanachi/rectangle-free-43/releases/tag/v1.0.0) · [Verification guide](VERIFICATION.md)

The local computation is complete. This repository makes the argument and its evidence available for independent review. Platform acceptance and peer review are separate from publication of this package.

### A symmetric example with 290 ones

A symmetric matrix also attains 290. Take the **third graph** (one-based) in the Afzaly–McKay catalogue file for 43 vertices and 142 edges, and set the six diagonal entries numbered **24, 34, 39, 40, 41 and 43** to one. The resulting adjacency matrix has 284 off-diagonal ones and six diagonal ones. The supplied script reconstructs and verifies the row list from the cited original catalogue, including symmetry, all row and column pairs, and the output digest. This establishes the order-43 case of the symmetry question. [Verified row list](symmetric-290.txt) · [Reconstruction script](verify_symmetric_witness.py) · [Afzaly–McKay graph catalogue](https://users.cecs.anu.edu.au/~bdm/data/extremal.html)

### Credits

The publication is maintained by **ai-nanachi**. The Mathematics project used **OpenAI Codex and Astra** for research, software development and audit. The lower construction is credited to **user48028**. External results include **Yibo Gao** on order-six pure partial planes, **Ankan Sadhu** on hexary packing arrays, the order-six permutation-code bound and the nonexistence of a pair of orthogonal Latin squares of order six. See the proof notes for the statements used. [Sadhu, version 3](https://arxiv.org/abs/2608.01606v3) · [MathOverflow construction](https://mathoverflow.net/a/201418)

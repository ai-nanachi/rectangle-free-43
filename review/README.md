# Order 43. A guide to the public evidence

Review guide, 28 December 2026. This index accompanies the [v1.0.0 release](https://github.com/ai-nanachi/rectangle-free-43/releases/tag/v1.0.0). The [Arena ruling](https://minmaxarena.com/en/proofs/rectangle-free-matrices-n43) accepts the branch with exactly one degree-eight vertex on the two axes combined. The challenge still lists the 290 construction due to [user48028](https://mathoverflow.net/a/201418). A proof of optimality needs a reduction of **every** 291-one board to an impossible branch.

## What can be checked directly

[The table](n43-evidence.csv) has one row for each of the 69 selected proofs. It joins the note as publicly edited, the historical generator, the formula and the LRAT trace by archive path and SHA-256. Public file hashes need not equal the original unedited note hashes. The release supplies a map for 83 notes. The table uses the public versions.

From this directory, run `python -B review-matrix.py ASSET_DIRECTORY` with Python 3.11 or later, [the recorded asset metadata](official-release-assets.json) alongside the script, and both released ZIPs plus SHA256SUMS in the named folder. It produces the CSV and [counts](n43-review.json). It reads the archives without executing any of their contents. The two manifests cover 569 and 3,030 files respectively. Counts exclude the manifests themselves. The ten H7 cases map to six generators, and the three R1 and 56 H1 cases add two more. The recorded hashes of the 35 distinct import paths agree. This establishes which inputs were used, subject to the release records. It does not establish that a graph of the stated type would satisfy the inputs.

## Implications still requiring a mathematical reading

Use `20261129/extension-20261130/` in the prebalanced archive. The node names are those of `P100-PREBALANCED-291-REVIEW-DAG.md`. On entry to each branch, keep the two axis sizes, degree bounds, miss counts, high pairings and the normalizations already justified. A relaxation suffices if **every** putative board in the branch gives a satisfying assignment.

1. R0–R4. Check the two rectangular bounds, especially the census before the three terminal weight alternatives in R1. Verify the transition from the rectangular bounds to a matching among high vertices. These are prerequisites of the case split.
2. H1. For just one high vertex, use the [Arena's own complete substitute argument](https://minmaxarena.com/proofs/p100/PROOF.en.md). The 56 PA24 checks are a separate local exclusion in the earlier approach. They do not settle two highs on one side. Nor does the Arena result settle one on each side.
3. H2–H6. Follow the reductions for six or more, five, four, three and then two highs, exchanging axes only where the hypotheses also exchange. Check the common-column and miss partitions in H5 and the match count in H6. `P100-H5-H7-MATHEMATICAL-REFEREE.md` is a bounded audit.
4. H7–H9. For one high vertex on each side, distinguish nonincidence H7 and incidence H8. In H7 isolate matching size 8 from 6 and 7, then retain the ordered-up-to-transposition miss pair. The ten cited SAT certificates concern only specific H7 reductions. H8 has a separate analytical route. Only after this step is the degree-seven cap available.
5. S1–S4. Use the short-cover argument through S2, then take **S3c** in `n43-291-prebalanced-nine-short-gao-reduction.txt`. For its budget-15 step open the other ZIP and read `n43-291-gao-maximal15-excludes-h13.txt` and `GAO-MAXIMAL-B15-VERIFIED-20261203.json`. The packing result used here must be established independently of S4. The external classification is [Gao's order-six work](https://arxiv.org/abs/1611.00084). Once both axes have ten short vertices, their total deficit ten gives the claimed balanced degrees.
6. Complete the transition from that profile to a safe pair of fans, the maximal family, the five rosters, and the terminal tests. The 753,170 negative replays on those rosters have already been reported by the Arena. A replay alone cannot justify that every board would appear there.

## Six H7 inputs on the shorter route

| Family | Graph implication to examine | Entry point in the prebalanced archive |
|---|---|---|
| 00 with losses 1 and 4 | A 5 by 5 table missing one corner has 24 cells. From 276 pairs, remove 46 in rows, 46 in columns and four cross-boundary pairs, leaving 180. Five partitions into six blocks of four use exactly those 180 pairs. Uniqueness of the pivot block in each class plus pair uniqueness permits sorting the classes. | `solve_291_m8_four_one_packing.py` lines 16–40 |
| 00 with two matched singleton lows | Check the crossed matching, the missing corner and the two remaining permutations. Making one permutation the identity leaves the three conjugacy types on three indices. Dropping residual colours only weakens the constraints. | `solve_291_m8_two_single_pairs_geometry.py` lines 17–52. Three cases |
| 11 with one uncoloured full | Review `n43-291-m8-miss11-one-full-shape.txt` first. In the selected orientation, compare the width-five positions, the unique heavy low, the full uncoloured column, and the unique exterior low in Q. In particular the heavy low must see that column and the Q low. The reduction to this arrangement needs particular attention. | `solve_291_m8_miss11_one_full.py` lines 13–38 |
| 22 with exactly one big group | Check the six representatives and how the five other representatives are discharged. For palette 02 use the general asymmetric branch. Within-colour row and column sorting can be justified by choosing a row-major lexicographic maximum in the allowed orbit. | `run291-nonadjacent-fixed-m8-20261201-0705/SOURCE.py.snapshot` lines 34–91. Use the snapshot pinned by the CSV |

The three narrower two/one checks overlap the geometric exclusions. The singleton-55 case has a separate counting argument. These four are retained for corroboration. This route does not assert minimality.

## Reference diagnostic

Of 61 distinct fully spelled-out, backticked plain .txt basenames in the DAG, 13 are absent from the public prebalanced ZIP. Eleven refer to the older S3a and S3b routes, one to the historical S4 summary and one to an old 292 lemma. S3c explicitly avoids the corresponding older cases. This list is separate from the four H1 notes mentioned by the Arena. The diagnostic is limited to literal file names and does not capture abbreviations or implicit dependencies.

Use the S3c route and the two named files in the balanced archive for that step. This guide records the scope of the public review as of 28 December. The original release files are unchanged. OpenAI Codex assisted with the cross-check and preparation of this guide.

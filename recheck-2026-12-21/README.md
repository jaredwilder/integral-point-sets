# Independent recheck of heptagon maximality, 2026-12-21

The theorem and its original proof are by **Jared Wilder** (draft of 25 July 2026, in
[`papers/`](../papers/INTEGRAL-HEPTAGON-MAXIMALITY-2026-07-25.md)). This folder is a second check of it.

New code written from the two published distance tables only (Kreisel-Kurz, arXiv:0804.1303). `sift.c` runs over every
pair of whole-number distance differences and keeps the cells that could give an integer distance. `exact.py` solves
the survivors in exact fractions. Build: `gcc -O3 -march=native -fopenmp -fwrapv -o sift sift.c`, then `exact.py 1`, `exact.py 2`.

| heptagon | base vertices | cells | survivors | whole distance from 3 | from all 7 | exactly the 7 vertices |
|---|---|---:|---:|---:|---:|---|
| H1 (diameter 22270) | 4, 5, 6 | 136,801,313 | 113,696 | 325 | 7 | yes |
| H1 (diameter 22270) | 0, 6, 5 | 307,753,041 | 254,366 | 113 | 7 | yes |
| H2 (diameter 66810) | 4, 2, 5 | 1,335,425,575 | 670,402 | 77 | 7 | yes |

d(2,8) > 30000 also uses the paper's statement that H1 is the only such heptagon of diameter at most 30000.

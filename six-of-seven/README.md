# Points at whole distance from six of the seven points

**Jared Wilder**, 21 December 2026. Programs and output for the two Kreisel-Kurz heptagons.

| heptagon | base triples | cells | outside points with 3 / 4 / 5 / 6 / 7 whole distances |
|---|---:|---:|---|
| H1 (diameter 22270) | all 35 | 18,287,572,175 | 5,939 / 83 / 0 / 3 / 0 |
| H2 (diameter 66810) | 4 | 7,714,679,456 | 693 / 59 / 1 / 4 / 0 |

No outside point reaches all seven, so both heptagons are maximal. Exactly three points reach six for H1 and exactly four
for H2. Each of those seven points is where three lines through disjoint pairs of the six meet. For H2 the counts for 3, 4
and 5 cover only the four triples that were run; the counts for 6 and 7 are complete.

Every point at whole distance from a triple was found by the search for that triple, with no exceptions.

Run: `gcc -O3 -march=native -fopenmp -fwrapv -o sift sift.c`, then `python3 subsets.py H1` and `python3 subsets.py H2`.
The search range comes from Anning and Erdos (1945), in the algorithmic form of Antonov and Kurz (arXiv:0804.1280).

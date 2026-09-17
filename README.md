# Integral point sets in general position

## `d(2,8) > 30000`

An integral point set in general position is a finite planar point set with all pairwise distances integral, no three points collinear, and no four concyclic. Let `d(2,n)` be the minimum possible diameter of such a set on `n` points.

This repository proves

\[
\boxed{d(2,8)>30000}.
\]

The previous hereditary lower bound was

\[
d(2,8)\ge d(2,7)=22270.
\]

## Proof

Kreisel and Kurz determined `d(2,7)=22270` and showed that the minimizing seven-point configuration `H1` is the unique integral heptagon in general position of diameter at most 30000.

The new computation proves that `H1` is **maximal**: the only points in the plane at integral distance from all seven vertices of `H1` are the seven existing vertices themselves.

Combining uniqueness below diameter 30000 with maximality gives the octagon bound immediately.

The maximality search is finite without imposing an arbitrary height cutoff. Triangle inequalities confine the trilateration parameters to a finite grid independent of the candidate point's vertical position.

All load-bearing computation is deterministic and uses exact integer arithmetic.

## Paper

[`papers/integral-heptagon-maximality.tex`](papers/integral-heptagon-maximality.tex) is a compile-ready `amsart` manuscript containing the theorem, proof, maximality proposition, and numerical receipts.

```bash
pdflatex integral-heptagon-maximality.tex
pdflatex integral-heptagon-maximality.tex
```

The manuscript has not been submitted.

## Additional results in the repository

| work | result |
|---|---|
| `INTEGRAL-OCTAGON-DIAMETER-LOWER-BOUND` | `d(2,8)>30000` |
| `INTEGRAL-HEPTAGON-MAXIMALITY` | exact maximality of the unique small-diameter heptagon `H1` |
| `CERTIFIED-ENUMERATION-INTEGRAL-GENERAL-POSITION` | 394 impossibility certificates; exact `d(2,4)=8`, `d(2,5)=73`, `d(2,6)=174` |
| `INTEGRAL-POINT-SETS-EXACT-SEED-MAXIMA` | exact finite clique searches over characteristic-based seed families |
| `INTEGRAL-DISTANCE-FP-GENERAL-POSITION-NOTE` | finite trilateration method without a height bound |
| `EG1066-CERTIFIED-BARRIERS` | seven Lean theorems related to Erdős #1066 |

The seed search over 508 characteristic-2002 triangles and 19 additional characteristics includes exact negative results as well as positive configurations; the best new seed in that finite scan is a five-point set of diameter 669 at characteristic 102.

## Formal material

The Erdős #1066 side package includes seven Lean 4 theorems, among them a mod-3 coloring of the unit triangular lattice and a formal refutation of the Moser-spindle configuration used in that route. Their recorded axiom footprint is

```text
{propext, Classical.choice, Quot.sound}.
```

The broader #1066 formalization is in [`lean-contributions`](https://github.com/jaredwilder/lean-contributions) and [`erdos1066-unit-distance`](https://github.com/jaredwilder/erdos1066-unit-distance).

## Reproducibility

The papers state the finite parameter ranges and reference the exact computation receipts used for every numerical claim. The theorem depends on the exhaustive maximality calculation for `H1`, not on heuristic geometric search.

Author: Jared Wilder. License: Apache-2.0.

# Verification record

Date: **2026-11-26**. Actual local runtime and final command outcomes are
recorded in [validation.json](../data/validation.json). Hosted GitHub Actions
status is recorded separately there; a configured matrix is not a completed
execution.

## Executed computational checks

| Check | Actual scope |
|---|---|
| Original verifier rerun before refactoring | Graphs $n=1,\ldots,18$; symbolic columns $k=1,\ldots,30$ |
| Journal Theorems 5.1 and 6.1 specialization | Exact polynomial identities, all indeterminates |
| Coefficient table used in proof vs raw Theorem 6.1 | Exact polynomial identities |
| Literal run-scan generator vs monoid generator | Every binary word for $0\le n\le12$ |
| Pairwise adjacency vs bit-flip adjacency | Every vertex pair for $0\le n\le10$ |
| All degree counts vs rational function | $1\le n\le20$; largest graph: 17,711 vertices |
| Normalization polynomiality, degrees and leading terms | $1\le k\le40$ |
| Normalized recurrence vs unfactored source recurrence | $1\le k\le40$, exact polynomial residuals |
| Direct rational coefficient recurrence | $1\le k\le8$ |
| Direct derivative extraction, including $1/k!$ | $1\le k\le4$ |
| Degree-two short certificate | Exact rational/polynomial identity |
| Regression and adversarial suite | 20 unittest cases; subcases include the ranges above |
| Optimization robustness | Explicit false check raises under `python -O`; complete evidence reproduction also run under `-O` |

The suite also checks invalid scope rejection, deliberately tampered evidence,
two mutations of the source formula, the $n=0$ convention, the factorial
convention and reduced-denominator cancellation at $k=8$. These adversarial
checks have a limited stated scope; they are not an exhaustive mutation study.

## Changes from the initial verifier

- Replaced bare `assert` mathematical checks with explicit exceptions, so
  optimization cannot silently remove the audit.
- Split source transcription, coefficient routines, graph algorithms,
  verification and command-line handling into importable modules.
- Removed computation as an import side effect.
- Added pinned dependencies, deterministic evidence and a command that fails
  on changed evidence rather than silently overwriting the reference.
- Added a direct vertex predicate and an alternative adjacency algorithm.
- Compared Theorems 5.1 and 6.1 as an additional transcription check.
- Added exact source-byte hashes, a prior-art record and explicit
  interpretation/priority limits.
- Expanded the written proof's base cases, divisibility induction,
  greatest-degree bounds and noncancellation argument.

## What has and has not been proved

The complete written proof establishes the formulas for **every positive
index**, conditional on the cited published Theorem 6.1 as its external
mathematical input. The symbolic ranges above are supplementary finite
checks; they are not the justification for “every”.

Direct graph checks do not independently validate the source identity at all
dimensions. No proof assistant, author confirmation, independent human
specialist review, novelty certification or exhaustive literature review is
claimed. The initial mathematical degree calculation and its general
normalization formulas survived the recheck.

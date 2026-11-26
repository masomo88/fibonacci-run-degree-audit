# Prior-art search record and unresolved novelty

Date: **2026-11-26**. Conclusion: **novelty and priority remain unestablished**.
No exact matching erratum or equivalent statement was identified in the
bounded search described below. This is not a claim that none exists.

## Search scope

Two web search systems were used for the article title, DOI, Conjecture 6.7,
the degree expressions, normalization language and possible errata. Exact or
closely grouped queries included:

```text
"Fibonacci-run" "Conjecture 6.7"
"Fibonacci-run graphs II" erratum correction
"2010.05521" correction conjecture
"Fibonacci-run" "degree" "15k" "11k"
"Fibonacci-run" "6.7" proof correction degree
"Fibonacci-run" "degree" "quasi-polynomial"
"Fibonacci-run" "15k+8" correction
"Fibonacci-run" "floor(k" degree
"Fibonacci-run" "2k+2" degree
"Fibonacci-run" "normalization" conjecture
"Fibonacci-run" "numerator" "degree" "conjecture"
"10.1016/j.dam.2021.05.018" corrigendum erratum correction
```

Further steps:

- Compared the journal PDF with the arXiv v1 PDF and inspected the arXiv
  version listing.
- Inspected the first author's [publication list](https://sites.cs.ucsb.edu/~omer/download_list.html).
- Queried GitHub issues for the specific graph name, conjecture number and
  conjecture wording; no relevant issue was returned.
- Queried default-branch GitHub code for `Fibonacci-run` in
  `1337isnot1337/solved-conjectures`, `PerAlexandersson/RealRooted`, and
  `the-omega-institute/trureturing`. The returned relevant match concerned
  Associated Mersenne graphs, listed below. Search coverage is limited by
  indexing, branch selection and connector access.
- Queried the source DOI's Crossref metadata for correction relationships;
  the actual outcome is recorded in `data/prior-art-metadata.json`.
- Downloaded the two related arXiv preprints below and screened their
  statements and relevant text for the present fixed-total-degree question.

## Nearby work found

| Work | What it addresses | Relevance to this audit |
|---|---|---|
| [Wei–Yang, arXiv:2401.14610](https://arxiv.org/abs/2401.14610), journal DOI [10.1016/j.dam.2025.01.020](https://doi.org/10.1016/j.dam.2025.01.020) | Counterexamples to a conjectured **diameter** formula for $R_n$ | Does not supply the fixed-degree numerator correction in the screened text |
| [Mollard, arXiv:2410.19326](https://arxiv.org/abs/2410.19326), journal DOI [10.1016/j.dam.2025.06.040](https://doi.org/10.1016/j.dam.2025.06.040) | Corrects a **distance-cube** generating function and studies cube polynomials | A genuine nearby correction, but concerns a different invariant; it must not be confused with Conjecture 6.7 |
| [Wei, DOI 10.2989/16073606.2025.2546191](https://doi.org/10.2989/16073606.2025.2546191) | Cube polynomials of Fibonacci- and Lucas-run graphs | Publisher abstract screened; full text not obtained, so a complete exclusion of overlap is not claimed |
| [Eğecioğlu–Klavžar–Mollard, *Fibonacci Cubes with Applications and Variations* (2023)](https://doi.org/10.1142/13228) | Monograph including variants of Fibonacci cubes | Bibliographic entry located; full book unavailable in this audit. Potential coverage of the conjecture remains unchecked |
| [trureturing: Associated Mersenne graphs](https://the-omega-institute.github.io/trureturing-mdbook/Library/Words/wei2024associatedmersenne.html) | Degree enumeration and cube polynomials for **circular** run-constrained graphs; cites the Fibonacci-run degree paper as context | Related AI-assisted/formal work exists. The inspected page does not assert this exact normalization theorem for $R_n$ |

## What the search does not establish

An elementary calculation already implied by an example in the source can
have been noticed without producing an indexed publication. The general
formulas here are corollaries of a published rational function. Accordingly,
the repository is presented as an audit and reproducibility note, not as a
priority claim or a newly settled major conjecture.

There was no contact with the authors, journal editors, or outside reviewers.
No paywalled full-book survey, exhaustive citation graph, private AI-run
history, nonindexed manuscript search, or proof of absence of prior work was
completed. “Never previously checked by AI” is not an established statement
and is not used as a publication claim.

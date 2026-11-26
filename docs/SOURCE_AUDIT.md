# Source and interpretation audit

Audit date: **2026-11-26**. Main source: [EI21](../REFERENCES.md).
The source PDFs were downloaded, visually checked at the conjecture, and
hashed. The [manifest](../data/source-manifest.json) identifies the exact bytes
examined; the full copyrighted documents are not included.

## Source comparison

| Source | Locator | Observation |
|---|---|---|
| Journal PDF on the first author's website | Printed pp. 65–66, PDF pp. 10–11 | Theorem 6.1, Example 6.3 and Conjecture 6.7 checked |
| arXiv:2010.05521v1 | PDF pp. 15–16 | Same denominator exponent and degree expressions in Conjecture 6.7 |
| Journal Theorem 5.1 | Printed p. 61 | Separately transcribed up/down numerator and denominator; specialization $u=d=x$ matches Theorem 6.1 exactly |
| Publisher-indexed article text | Section 6 | Same exact-degree wording and formula; direct publisher page access was intermittent/403, so the PDF is the controlling source |

The contradiction is visible in the actual typeset PDFs. It is not being
inferred solely from OCR, a search snippet, or a secondary summary. The arXiv
landing page listed only v1 at the time of the audit; this does not prove
that no separate erratum exists.

## Alternatives actively considered

| Interpretation or possible issue | Effect |
|---|---|
| “Degree” means exact degree, denominator fixed as printed | The degree-two numerator is uniquely determined and has degree 13 rather than 19 |
| Printed degree is only an upper bound | The countercalculation does not refute this weaker reading; the exact degrees proved here satisfy that upper bound |
| Denominator was intended as $(1-t^2)^{2k+2}$ | The printed degree expressions hold for all positive $k$ by the proof |
| Denominator is right but the degree formulas are wrong | Replacing them by $\lfloor11k/2\rfloor+2$ gives a true statement |
| Numerator/denominator are not reduced | This cannot change the uniquely determined numerator once the denominator is fixed |
| Series includes $R_0$ | Adds only the constant 1 to $f$ and affects $F_0$, not positive $k$ |
| Derivative omitted the factor $1/k!$ | Multiplies a column by a nonzero constant; its degree is unchanged |
| The conjecture starts after the displayed small examples | Formula (5) in the proof shows the same discrepancy of $2k+2$ for every positive $k$ |
| Degree variable and dimension variable interchanged | The source definitions, coefficient extraction and Remark 6.2 fix their roles; the audit uses those roles throughout |
| A nearby result on distance-cube or circular run graphs applies | Those invariants have been screened separately; no exact implication establishing priority for this audit was identified |

The source's unqualified wording is the basis for the literal exact-degree
reading. It does not establish which repair the authors intended. No author
has confirmed the proposed normalization repair.

## Mathematical dependency and limits

The all-index proof is a consequence of published Theorem 6.1. We checked its
transcription against Theorem 5.1 and against literal graphs on a finite
range. We do not claim to have replaced the complete original combinatorial
proof with a new one, or independently proved that source identity from first
principles for all dimensions.

This audit identifies a statement-level inconsistency. It does not establish
that the intended combinatorial conjecture is substantively false. Source
definitions, theorem attribution and possible authorial intent are kept
separate from the symbolic computations.

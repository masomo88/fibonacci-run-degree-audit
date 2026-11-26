# Fibonacci-run degree audit

An exact-arithmetic normalization note on Conjecture 6.7 in Ömer Eğecioğlu and
Vesna Iršič, *Fibonacci-run graphs II: Degree sequences*, Discrete Applied
Mathematics 300 (2021), 56–71,
[doi:10.1016/j.dam.2021.05.018](https://doi.org/10.1016/j.dam.2021.05.018).

The fixed denominator printed in that conjecture and its stated **exact**
numerator degree are incompatible. For degree-two vertices the required
numerator has degree **13**, whereas the statement specifies **19**.
The mismatch follows from Example 6.3 in the same paper.

This repository records the calculation and proves general normalization
formulas as corollaries of the authors' published Theorem 6.1. A missing factor
of two in the denominator exponent is one consistent explanation. **Authorial
intent, novelty and priority are not established.** This is an unrefereed,
AI-assisted audit, with no proof-assistant formalization or independent
specialist review claimed.

## Results and evidence

Let $a_{n,k}$ count vertices of degree $k$ in $R_n$, put
$F_k(t)=\sum_{n\ge1}a_{n,k}t^n$, and set $q=1-t^2$.

| Statement | Status |
|---|---|
| $\deg(q^3F_2)=13$, rather than 19 | Exact algebraic certificate from the source's Example 6.3 |
| $q^{\lfloor k/2\rfloor}F_k\in\mathbb Z[t]$ for all $k\ge1$ | Written induction from published Theorem 6.1 |
| $\deg(q^{k+1}F_k)=\lfloor11k/2\rfloor+2$ for all $k\ge1$ | Written degree and leading-coefficient induction |
| $\deg(q^{2k+2}F_k)=\lfloor15k/2\rfloor+4$ for all $k\ge1$ | Corollary; these are the degrees printed in the conjecture |
| All vertex-degree counts for $1\le n\le20$ | Finite enumeration, compared with the published rational function |
| Normalizations and leading coefficients for $1\le k\le40$ | Finite exact symbolic checks |
| Typographical error intended by the authors | Plausible interpretation, unconfirmed |
| New result or first AI treatment | Not established; no such claim is made |

The normalized denominator is not asserted to be reduced: additional
cancellation at $t=-1$ occurs, for example at $k=8$.

Read the [complete proof](PROOF.md), [source and interpretation audit](docs/SOURCE_AUDIT.md),
[prior-art search and its limits](docs/PRIOR_ART.md),
[verification record](docs/VERIFICATION.md), and
[AI assistance disclosure](docs/AI_ASSISTANCE.md).

## Reproduce

Python **3.11 or newer** is required. Only SymPy and its dependency mpmath are
installed; all mathematical checks use integers or rational functions, without
floating-point root finding. The recorded versions are pinned.

```bash
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell, instead:
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -O scripts/verify.py --check data/verified-results.json
```

The last command recomputes the evidence and compares it with the committed
[deterministic JSON](data/verified-results.json). A mismatch or failed
mathematical check produces a nonzero exit code. Checks remain active with
`python -O`.

To regenerate evidence deliberately, or request smaller bounds:

```bash
python scripts/verify.py --write data/verified-results.json
python scripts/verify.py --max-n 8 --max-k 8
```

The default bounds are $n=20$, $k=40$. Full binary-cube scans independently
check vertex generation through $n=12$; pairwise Hamming-distance comparisons
independently check adjacency through $n=10$. A direct unfactored rational
coefficient recurrence is checked through $k=8$, and direct derivatives through
$k=4$.

The [GitHub Actions workflow](.github/workflows/verify.yml) runs the tests and
evidence reproduction on Python 3.11 and 3.13. **A workflow file is not evidence
that a hosted run has passed**; consult the verification record for actual
executions. No online source access is required by the default checks.

## Layout

- `PROOF.md`: all-index derivation, base cases and degree bounds.
- `fibonacci_audit/model.py`: two source transcriptions and coefficient routines.
- `fibonacci_audit/graphs.py`: literal and monoid vertex generators, two adjacency methods.
- `fibonacci_audit/verification.py`: finite checks with explicit failures.
- `scripts/verify.py`: evidence generation and comparison CLI.
- `tests/test_audit.py`: regression, interpretation and adversarial tests.
- `data/source-manifest.json`: source URLs, locators and downloaded PDF hashes.
- `docs/`: audit scope, references, prior art, AI disclosure and result handoff.

## Attribution and publication

The graph family, Theorems 5.1 and 6.1, and the low-degree examples are due to
Eğecioğlu and Iršič. This repository claims no authorship of those results.
Prepared for Filippo Tomei with assistance from ChatGPT / Codex (OpenAI).

[REFERENCES.md](REFERENCES.md) gives the primary references.
[PUBLISHING.md](PUBLISHING.md) gives upload instructions for the prepared archive.
Original code and documentation are provided under the [MIT license](LICENSE).
Full texts of the cited papers and books are not redistributed.

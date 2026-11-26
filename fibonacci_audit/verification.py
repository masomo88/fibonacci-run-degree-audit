"""Finite exact checks. They supplement, and do not replace, PROOF.md."""

import json
import sympy as sp
from . import model
from .graphs import (degree_counts, known_vertex_count, literal_vertices,
                     monoid_vertices, pairwise_degree_counts)


class VerificationError(RuntimeError):
    pass


def require(condition, message):
    """A check that still runs under python -O."""
    if not condition:
        raise VerificationError(message)


def check_source_identities():
    t, x, q = model.t, model.x, model.q
    numerator, denominator = model.source_fraction()
    ns, ds = model.factored_coefficients()
    require(sp.expand(numerator-sum(ns[j]*x**j for j in range(6))) == 0,
            "Numerator coefficient table disagrees with Theorem 6.1")
    require(sp.expand(denominator-sum(ds[j]*x**j for j in range(6))) == 0,
            "Denominator coefficient table disagrees with Theorem 6.1")
    un, ud = model.up_down_fraction()
    replacement = {model.u: x, model.d: x}
    require(sp.expand(un.subs(replacement)-numerator) == 0,
            "Theorem 5.1 numerator does not specialize to Theorem 6.1")
    require(sp.expand(ud.subs(replacement)-denominator) == 0,
            "Theorem 5.1 denominator does not specialize to Theorem 6.1")
    for j in range(1, 6):
        for label, expr in [("N", ns[j]), ("D", ds[j])]:
            _, remainder = sp.div(sp.Poly(expr, t), sp.Poly(q**(2-j//2), t))
            require(remainder.is_zero, f"Divisibility failed for {label}_{j}")


def check_graphs(max_n=20):
    rows = model.rows_in_t(max_n)
    records = []
    require(rows[0].is_zero, "The source series must start at n=1")
    for n in range(1, max_n+1):
        vertices = monoid_vertices(n)
        counts = degree_counts(vertices, n)
        expected = {int(power[0]): int(coefficient)
                    for power, coefficient in rows[n].terms() if coefficient}
        require(dict(counts) == expected, f"Graph/formula mismatch at n={n}")
        require(len(vertices) == known_vertex_count(n), f"Vertex count n={n}")
        if n <= 12:
            require(vertices == literal_vertices(n), f"Run-scan mismatch n={n}")
        if n <= 10:
            require(counts == pairwise_degree_counts(vertices),
                    f"Pairwise Hamming adjacency mismatch n={n}")
        records.append({"n": n, "vertices": len(vertices),
                        "degree_counts": {str(k): counts[k] for k in sorted(counts)}})
    return records


def check_symbolic(max_k=40):
    t, x, q = model.t, model.x, model.q
    columns = model.normalized_columns(max_k)
    direct = model.direct_columns(min(max_k, 8))
    numerator, denominator = model.source_fraction()
    nx, dx = sp.Poly(numerator, x), sp.Poly(denominator, x)
    qpoly = sp.Poly(q, t)
    records = []
    for k in range(1, max_k+1):
        bk, pk = k//2, columns[k]
        require(pk.degree() == (7*k)//2+2*bk, f"Small numerator degree k={k}")
        leading = pk.LC()*((-1)**bk)
        require(leading == (1 if k % 2 == 0 else (k+1)//2),
                f"Leading coefficient at infinity k={k}")
        # Clear denominators in the original unfactored identity D f = N.
        residual = sp.Poly(dx.nth(0), t)*pk-sp.Poly(nx.nth(k), t)*qpoly**bk
        for j in range(1, min(k, dx.degree())+1):
            residual += sp.Poly(dx.nth(j), t)*columns[k-j]*qpoly**(bk-(k-j)//2)
        require(residual.is_zero, f"Unfactored source recurrence failed k={k}")
        if k < len(direct):
            require(sp.cancel(direct[k]-pk.as_expr()/q**bk) == 0,
                    f"Direct rational extraction disagrees k={k}")
        if k <= 4:
            derivative = sp.diff(numerator/denominator, x, k).subs(x, 0)/sp.factorial(k)
            require(sp.cancel(derivative-pk.as_expr()/q**bk) == 0,
                    f"Direct derivative extraction disagrees k={k}")
        actual = (11*k)//2+2
        printed = (15*k)//2+4
        require((pk*qpoly**(k+1-bk)).degree() == actual,
                f"Printed denominator degree failed k={k}")
        require((pk*qpoly**(2*k+2-bk)).degree() == printed,
                f"Doubled denominator degree failed k={k}")
        records.append({"k": k, "printed_degree": printed,
                        "actual_degree_with_printed_denominator": actual,
                        "degree_with_doubled_exponent": printed,
                        "small_denominator_exponent": bk,
                        "small_numerator_degree": pk.degree(),
                        "leading_at_infinity": int(leading)})
    f2 = model.degree_two_series()
    require(sp.cancel(f2-columns[2].as_expr()/q) == 0, "Example 6.3 mismatch")
    h = t**2+2*t**3+2*t**4-t**6-t**7-t**8
    p2 = sp.Poly(sp.cancel(f2*q**3), t, domain=sp.ZZ)
    require(sp.cancel(f2-h/(1-t)) == 0, "Short degree-two certificate mismatch")
    require(p2.degree() == 13 and p2.LC() == -1, "Degree-two contradiction failed")
    return records, [int(p2.nth(j)) for j in range(14)]


def verify(max_n=20, max_k=40):
    require(max_n >= 1 and max_k >= 2, "Need max_n>=1 and max_k>=2")
    check_source_identities()
    graphs = check_graphs(max_n)
    symbolic, p2 = check_symbolic(max_k)
    return {
        "schema_version": 1,
        "source_doi": "10.1016/j.dam.2021.05.018",
        "interpretation": "fixed printed denominator; exact numerator degree",
        "scope": {"graphs_n": [1, max_n], "literal_cube_scan_n": [1, min(max_n, 12)],
                  "pairwise_adjacency_n": [1, min(max_n, 10)], "symbolic_k": [1, max_k],
                  "direct_rational_k": [1, min(max_k, 8)],
                  "direct_derivative_k": [1, min(max_k, 4)]},
        "degree_two_certificate": {"actual_degree": 13, "printed_degree": 19,
                                   "coefficients_ascending": p2},
        "source_identity_checks": "passed",
        "graph_checks": graphs,
        "symbolic_checks": symbolic,
        "limits": ["Finite computations do not prove the all-k result.",
                   "PROOF.md derives the all-k result from published Theorem 6.1.",
                   "Typographical intent and priority are not established.",
                   "No proof-assistant or independent specialist review is claimed."],
    }


def canonical_json(result):
    return json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False)+"\n"

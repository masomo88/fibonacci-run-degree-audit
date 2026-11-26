import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import sympy as sp

from fibonacci_audit import model
from fibonacci_audit.graphs import (degree_counts, is_vertex, literal_vertices,
                                    monoid_vertices, pairwise_degree_counts)
from fibonacci_audit.verification import (VerificationError, canonical_json,
                                         check_source_identities, require, verify)

ROOT = Path(__file__).resolve().parents[1]


class GraphTests(unittest.TestCase):
    def test_zero_dimension(self):
        self.assertEqual(monoid_vertices(0), {0})
        self.assertEqual(degree_counts({0}, 0), {0: 1})

    def test_trailing_zeros_are_part_of_the_definition(self):
        self.assertTrue(is_vertex(1, 1))
        self.assertTrue(is_vertex(int("110", 2), 3))
        self.assertFalse(is_vertex(int("111", 2), 3))

    def test_literal_and_monoid_generators(self):
        for n in range(13):
            with self.subTest(n=n):
                self.assertEqual(monoid_vertices(n), literal_vertices(n))

    def test_two_adjacency_algorithms(self):
        for n in range(11):
            with self.subTest(n=n):
                vertices = literal_vertices(n)
                self.assertEqual(degree_counts(vertices, n), pairwise_degree_counts(vertices))

    def test_known_small_degree_vectors(self):
        examples = [{1: 2}, {1: 2, 2: 1}, {1: 1, 2: 3, 3: 1},
                    {2: 5, 3: 2, 4: 1}, {2: 5, 3: 5, 4: 2, 5: 1}]
        for n, expected in enumerate(examples, 1):
            with self.subTest(n=n):
                self.assertEqual(dict(degree_counts(literal_vertices(n), n)), expected)

    def test_bad_dimensions_rejected(self):
        for value in [-1, 1.5]:
            with self.assertRaises(ValueError):
                monoid_vertices(value)


class FormulaTests(unittest.TestCase):
    def test_two_source_transcriptions_and_factorization(self):
        check_source_identities()

    def test_degree_two_certificate(self):
        t, q = model.t, model.q
        p2 = sp.Poly(sp.cancel(model.degree_two_series()*q**3), t)
        self.assertEqual(p2.degree(), 13)
        self.assertEqual(p2.LC(), -1)
        self.assertEqual(p2.nth(11), 0)
        self.assertEqual(p2.nth(12), -2)
        self.assertEqual((15*2+8)//2, 19)

    def test_fixed_denominator_cannot_be_rescued_by_cancelling(self):
        f2, t, q = model.degree_two_series(), model.t, model.q
        numerator, denominator = sp.cancel(f2).as_numer_denom()
        first = sp.cancel(f2*q**3)
        second = sp.cancel(numerator*q**3/denominator)
        self.assertEqual(sp.expand(first-second), 0)
        self.assertEqual(sp.degree(first, t), 13)

    def test_n_zero_inclusion_does_not_change_positive_k(self):
        n, d = model.source_fraction()
        self.assertEqual(sp.diff(1+n/d, model.x).subs(model.x, 0),
                         sp.diff(n/d, model.x).subs(model.x, 0))

    def test_missing_factorial_cannot_change_degree(self):
        p2 = sp.cancel(model.degree_two_series()*model.q**3)
        self.assertEqual(sp.degree(2*p2, model.t), 13)

    def test_reduced_denominator_need_not_equal_normalization(self):
        columns = model.normalized_columns(8)
        numerator, denominator = sp.cancel(columns[8].as_expr()/model.q**4).as_numer_denom()
        self.assertEqual(sp.degree(denominator, model.t), 7)
        self.assertEqual(sp.degree(numerator, model.t)-sp.degree(denominator, model.t), 28)

    def test_small_rational_coefficients_agree(self):
        direct = model.direct_columns(6)
        normalized = model.normalized_columns(6)
        for k in range(1, 7):
            with self.subTest(k=k):
                self.assertEqual(sp.cancel(direct[k]-normalized[k].as_expr()/model.q**(k//2)), 0)

    def test_mutated_denominator_is_detected_by_literal_graph(self):
        numerator, denominator = model.source_fraction()
        mutated_rows = model.rows_in_t(6, numerator, denominator+model.x*model.t**3)
        actual = degree_counts(literal_vertices(4), 4)
        predicted = {int(power[0]): int(coefficient)
                     for power, coefficient in mutated_rows[4].terms() if coefficient}
        self.assertNotEqual(dict(actual), predicted)

    def test_removed_numerator_term_is_detected_by_literal_graph(self):
        numerator, denominator = model.source_fraction()
        mutated_rows = model.rows_in_t(4, numerator-2*model.x*model.t, denominator)
        self.assertNotEqual(int(mutated_rows[1].eval(1)), len(literal_vertices(1)))

    def test_finite_verifier_has_explicit_scope(self):
        result = verify(max_n=8, max_k=8)
        self.assertEqual(result["scope"]["symbolic_k"], [1, 8])
        self.assertEqual(len(result["symbolic_checks"]), 8)
        self.assertEqual(len(result["graph_checks"]), 8)
        self.assertEqual(json.loads(canonical_json(result)), result)


class ExecutionTests(unittest.TestCase):
    def test_require_raises(self):
        with self.assertRaises(VerificationError):
            require(False, "intentional")

    def test_check_survives_optimized_python(self):
        code = "from fibonacci_audit.verification import require; require(False, 'intentional')"
        process = subprocess.run([sys.executable, "-O", "-c", code], cwd=ROOT,
                                 capture_output=True, text=True)
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("VerificationError", process.stderr)

    def test_cli_rejects_invalid_scope(self):
        process = subprocess.run([sys.executable, str(ROOT/"scripts/verify.py"),
                                  "--max-k", "1"], cwd=ROOT, capture_output=True, text=True)
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("FAIL:", process.stderr)

    def test_cli_rejects_tampered_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            evidence = Path(folder)/"wrong.json"
            evidence.write_text("{}\n", encoding="utf-8")
            process = subprocess.run([sys.executable, str(ROOT/"scripts/verify.py"),
                                      "--max-n", "1", "--max-k", "2", "--check", str(evidence)],
                                     cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(process.returncode, 0)
            self.assertIn("Evidence differs", process.stderr)


if __name__ == "__main__":
    unittest.main()

"""Published formulas and exact coefficient extraction.

The starting identity is Egecioglu--Irsic, Theorem 6.1 (2021),
doi:10.1016/j.dam.2021.05.018. This module does not prove that theorem.
"""

from functools import lru_cache
import sympy as sp

t, x, u, d = sp.symbols("t x u d")
q = 1 - t**2


def source_fraction():
    """Literal transcription of Theorem 6.1, before simplification."""
    numerator = x*t*(
        2 - (x-2)*t + (x-3)*t**2 - (x-2)**2*t**3
        - x*(x-1)*t**4 - 2*(x-1)*t**5
        - (x-1)*(2*x**2-x+1)*t**6 - 2*x*(x-1)**2*t**7
        - x*(x-1)**2*(x+1)*t**8 - x*(x-1)**3*t**9
        - x*(x-1)**3*t**10
    )
    denominator = (
        1 - x*t - 2*t**2 + x*t**3 + t**4 - x*(x-1)*t**5
        + x*(x-1)*(x+1)*t**7 + 2*x**2*(x-1)**2*t**9
        + x**2*(x-1)**3*t**11
    )
    return sp.expand(numerator), sp.expand(denominator)


def up_down_fraction():
    """Separately transcribed Theorem 5.1, for a specialization check."""
    numerator = (
        (d+u)*t - d*(u-2)*t**2 + (d**2-d-2*u)*t**3
        - (d-2)*d*(u-2)*t**4 - (d-1)*(u-d+d*u)*t**5
        - d*(d+u-2)*t**6 + d*(1-2*d+2*d**2+d*u-2*d**2*u)*t**7
        - 2*(d-1)*d**2*(u-1)*t**8
        - (d-1)*d**2*(d+1)*(u-1)*t**9
        - (d-1)**2*d**2*(u-1)*t**10
        - (d-1)**2*d**2*(u-1)*t**11
    )
    denominator = (
        1-u*t-2*t**2+(2*u-d)*t**3+t**4+(2*d-d**2-u)*t**5
        + d*(d*u-1)*t**7 + 2*(d-1)*d**2*(u-1)*t**9
        + (d-1)**2*d**2*(u-1)*t**11
    )
    return sp.expand(numerator), sp.expand(denominator)


def factored_coefficients():
    """Coefficient table used in PROOF.md, independently entered."""
    a = t**6-t**3-t**2-2*t+1
    b = 3*t**5+3*t**4+2*t**3-t**2-t-1
    c = t**2+t+1
    numerator = [
        sp.Integer(0), t*q**2*(t**2+2*t+2), -t**2*q*(t+1)*a,
        t**4*q*b, t**7*(3*t**2-2)*c, -t**9*c,
    ]
    denominator = [
        q**2, -t*q**2*(1+t**2), t**5*q*(t**4-t**2-1),
        t**7*q*(1-3*t**2), t**9*(2-3*t**2), t**11,
    ]
    return numerator, denominator


def rows_in_t(max_n, numerator=None, denominator=None):
    """Extract [t^n](N/D) in ZZ[x], using D(0,x)=1."""
    if numerator is None or denominator is None:
        numerator, denominator = source_fraction()
    nt, dt = sp.Poly(numerator, t), sp.Poly(denominator, t)
    if dt.nth(0) != 1:
        raise ValueError("The t-series denominator must have constant term one")
    rows = [sp.Poly(nt.nth(0), x, domain=sp.ZZ)]
    for n in range(1, max_n+1):
        value = sp.Poly(nt.nth(n), x, domain=sp.ZZ)
        for j in range(1, min(n, dt.degree())+1):
            value -= sp.Poly(dt.nth(j), x, domain=sp.ZZ)*rows[n-j]
        rows.append(value)
    return rows


@lru_cache(maxsize=8)
def normalized_columns(max_k):
    """Return P_k=(1-t^2)^floor(k/2) F_k as exact ZZ[t] polynomials.

    Implements the polynomial recurrence proved in PROOF.md. Formula tests
    compare this against the unfactored source and direct derivatives.
    """
    ns, ds = factored_coefficients()
    qpoly = sp.Poly(q, t, domain=sp.ZZ)
    ns_scaled = [sp.Poly(0, t, domain=sp.ZZ)]
    ds_scaled = [sp.Poly(1, t, domain=sp.ZZ)]
    for j in range(1, 6):
        power = 2-j//2
        ns_scaled.append(sp.Poly(sp.cancel(ns[j]/q**power), t, domain=sp.ZZ))
        ds_scaled.append(sp.Poly(sp.cancel(ds[j]/q**power), t, domain=sp.ZZ))
    columns = [sp.Poly(0, t, domain=sp.ZZ)]
    for k in range(1, max_k+1):
        value = ns_scaled[k] if k <= 5 else sp.Poly(0, t, domain=sp.ZZ)
        for j in range(1, min(k, 5)+1):
            exponent = k//2-(k-j)//2-j//2
            if exponent < 0:
                raise ArithmeticError("Negative normalization exponent")
            value -= ds_scaled[j]*columns[k-j]*qpoly**exponent
        columns.append(value)
    return tuple(columns)


def direct_columns(max_k):
    """Unfactored rational recurrence, for small independent cross-checks."""
    numerator, denominator = source_fraction()
    nx, dx = sp.Poly(numerator, x), sp.Poly(denominator, x)
    columns = [sp.cancel(nx.nth(0)/dx.nth(0))]
    for k in range(1, max_k+1):
        value = nx.nth(k)-sum(dx.nth(j)*columns[k-j]
                                for j in range(1, min(k, dx.degree())+1))
        columns.append(sp.cancel(value/dx.nth(0)))
    return columns


def degree_two_series():
    """Example 6.3, independently transcribed."""
    return t**2+3*t**3+5*t**4+5*t**5+4*t**6+3*t**7+2*t**8/(1-t)

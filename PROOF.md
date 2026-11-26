# Normalizations of fixed-degree Fibonacci-run generating functions

## 1. Scope and source dependency

The only substantive external mathematical input is Theorem 6.1 of
Eğecioğlu–Iršič [EI21](REFERENCES.md). We derive consequences of that published
identity; its combinatorial proof is cited rather than reproved here. Finite
graph enumeration gives an independent check of the identity only in the
range stated in the verification record.

For $n\ge1$, a vertex of $R_n$ is a binary word $w$ of length $n$ such that in
$w00$ every maximal run of ones is followed by a strictly longer run of zeros.
Edges join words differing in exactly one of the first $n$ positions. Define

$$g_n(x)=\sum_{v\in R_n}x^{\deg(v)},\qquad
F_k(t)=\sum_{n\ge1}[x^k]g_n(x)t^n.$$

All series manipulations take place in a formal power-series ring. In
particular $1-t^2$ is invertible in $\mathbb Z[[t]]$; no analytic convergence
assumption is used. Each fixed-$k$ series is subsequently identified with a
rational function of $t$.

We consider $k\ge1$. The convention $n\ge1$ excludes the singleton graph
$R_0$. There are no degree-zero vertices for positive $n$: a nonzero word can
have the first one of its first run changed to zero while preserving the run
constraint; the all-zero word has a neighbor for $n\ge1$. Consequently $F_0=0$,
also immediate from the source identity below.

## 2. Source identity and coefficient table

Put $q=1-t^2$. Theorem 6.1 states

$$f(t,x)=\sum_{n\ge1}g_n(x)t^n
=\frac{N(t,x)}{D(t,x)}.$$

Write $N=\sum_{j=0}^5N_jx^j$ and $D=\sum_{j=0}^5D_jx^j$. With

$$A=t^6-t^3-t^2-2t+1,\quad
B=3t^5+3t^4+2t^3-t^2-t-1,\quad C=t^2+t+1,$$

expansion and factorization give:

| $j$ | $N_j$ | $D_j$ |
|---:|---|---|
| 0 | $0$ | $q^2$ |
| 1 | $tq^2(t^2+2t+2)$ | $-tq^2(1+t^2)$ |
| 2 | $-t^2q(t+1)A$ | $t^5q(t^4-t^2-1)$ |
| 3 | $t^4qB$ | $t^7q(1-3t^2)$ |
| 4 | $t^7(3t^2-2)C$ | $t^9(2-3t^2)$ |
| 5 | $-t^9C$ | $t^{11}$ |

Set $N_k=0$ for $k>5$. The full, unfactored transcription is in
`fibonacci_audit/model.py`. The tests compare this table with that transcription
and with the separate specialization $u=d=x$ of published Theorem 5.1.

Because $D_0=q^2$ is invertible in $\mathbb Q(t)$, comparison of coefficients
of $x^k$ is valid in $\mathbb Q(t)[[x]]$ and gives a unique sequence:

$$F_0=0,\qquad
q^2F_k=N_k-\sum_{j=1}^{\min(5,k)}D_jF_{k-j}.\tag{1}$$

Its expansions in $t$ are the fixed-degree series defined above, by the
published identity and uniqueness of formal inverses.

## 3. A polynomial normalization for every positive index

**Lemma 1.** For every $k\ge0$, putting $b_k=\lfloor k/2\rfloor$, the rational
function $P_k=q^{b_k}F_k$ lies in $\mathbb Z[t]$.

**Proof.** For $1\le j\le5$, the table shows that both $N_j$ and $D_j$ are
divisible in $\mathbb Z[t]$ by $q^{2-\lfloor j/2\rfloor}$. The exponents are
respectively $2,1,1,0,0$ and hence nonnegative.

The initial term $P_0=0$ is a polynomial. Suppose the assertion holds for
all indices less than $k$. Multiply (1) by $q^{b_k-2}$. In each summand,
write $D_j=q^{2-\lfloor j/2\rfloor}\widehat D_j$ and
$F_{k-j}=q^{-b_{k-j}}P_{k-j}$. This gives

$$P_k=q^{b_k-2}N_k-
\sum_{j=1}^{\min(5,k)}
q^{b_k-b_{k-j}-\lfloor j/2\rfloor}\widehat D_jP_{k-j}.\tag{2}$$

Every exponent in the sum is nonnegative, because

$$\lfloor k/2\rfloor\ge
\lfloor(k-j)/2\rfloor+\lfloor j/2\rfloor.$$

For $1\le k\le5$, the first term in (2) is the polynomial
$N_k/q^{2-b_k}$ given by the same divisibility statement. For $k>5$ it is
zero. Thus the induction closes over $\mathbb Z[t]$. ∎

This lemma is an upper bound on denominator factors. It does not assert that
$q^{b_k}$ is the reduced denominator. Further factors can cancel.

## 4. Degree at infinity, including leading coefficients

For nonzero $R(t)\in\mathbb Q(t)$, let
$\delta(R)=\deg(\operatorname{num}R)-\deg(\operatorname{den}R)$ and let $L(R)$
be the ratio of leading coefficients. These are unchanged by cancellation.
Products add $\delta$ and multiply $L$. In a sum, terms of smaller $\delta$
cannot affect a nonzero leading coefficient at the greatest degree.

**Lemma 2.** For $m\ge1$ and $m\ge0$, respectively,

$$F_{2m}(t)\sim t^{7m},\qquad
F_{2m+1}(t)\sim(m+1)t^{7m+3}\quad(t\to\infty).\tag{3}$$

The asymptotic notation here denotes the leading term of a rational function
at infinity, not a statement about $n$ or convergence of the original series.

**Proof.** From (1),

$$F_1=t^3+2t^2+2t,$$

and direct extraction, equivalently the source's Example 6.3, gives

$$F_2=\frac{H(t)}{1-t},\qquad
H=t^2+2t^3+2t^4-t^6-t^7-t^8.$$

Thus $F_1\sim t^3$ and $F_2\sim t^7$, proving both bases.

The coefficient table gives

$$-D_1/q^2\sim t^3,\qquad -D_2/q^2\sim t^7.$$

For $j=3,4,5$, $\delta(D_j/q^2)=7$, while
$\delta(N_j/q^2)\le7$ whenever $N_j\ne0$. Consider the recurrence
$F_k=N_k/q^2-\sum_j(D_j/q^2)F_{k-j}$, omitting terms with $F_0=0$.

Assume the claimed leading terms for all smaller positive indices.

If $k=2m\ge4$, the term with $j=2$ has degree at infinity
$7+7(m-1)=7m$ and leading coefficient $1$. The term with $j=1$ has degree
$3+(7m-4)=7m-1$. Every term with $j\ge3$ has degree at most
$7+\lfloor7(k-3)/2\rfloor=7m-4$ when its remaining index is positive.
The inhomogeneous term has degree at most $7<7m$. The greatest-degree term
is therefore unique and cannot cancel. This proves the even step.

If $k=2m+1\ge3$, the terms with $j=1$ and $j=2$ both have degree $7m+3$.
Their leading coefficients are respectively $1$ and $m$, because
$F_{2m}\sim t^{7m}$ and $F_{2m-1}\sim m t^{7m-4}$. They sum to $m+1>0$.
Terms with $j\ge3$, when nonzero, have degree at most $7m$; the
inhomogeneous term has degree at most $7<7m+3$. Thus these two leading
terms do not cancel, proving the odd step. ∎

In particular, every $F_k$ with $k\ge1$ is nonzero and

$$\delta(F_k)=\lfloor7k/2\rfloor.\tag{4}$$

## 5. Exact degrees under the three normalizations

**Theorem.** For every $k\ge1$:

$$\begin{aligned}
\deg\big(q^{\lfloor k/2\rfloor}F_k\big)
&=\lfloor7k/2\rfloor+2\lfloor k/2\rfloor,\\
\deg\big(q^{k+1}F_k\big)&=\lfloor11k/2\rfloor+2,\\
\deg\big(q^{2k+2}F_k\big)&=\lfloor15k/2\rfloor+4.
\end{aligned}\tag{5}$$

All three expressions are polynomials with integer coefficients.

**Proof.** Lemma 1 establishes polynomiality of the first expression.
The other exponents are greater than or equal to $\lfloor k/2\rfloor$, so
they also give integer polynomials. Each is nonzero by Lemma 2.
Multiplication by $q^a$, whose degree is $2a$, adds $2a$ to the degree at
infinity. Apply (4) with $a=\lfloor k/2\rfloor$, $a=k+1$, and $a=2k+2$.
The degrees at infinity of the resulting polynomials are their ordinary
degrees. Simplifying the integer floors gives (5). ∎

The leading coefficient of $P_{2m}$ is $(-1)^m$, and that of $P_{2m+1}$ is
$(-1)^m(m+1)$. These follow from Lemma 2 and the leading coefficient $-1$
of $q$ and are checked independently in the finite computation.

## 6. Consequence for the literal printed statement

With denominator $q^{k+1}$ fixed, the numerator is uniquely $q^{k+1}F_k$.
Its degree in (5) is smaller than the degree printed in Conjecture 6.7 by
exactly $2k+2$. For instance,

$$q^3F_2=H(t)(1-t)^2(1+t)^3$$

has degree $8+2+3=13$, while the printed expression gives
$(15\cdot2+8)/2=19$. This is an exact mismatch in the literal exact-degree
assertion. It uses an example already present in the original paper.

Keeping the printed degrees while using denominator $q^{2k+2}$ gives a true
statement by (5). Keeping denominator $q^{k+1}$ while replacing its degrees
by $\lfloor11k/2\rfloor+2$ also gives a true statement. If the printed degrees
were meant only as upper bounds, the calculation would not refute that
weaker reading. The text does not say “at most”; nevertheless this alternative
and the two possible repairs should be considered before discussing intent.

These conclusions establish no priority, no author-confirmed erratum and no
new combinatorial counterexample to an intended structural conjecture.

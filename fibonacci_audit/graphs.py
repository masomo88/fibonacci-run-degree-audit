"""Graph enumerators independent of SymPy and the rational source formula."""

from collections import Counter
from math import comb


def _nonnegative(value):
    if not isinstance(value, int) or value < 0:
        raise ValueError("Expected a nonnegative integer")


def is_vertex(word, n):
    """Scan every maximal run in the literal string w00."""
    _nonnegative(n)
    if word < 0 or word >= 1 << n:
        return False
    bits = (format(word, f"0{n}b") if n else "") + "00"
    i = 0
    while i < len(bits):
        if bits[i] == "0":
            i += 1
            continue
        j = i
        while j < len(bits) and bits[j] == "1":
            j += 1
        end = j
        while end < len(bits) and bits[end] == "0":
            end += 1
        if end-j <= j-i:
            return False
        i = end
    return True


def literal_vertices(n):
    """Enumerate the full binary cube and apply the literal predicate."""
    _nonnegative(n)
    return {word for word in range(1 << n) if is_vertex(word, n)}


def monoid_vertices(n):
    """Generate unique concatenations of 0, 100, 11000, ... at length n+2."""
    _nonnegative(n)
    output = set()

    def visit(remaining, prefix):
        if remaining == 0:
            output.add(prefix >> 2)
            return
        visit(remaining-1, prefix << 1)
        for run in range(1, (remaining-1)//2+1):
            width = 2*run+1
            block = ((1 << run)-1) << (run+1)
            visit(remaining-width, (prefix << width) | block)

    visit(n+2, 0)
    return output


def degree_counts(vertices, n):
    return Counter(sum((word ^ (1 << bit)) in vertices for bit in range(n))
                   for word in vertices)


def pairwise_degree_counts(vertices):
    """Second adjacency algorithm, suitable for small graphs."""
    words = sorted(vertices)
    degrees = [0]*len(words)
    for i, left in enumerate(words):
        for j in range(i+1, len(words)):
            if (left ^ words[j]).bit_count() == 1:
                degrees[i] += 1
                degrees[j] += 1
    return Counter(degrees)


def known_vertex_count(n):
    return sum(comb(n-j+1, j) for j in range((n+1)//2+1))

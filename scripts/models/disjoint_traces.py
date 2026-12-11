"""Cross-check alternating-group traces on the cycles of disjoint-subset graphs."""

# --- Imports --- #
from collections import Counter, deque
from collections.abc import Iterator
from dataclasses import dataclass
from itertools import combinations, permutations
from math import factorial

# --- Configuration --- #
CASES = ((4, 1), (5, 2), (6, 2), (7, 3), (8, 3))
ROOTS = {4: 5, 5: 11, 7: 71}

# --- Types --- #
type Permutation = tuple[int, ...]
type Edge = tuple[int, int]
type Cycle = dict[Edge, int]


################################################################
@dataclass(frozen=True)
class Graph:
    """Store vertex masks in each part and an integral basis indexed by chords."""

    vertices: list[int]
    basis: dict[Edge, Cycle]


# --- Graph homology --- #


################################################################
def spanning_tree(edges: list[Edge], size: int) -> dict[int, tuple[int, Edge]]:
    """Record parent vertices and labeled edges of a breadth-first tree."""
    adjacency: list[list[tuple[int, Edge]]] = [[] for _ in range(2 * size)]
    for edge in edges:
        left, right = edge
        adjacency[left].append((size + right, edge))
        adjacency[size + right].append((left, edge))
    seen = {0}
    queue = deque([0])
    parent = {}
    while queue:
        vertex = queue.popleft()
        for other, edge in adjacency[vertex]:
            if other not in seen:
                queue.append(other)
                seen.add(other)
                parent[other] = vertex, edge
    if len(seen) != 2 * size:
        raise ArithmeticError("disconnected graph")
    return parent


################################################################
def cycle_basis(n: int, r: int) -> Graph:
    """Close each oriented chord with two paths to the tree root."""
    vertices = [sum(1 << x for x in row) for row in combinations(range(n), r)]
    size = len(vertices)
    edges = [
        (u, v)
        for u, first in enumerate(vertices)
        for v, second in enumerate(vertices)
        if not first & second
    ]
    parent = spanning_tree(edges, size)
    tree_edges = {edge for _, edge in parent.values()}
    basis = {}
    for chord in edges:
        if chord in tree_edges:
            continue
        cycle = {chord: 1}
        for vertex, direction in ((chord[1] + size, 1), (chord[0], -1)):
            while vertex:
                target, edge = parent[vertex]
                sign = 1 if vertex < size else -1
                cycle[edge] = cycle.get(edge, 0) + direction * sign
                vertex = target
        boundary = [0] * (2 * size)
        for (u, v), coefficient in cycle.items():
            boundary[u] -= coefficient
            boundary[v + size] += coefficient
        if any(boundary):
            raise ArithmeticError("nonzero boundary")
        basis[chord] = cycle
    return Graph(vertices, basis)


################################################################
def trace_on_cycles(graph: Graph, inverse: Permutation) -> int:
    """Read each diagonal entry at the inverse image of the corresponding chord."""
    positions = {mask: index for index, mask in enumerate(graph.vertices)}
    image = [
        positions[sum(1 << v for u, v in enumerate(inverse) if mask & (1 << u))]
        for mask in graph.vertices
    ]
    return sum(
        vector.get((image[u], image[v]), 0) for (u, v), vector in graph.basis.items()
    )


################################################################
def even_permutations(n: int) -> Iterator[Permutation]:
    """Filter by inversion parity independently of cycle type."""
    pairs = list(combinations(range(n), 2))
    for row in permutations(range(n)):
        if sum(row[i] > row[j] for i, j in pairs) % 2 == 0:
            yield row


# --- Independent trace calculation --- #


################################################################
def fixed_counts(permutation: Permutation, r: int) -> tuple[int, int]:
    """Count invariant vertices and ordered edges by assigning whole cycles."""
    unused = set(range(len(permutation)))
    polynomial = {(0, 0): 1}
    while unused:
        vertex = next(iter(unused))
        degree = 0
        while vertex in unused:
            unused.remove(vertex)
            degree += 1
            vertex = permutation[vertex]
        updated = polynomial.copy()
        for (a, b), multiplicity in polynomial.items():
            for pair in ((a + degree, b), (a, b + degree)):
                if max(pair) <= r:
                    updated[pair] = updated.get(pair, 0) + multiplicity
        polynomial = updated
    return polynomial.get((r, 0), 0), polynomial.get((r, r), 0)


################################################################
def compare(n: int, r: int) -> Counter[int]:
    """Require both traces to agree on every element, including the identity."""
    graph = cycle_basis(n, r)
    counts: Counter[int] = Counter()
    for permutation in even_permutations(n):
        inverse = tuple(permutation.index(i) for i in range(n))
        trace = trace_on_cycles(graph, inverse)
        vertices, edges = fixed_counts(permutation, r)
        if trace != 1 - 2 * vertices + edges:
            raise ArithmeticError(f"inconsistent character at {permutation}")
        if permutation == tuple(range(n)):
            if trace != len(graph.basis):
                raise ArithmeticError("wrong identity trace")
            if n in ROOTS and ROOTS[n] != trace:
                raise ArithmeticError("wrong degree")
        else:
            counts[trace] += 1
    if 2 * (counts.total() + 1) != factorial(n):
        raise ArithmeticError("missing even permutations")
    if all(abs(t) == 1 for t in counts) != (n in ROOTS):
        raise ArithmeticError("unexpected constant-modulus result")
    return counts


# --- Entry point --- #


################################################################
def main() -> None:
    """Check the three graph lifts and two nonsolution controls."""
    for n, r in CASES:
        counts = compare(n, r)
        print(n, r, len(cycle_basis(n, r).basis), sorted(counts.items()))


if __name__ == "__main__":
    main()

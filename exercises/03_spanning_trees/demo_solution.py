"""Unit 3: Spanning trees, Union-Find and Kruskal's algorithm - DEMO SOLUTION.

Kruskal's algorithm is *greedy*: it looks at the edges from light to heavy
and keeps an edge whenever it does not close a cycle. The cut property
guarantees that this simple rule produces a minimum
spanning tree.

The only difficult question is "would this edge close a cycle?", i.e. "are
both end vertices already in the same tree of the current forest?". The
Union-Find data structure answers it almost in constant time.

Runtime: sorting the edges costs O(|E| log |E|); the Union-Find operations
afterwards cost O(|E| * alpha(|V|)), which is practically linear. So the
sorting step dominates.
"""

import sys
from collections.abc import Iterable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # find ``lib``

from lib.generators import random_connected_graph, small_weighted_graph
from lib.graph import Edge, Graph
from lib.testing import count_components
from lib.union_find import UnionFind
from lib.visualization import show, snapshot


def kruskal(graph: Graph) -> list[Edge]:
    """Return a minimum spanning forest of an undirected weighted graph.

    Raises:
        ValueError: If the graph is directed.
    """
    if graph.directed:
        raise ValueError("kruskal() expects an undirected graph")

    # At the start every vertex is a tree of its own (the empty forest).
    components = UnionFind(graph.vertices())
    forest: list[Edge] = []

    # Greedy: lightest edges first. sorted() returns a new list, the graph
    # itself is not changed.
    for edge in sorted(graph.edges(), key=lambda e: e.weight):
        # union() succeeds exactly if u and v were in different trees. Then
        # the edge joins two trees and cannot close a cycle - keep it.
        # Otherwise u and v are already connected and the edge would close
        # a cycle (it is the heaviest edge on that cycle) - skip it.
        if components.union(edge.u, edge.v):
            forest.append(edge)
    return forest


def spanning_tree_weight(edges: Iterable[Edge]) -> float:
    """Return the total weight of the given edges (0 for no edges)."""
    return sum(edge.weight for edge in edges)


if __name__ == "__main__":
    uf = UnionFind(["Michel", "Ida", "Alfred", "Lina"])
    print("union(Michel, Ida):       ", uf.union("Michel", "Ida"))
    print("union(Ida, Michel):       ", uf.union("Ida", "Michel"))
    print("connected(Ida, Michel):   ", uf.connected("Ida", "Michel"))
    print("connected(Michel, Alfred):", uf.connected("Michel", "Alfred"))
    print()

    graph = small_weighted_graph()
    print("Kruskal on the Lönneberga graph:")
    tree = kruskal(graph)
    for edge in tree:
        print(f"  {edge.u} - {edge.v} ({edge.weight})")
    print("Total weight:", spanning_tree_weight(tree))
    print()

    graph.add_vertex("Vimmerby")  # an isolated vertex: now 2 components
    forest = kruskal(graph)
    print(
        f"With isolated Vimmerby: {len(forest)} edges, "
        f"{count_components(graph)} components (a spanning forest)"
    )

    # Pictures in the browser (no extra packages needed).
    lonneberga = small_weighted_graph()
    lonneberga_tree = kruskal(lonneberga)
    example = random_connected_graph(16, 12, seed=7, min_weight=1, max_weight=20)
    example_tree = kruskal(example)
    show(
        snapshot(
            lonneberga,
            f"Minimum spanning tree of the Lönneberga graph (weight {spanning_tree_weight(lonneberga_tree)})",
            highlight_edges=lonneberga_tree,
        ),
        snapshot(
            example,
            f"Minimum spanning tree of a random graph (weight {spanning_tree_weight(example_tree)})",
            highlight_edges=example_tree,
        ),
        title="Unit 3: results",
    )
    print("Step by step: python exercises/03_spanning_trees/demo_animation.py")

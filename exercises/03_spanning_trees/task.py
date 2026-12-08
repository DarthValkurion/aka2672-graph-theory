"""Unit 3 - Spanning trees and Kruskal's algorithm.

Follow the TODOs in each function. Replace each
``raise NotImplementedError(...)`` with your implementation.

Run the tests from the project root.

    python -m pytest exercises/03_spanning_trees
"""

import sys
from collections.abc import Iterable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # find ``lib``

from lib.generators import small_weighted_graph
from lib.graph import Edge, Graph
from lib.union_find import UnionFind


def kruskal(graph: Graph) -> list[Edge]:
    """Return a minimum spanning forest of an undirected weighted graph.

    For a connected graph this is a minimum spanning tree with
    ``|V| - 1`` edges; for a graph with ``c`` connected components it
    contains a minimum spanning tree of every component (``|V| - c``
    edges). The edges are ``Edge`` objects as returned by
    ``graph.edges()``; their order does not matter. Accept negative and
    fractional weights and leave the input graph unchanged. Use UnionFind
    for cycle checks. The provided UnionFind uses path compression and union
    by size. Aim for O(|V| + |E| log |E|) time.

    Raises:
        ValueError: If the graph is directed.
    """
    # TODO: Step 1 - raise ValueError for directed graphs.
    # TODO: Step 2 - create a UnionFind containing all vertices.
    # TODO: Step 3 - sort graph.edges() by weight (sorted(..., key=...)).
    # TODO: Step 4 - for every edge: if union(u, v) succeeds, keep the edge.
    raise NotImplementedError("TODO: kruskal")


def spanning_tree_weight(edges: Iterable[Edge]) -> float:
    """Return the total weight of the given edges (0 for no edges)."""
    # TODO: Add up edge.weight for all edges.
    raise NotImplementedError("TODO: spanning_tree_weight")


if __name__ == "__main__":
    uf = UnionFind(["Michel", "Ida", "Alfred", "Lina"])
    print("union(Michel, Ida):", uf.union("Michel", "Ida"))
    print("connected(Ida, Michel):", uf.connected("Ida", "Michel"))
    print("connected(Michel, Alfred):", uf.connected("Michel", "Alfred"))

    graph = small_weighted_graph()
    tree = kruskal(graph)
    for edge in tree:
        print(f"  {edge.u} - {edge.v} ({edge.weight})")
    print("Total weight:", spanning_tree_weight(tree))

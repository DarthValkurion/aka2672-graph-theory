"""Unit 3: Spanning trees, Union-Find and Kruskal's algorithm - STEP-BY-STEP ANIMATION.

The functions below are the algorithms of ``demo_solution.py`` with
additional calls of a :class:`~lib.trace.Trace`. Every ``trace.step(...)``
records one picture; the browser player then lets you step forwards and
backwards through the run or play it automatically.

Run it with ``python exercises/03_spanning_trees/demo_animation.py``.

How to animate your own algorithm: see docs/visualisierung.md.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # find ``lib``

from lib.generators import random_connected_graph, small_weighted_graph
from lib.graph import Graph, Vertex
from lib.trace import Trace
from lib.union_find import UnionFind
from lib.viewer import show

KRUSKAL_PSEUDOCODE = [
    "F = [];  every vertex is a set of its own",
    "for each edge (u, v) from light to heavy:",
    "    if find(u) == find(v):",
    "        skip (u, v): it would close a cycle",
    "    else:",
    "        union(u, v);  F.append((u, v))",
    "return F",
]


def _sets(components: UnionFind, vertices: list[Vertex]) -> list[set[Vertex]]:
    """Return the sets of the Union-Find partition, the largest set first."""
    groups: dict[Vertex, set[Vertex]] = {}
    for v in vertices:
        groups.setdefault(components.find(v), set()).add(v)
    return sorted(groups.values(), key=len, reverse=True)


def _show_partition(trace: Trace, components: UnionFind, vertices: list[Vertex]) -> None:
    """Colour every vertex of a set with >= 2 elements by its representative."""
    sets = _sets(components, vertices)
    for group in sets:
        representative = components.find(next(iter(group)))
        for v in group:
            trace.color(v, representative if len(group) > 1 else None)
    trace.variable("sets", sets)


def trace_kruskal(graph: Graph, **options: object) -> Trace:
    """Run Kruskal's algorithm and record every step.

    Flags: ``current`` = edge being examined, ``tree`` = accepted edge,
    ``rejected`` = edge that would close a cycle. Vertices of the same
    Union-Find set (with at least two elements) share a colour; the colour
    class is the representative ``find(v)``. ``options`` are passed to
    :class:`Trace` (e.g. ``layout``).
    """
    trace = Trace(
        graph,
        f"Kruskal ({graph.num_vertices()} vertices, {graph.num_edges()} edges)",
        description="Kruskal looks at the edges from light to heavy and keeps an edge "
        "whenever it joins two different components (Union-Find sets). An edge inside "
        "one component would close a cycle.",
        pseudocode=KRUSKAL_PSEUDOCODE,
        **options,  # type: ignore[arg-type]
    )
    vertices = graph.vertices()
    components = UnionFind(vertices)
    forest = []
    total: float = 0
    edges = sorted(graph.edges(), key=lambda e: e.weight)
    trace.variable("edges left", [f"{e.u}-{e.v} ({e.weight})" for e in edges])
    _show_partition(trace, components, vertices)
    trace.variable("total weight", total)
    trace.step(f"Start: {len(vertices)} single vertices, {len(edges)} edges sorted by weight.", line=1)

    for i, edge in enumerate(edges):
        u, v, weight = edge
        name = f"{u} - {v} ({weight})"
        trace.current_edge(u, v)
        trace.variable("edges left", [f"{e.u}-{e.v} ({e.weight})" for e in edges[i + 1 :]])
        roots = f"find({u}) = {components.find(u)}, find({v}) = {components.find(v)}"
        trace.step(f"Next lightest edge: {name}; {roots}.", line=3)
        if components.union(u, v):
            forest.append(edge)
            total += weight
            trace.flag_edge(u, v, "tree")
            _show_partition(trace, components, vertices)
            trace.variable("total weight", total)
            trace.step(f"Edge {name} joins two components: take it.", line=6)
        else:
            trace.flag_edge(u, v, "rejected")
            trace.step(f"{u} and {v} are in the same component: {name} closes a cycle, skip it.", line=4)
        trace.current_edge(None)

    kind = "spanning tree" if len(forest) == len(vertices) - 1 else "spanning forest"
    trace.step(f"Done: the green edges form a minimum {kind} ({len(forest)} edges, weight {total}).", line=7)
    return trace


def main() -> None:
    """Show all animations of this unit on one page."""
    lonneberga = small_weighted_graph()
    example = random_connected_graph(10, 8, seed=7, min_weight=1, max_weight=20)
    show(
        trace_kruskal(lonneberga),
        trace_kruskal(example),
        title="Unit 3: Spanning trees",
    )


if __name__ == "__main__":
    main()

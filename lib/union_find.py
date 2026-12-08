"""Disjoint sets for tracking connected components."""

from collections.abc import Iterable

from lib.graph import Vertex


class UnionFind:
    """A partition of elements into disjoint sets ("disjoint-set forest").

    Every set is stored as a small internal tree: ``parent[x]`` is the
    parent of ``x``, and the root of a tree (``parent[root] == root``) is the
    *representative* of its set.

    Two optimisations keep the internal trees flat:

    * **union by size** - the root of the smaller set is hung below the root
      of the larger set, so a tree with k elements has height <= log2(k);
    * **path compression** - after ``find(x)`` every element on the way from
      ``x`` to the root points directly to the root.
    """

    def __init__(self, elements: Iterable[Vertex] = ()) -> None:
        """Create one singleton set ``{x}`` for every ``x`` in ``elements``."""
        self.parent: dict[Vertex, Vertex] = {}
        # size[root] = number of elements in the set of root. Only the
        # entries of roots are meaningful.
        self.size: dict[Vertex, int] = {}
        for x in elements:
            self.add(x)

    def add(self, x: Vertex) -> None:
        """Add ``x`` as a new singleton set (no-op if ``x`` is present)."""
        if x not in self.parent:
            self.parent[x] = x  # x is a root: the only element of its set
            self.size[x] = 1

    def find(self, x: Vertex) -> Vertex:
        """Return the representative (root) of the set containing ``x``.

        Raises:
            KeyError: If ``x`` was never added.
        """
        if x not in self.parent:
            raise KeyError(f"{x!r} is not an element of this UnionFind")

        # 1st pass: walk up to the root.
        root = x
        while self.parent[root] != root:
            root = self.parent[root]

        # 2nd pass (path compression): let every element on the way point
        # directly to the root. The result does not change, but the next
        # find() for these elements needs only one step.
        while self.parent[x] != root:
            next_x = self.parent[x]
            self.parent[x] = root
            x = next_x
        return root

    def union(self, x: Vertex, y: Vertex) -> bool:
        """Merge the sets containing ``x`` and ``y``.

        Returns:
            ``True`` if two different sets were merged, ``False`` if they
            were already the same set.

        Raises:
            KeyError: If ``x`` or ``y`` was never added.
        """
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False  # same set already - for Kruskal: a cycle!

        # Union by size: the smaller tree goes below the larger one. Only
        # the elements of the smaller set get one step deeper, and their set
        # at least doubles in size - so no element can get deeper than
        # log2(n) steps.
        if self.size[root_x] < self.size[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x  # important: re-hang the ROOT, not y
        self.size[root_x] += self.size[root_y]
        return True

    def connected(self, x: Vertex, y: Vertex) -> bool:
        """Return ``True`` if ``x`` and ``y`` are in the same set.

        Raises:
            KeyError: If ``x`` or ``y`` was never added.
        """
        return self.find(x) == self.find(y)

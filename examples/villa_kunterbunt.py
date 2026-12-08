"""Example: modelling a colouring problem at Villa Kunterbunt.

This example models the rooms as a graph and checks a hand-made colouring
with ``lib.testing``. Computing colourings is the topic of unit 6.

Run from the project root::

    python examples/villa_kunterbunt.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find ``lib``

from lib.graph import Graph
from lib.testing import assert_valid_coloring
from lib.visualization import print_graph, show, snapshot, to_dot

# Rooms of the villa. Two rooms are adjacent if they share a wall;
# adjacent rooms must be painted in different colours.
WALLS = [
    ("Küche", "Veranda"),
    ("Küche", "Wohnzimmer"),
    ("Küche", "Speisekammer"),
    ("Wohnzimmer", "Veranda"),
    ("Wohnzimmer", "Pippis Zimmer"),
    ("Wohnzimmer", "Treppe"),
    ("Pippis Zimmer", "Treppe"),
    ("Treppe", "Dachboden"),
    ("Speisekammer", "Wohnzimmer"),
]


def main() -> None:
    rooms = Graph.from_edges(WALLS)
    print("--- Rooms and walls ---")
    print_graph(rooms)

    # A colouring chosen by hand; colours are numbered 0, 1, 2, ...
    coloring = {
        "Küche": 0,
        "Wohnzimmer": 1,
        "Veranda": 2,
        "Speisekammer": 2,
        "Pippis Zimmer": 0,
        "Treppe": 2,
        "Dachboden": 0,
    }
    assert_valid_coloring(rooms, coloring)  # raises AssertionError if invalid
    print(f"\nThe hand-made colouring with {len(set(coloring.values()))} colours is valid.")
    print("Why are fewer than 3 colours impossible? (Hint: Küche, Wohnzimmer, Veranda)")

    try:
        assert_valid_coloring(rooms, {**coloring, "Treppe": 1})
    except AssertionError as error:
        print("A broken colouring is detected:", error)

    print("\n--- DOT export with colours ---")
    print(to_dot(rooms, name="Villa Kunterbunt", vertex_colors=coloring))

    show(
        snapshot(rooms, "Rooms and paint colours", vertex_colors=coloring),
        title="Villa Kunterbunt",
    )


if __name__ == "__main__":
    main()

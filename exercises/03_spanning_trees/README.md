# Einheit 3 - Spannbäume und Kruskal

Die Programmieraufträge stehen direkt in [`task.py`](task.py).

## Auftrag

1. Führe Kruskal für den Lönneberga-Graphen aus `small_weighted_graph()` auf Papier aus. Notiere für jede Kante die Entscheidung und berechne das Gesamtgewicht.
2. Implementiere `kruskal` mit der bereitgestellten Klasse [`UnionFind`](../../lib/union_find.py). Initialisiere sie mit allen Knoten. `union(u, v)` gibt genau dann `True` zurück, wenn die Kante zwei verschiedene Komponenten verbindet. Summiere die Kantengewichte mit `spanning_tree_weight`.
3. Vergleiche die Ausgabe von `task.py` mit deiner Rechnung. Füge dann den isolierten Knoten „Vimmerby“ hinzu und erkläre, wie sich das Ergebnis verändert.

## Optional

- Konstruiere einen Graphen mit gleich schweren Kanten und mehreren minimalen Spannbäumen. Begründe, warum der minimale Spannbaum des Lönneberga-Graphen eindeutig ist.
- Bestimme mit deiner vorhandenen Kruskal-Funktion einen Spannbaum mit größtem Gesamtgewicht.
- Zeige, dass jeder zusammenhängende Graph mit $n$ Knoten und $n-1$ Kanten ein Baum ist.

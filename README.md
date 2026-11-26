# Data Structures in Python: Tries, Segment Trees, DSU & LRU Cache

> Clean, typed Python 3.12+ implementations and complexity breakdowns of core hierarchical and associative data structures used in search engines, databases, and distributed caches.

[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/unittest-passing-22c55e)](https://docs.python.org/3/library/unittest.html)

## Complexity Cheat Sheet

| Data Structure | Primary Operations | Time Complexity | Space | Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **LRU Cache** (`Doubly Linked List + HashMap`) | `get`, `put` | $O(1)$ | $O(C)$ | API response & embedding caching |
| **Trie** (`Prefix Tree`) | `insert`, `search`, `starts_with` | $O(L)$ | $O(\Sigma \cdot N)$ | Autocomplete, IP/route matching |
| **Segment Tree** | `build`, `update`, `range_sum` | $O(N)$ build / $O(\log N)$ query | $O(4N)$ | Time-series range aggregations |
| **Disjoint Set Union (DSU)** | `find`, `union` (path compression + rank) | $O(\alpha(N)) \approx O(1)$ | $O(N)$ | Connected components, Kruskal's MST |

## Architecture: How LRU Cache Achieves $O(1)$

```mermaid
flowchart LR
    H["Hash Map (key -> Node*)"] -->|"O(1) Lookup"| N["Doubly Linked List Node"]
    HEAD["Dummy Head (MRU)"] <--> N <--> TAIL["Dummy Tail (LRU)"]
```

- **Why HashMap alone isn't enough:** A HashMap gives $O(1)$ lookup, but cannot track recency order for eviction.
- **Why Doubly Linked List alone isn't enough:** A list tracks order, but finding a node takes $O(N)$.
- **Combined:** HashMap stores pointers directly to list nodes, allowing $O(1)$ promotion to head and $O(1)$ tail eviction.

## Run Tests

```bash
python3 -m unittest discover -s tests -v
```

# Grokking Algorithms - Russian Translation

This repository contains Python implementations of algorithms from the book **"Grokking Algorithms"** with comments translated to Russian for easier learning by Russian-speaking students.

## Source

Original algorithms are taken from the official book repository: https://github.com/egonSchiele/grokking_algorithms

All code comments have been translated from English to Russian for better understanding.

## Repository Structure

- `binary_search/` — Binary search (iterative and recursive + tests)
- `selection_sort/` — Selection sort
- `recursion/` — Recursion examples (countdown, factorial, finding max, etc.)
- `quicksort/` — Quick sort and auxiliary recursive functions
- `hash_tables/` — Hash table examples
- `breadth_first_search/` — Breadth-first search (BFS)
- `trees/` — Tree traversal (DFS filesystem example)
- `dijkstras_algorithm/` — Dijkstra's algorithm
- `greedy_algorithms/` — Greedy algorithms (set covering problem)
- `dynamic_programming/` — Dynamic programming (LCS, longest common substring)

## How to Run

### Requirements
- Python 3.6+

### Running Individual Algorithms

```bash
# Quick sort
python quicksort/05_quicksort.py

# Binary search
python binary_search/binary_search.py

# Dijkstra's algorithm
python dijkstras_algorithm/01_dijkstras_algorithm.py

# Breadth-first search
python breadth_first_search/01_breadth-first_search.py

# Recursion examples
python recursion/03_factorial.py
python recursion/01_countdown.py
```

### Running Tests

```bash
# Tests for binary search
python -m unittest binary_search.test_binary_search

# Or run with verbose output
python -m unittest binary_search.test_binary_search -v
```

## Recommended Learning Order

1. **binary_search** — search fundamentals and algorithm analysis
2. **selection_sort** — simple sorting to understand principles
3. **recursion** — recursive thinking (start with countdown and factorial)
4. **quicksort** — advanced sorting using recursion
5. **hash_tables** — data structures for fast access
6. **breadth_first_search** — graph traversal
7. **trees** — recursive traversal of data structures
8. **dijkstras_algorithm** — weighted graph algorithms
9. **greedy_algorithms** — greedy algorithms
10. **dynamic_programming** — dynamic programming

## Learning Tips

- Run code with different input data
- Add `print()` statements to trace execution
- Rewrite algorithms from scratch to reinforce learning
- Analyze time and space complexity
- Compare with naive implementations

## License

Source code is taken from the public repository for the book "Grokking Algorithms". Comment translations are made for educational purposes.
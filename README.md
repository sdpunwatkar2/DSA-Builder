DSA Code Generator
==================
A local, offline project that generates complete code templates for common Data Structures & Algorithms
when you ask for them.

How it works
-----------
- The project contains templates for many algorithms in multiple languages (Python, C++, Java).
- Run the generator and ask for an algorithm name and target language. The tool will write a ready-to-run file.

Usage
-----
# Interactive
python generator.py

# CLI
python generator.py --algo "binary_search" --lang python --out "output.py"

Available algorithms (example)
- binary_search
- quicksort
- mergesort
- bfs
- dfs
- dijkstra
- linked_list
- stack
- queue
- heap_sort
- trie
- segment_tree

Add your own templates under templates/<algo>/<lang>.txt

License
-------
MIT

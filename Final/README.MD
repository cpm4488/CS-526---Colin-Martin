CS526 Final Exam - Colin Martin

Problem 1 (The Longest Ski Run) --------------------------------------------

--Introduction:
We're looking for the longest ski path down the mountain, where every cell you move to has to be strictly lower than the one you're on. Diagonals count, so each cell has up to 8 neighbors. The number printed is the cells on the path minus one (basically the number of moves).

--Algorithm:
Core Idea- Make the mountain a graph and run DP over it, lowest cells first.

How the mountain becomes a graph: every cell is a node. Draw an arrow from a cell to any neighbor that's strictly lower. Arrows only ever point downhill, so there's no way to loop back to where you started. Longest path in a general graph is a nightmare, but in a directed graph, the best run from a cell is just 1+ the best run out of its lower neighbors.

The DP (same setup as the Morse code lecture): steps[c] is the number of steps in the longest run starting at cell c. It's 1 + the biggest steps[] among c's strictly lower neighbors, or 0 if c has no lower neighbor (it's the bottom of a run). The answer is the biggest value in steps[].

What order the cells get processed in: sorted by altitude, low to high. That works as a topological order. If you can ski from A to B then B is lower, so B shows up earlier in the list and steps[B] is already done by the time A looks at it. Ties don't matter since two cells at the same height can't ski to each other anyway. Each cell gets looked at once.

Core Functions-
read_mountain(source):
Reads m and n, then puts the grid into one flat list (this is the linear representation). Cell (row, col) lives at row * width + col with width = n + 2. The +2 is for a ring of BORDER cells (2^32, taller than any 32-bit altitude can be) around the outside.

neighbor_offsets(width):
Since it's a flat list, the 8 neighbors always remain the same distance from a cell. This function lists all of the neighboring positions of a cell (0 or 1 rows and 0 or 1 columns away in any direction, but at least 1 row or 1 column away).

cells_low_to_high(m, n, heights):
List of all the real cells (border left out), sorted by altitude low to high.

longest_run(m, n, heights):
Heart of the algorithm. Walks the sorted list, checks all 8 neighbors of each cell, and sets steps[c] = 1 + the best steps[] among the strictly lower ones (0 if there aren't any). Keeps a running max and returns it at the end.

General Flow-
solve() calls read_mountain(), then longest_run(), then prints the result.

--Interesting Facts:
- The border ring means there's no "am I off the edge?" check anywhere. A border cell is never lower than a real one so it just never gets picked.
- A memoized DFS was clearly the route to go with this, python's recursion limit could have been hit with some of the larger sample inputs.
- Kahn's algorithm from the graphs lecture would also work (in-degree = number of strictly lower neighbors), but sorting by height already hands you a topological order, so I just sorted.
- It has to be strictly lower. Equal heights aren't downhill, so a flat area doesn't add anything to a run.

--How to run (command prompt):
1) cd C:\Users\... <- this should point to where you saved the files
2) python3 Problem1_Ski.py ski_input1.txt (For input files 2 - 8, change the file name accordingly)

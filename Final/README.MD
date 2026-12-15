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
- The border ring puts an extra pair of rows/columns of dummy cells around the grid. This is set and used to block the edges of the grid and to keep everything confined by using a height larger than the known maximum possible height (greater than a 32 bit int). Since a border cell is never lower than a real one, it just never gets picked.
- A memoized DFS was clearly the route to go with this, python's recursion limit could have been hit with some of the larger sample inputs.
- Kahn's algorithm from the graphs lecture would also work (in-degree = number of strictly lower neighbors), but sorting by height already hands you a topological order, so I just sorted.
- It has to be strictly lower. Equal heights aren't downhill, so a flat area doesn't add anything to a run.

--How to run (command prompt):
1) cd C:\Users\... <- this should point to where you saved the files
2) python3 Problem1_Ski.py < ski_input1.txt (For input files 2 - 8, change the file name accordingly)

Problem 2 (Flood) --------------------------------------------

--Introduction:
Open cracks grow by 1 each time unit, I can fix one crack per time unit, and the ground drains a fixed amount each time unit. The program prints "SAFE" and the peak water level, or "FLOOD", the time unit, and the water level when it happened.

--Algorithm:
Core Idea- Each time unit, fix the biggest open crack.

The heart is the loop in simulate(). For each time unit t:
1) Push every crack that appears at time t onto a max-heap.
2) Pop the biggest crack and fix it.
3) water = max(0, water + total size of open cracks - drain). If water >= threshold it's a FLOOD, otherwise update the peak.
4) Move to t + 1.

Why I chose a biggest first approach: every open crack grows at the same rate, so a bigger crack stays bigger. If a plan fixes a smaller crack A before a bigger crack B, swapping them leaves the smaller crack open in between, so the water is never higher at any time unit. That makes biggest-first the lowest water at every step: lowest peak if safe, latest possible flood if not.

Time optimizations (what makes the loop fast on the 1,000,000 crack files):
1) Key that never changes: a crack that appears at time a with size s has size s + (t - a) at time t. I store key = s - a, so its size is just key + t. Step 4's growth happens on its own when t goes up, and the biggest key is always the biggest crack, so nothing in the heap ever needs updating.
2) Running total: key_total (sum of the open keys) and open_count give the total open size in step 3 as key_total + open_count * t, with no loop over the heap.
3) Skipping quiet time: when nothing is open, jump straight to the next crack's time and drain all that water at once. Every time unit that's actually simulated fixes a crack, so there are at most n of them.
4) Stopping early at the first flood or once the last crack is fixed, and reading the whole input in one call.

Core Functions-
simulate(): heart of the algorithm, the loop above.
crack_key(time, size): returns size - time.
read_input(source): reads the whole input in one call.
MaxHeap: List-based max-heap (adapted from HW6), with push() and pop() in O(log n).

--Interesting Facts:
- Though the disuse of heapq wasn't stated in the instructions, I still decided to write my own max-heap. I figured the disuse of it would was implied because other homeworks didn't allow for it.
- Python ints don't overflow, so nothing special is needed even when the water numbers get huge.

--How to run (command prompt):
1) cd C:\Users\... <- this should point to where you saved the files
2) python3 Problem2_Flood.py < flood_1.txt (For input files 2 - 12, change the file name accordingly)

Problem 3 (Paving the Park Trails with Kruskal's Algorithm) --------------------------------------------

--Introduction:
Using Kruskal's algorithm, find the cheapest set of trails that connects every site in the park (a minimum spanning tree). Output is "Trails to pave:" with each trail in the order Kruskal's accepted it, then "Total cost: ...". If there's no way to connect every site it prints "Cannot connect all sites".

--Algorithm:
Core Idea- Go cheapest to most expensive, and pave a trail only if it connects two groups that aren't connected yet. Stop when sites - 1 trails are paved (a spanning tree on n sites has exactly n - 1 edges).

Union-find:
- Two dictionaries keyed by site name: parent and sz. Each site starts as its own group, so parent[site] = site and sz[site] = 1.
- find() follows the parent links up to the leader (the site whose parent is itself), then points every site it passed straight at the leader (path compression), so the next find() on them is one hop.
- union() finds both leaders. If they're different, the smaller group's leader goes under the bigger group's leader (union by size), which keeps the chains short.

--How it detects a cycle:
Before paving a trail, union() checks whether both ends already have the same leader. If they do, the two sites are already connected through other paved trails, so adding this one would close a loop. union() returns False and the trail is skipped. This also covers self-loops (same site on both ends) and duplicate trails (once the cheapest copy is paved, the rest are cycles), so neither needed special code.

--Heart of the algorithm (main):
1) Read the site names and trails. Any site that only appears in a trail still gets added.
2) Sort the trails by cost with sort() and get_cost(). The sort is stable, so equal-cost trails stay in input order.
3) Go through the trails in order and call union() on each one. If it returns True, pave the trail and add its cost to the total.
4) Stop as soon as sites - 1 trails are paved. This is the time optimization, since the more expensive end of the list usually never gets touched.
5) If it runs out of trails before that, print "Cannot connect all sites". Otherwise print the trails and the total.

Core Functions-
find(parent, x): returns the leader of x's group, with path compression.
union(parent, sz, a, b): joins the groups of a and b by size. Returns False if they were already in the same group.
get_cost(trail): returns a trail's cost, used as the sort key.
main(): the heart of the algorithm, described above.

--Interesting Facts:
- Ties can change which trails get picked but never the total cost.
- One site means no trails needed, so the total is 0.

--How to run (command prompt):
1) cd C:\Users\... <- this should point to where you saved the files
2) python3 Problem3_Kruskal.py < park_input1.txt (For input files 2 - 8, change the file name accordingly)


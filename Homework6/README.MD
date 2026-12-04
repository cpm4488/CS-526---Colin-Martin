Problem 1 (Merged Logs) --------------------------------------------

--Introduction:
Merge k registers' sales logs into one log sorted by time. Each input line is one register's sorted list of sale times (registers numbered from 1, logs can be empty). The output is the number of registers, the total sales, and the merged log as (time, register) pairs, with ties going to the lower numbered register.

--Algorithm (k-way merge with a min priority queue):
Core Idea- Each register's log is already sorted, so the earliest sale left overall must be at the front of one of the registers. Only the front sale of each register ever needs to be compared, so nothing has to be sorted.

1) Push the first sale of every non-empty register into the priority queue.
2) Pop the smallest entry and add it to the merged log.
3) Push the next sale from that same register, if it has one.
4) Repeat 2 and 3 until the queue is empty.

The queue always holds exactly one sale from each register that still has sales, its earliest remaining one, so the smallest entry is always the next sale overall. A sale is only pushed right after one from the same register is popped, so the queue never holds more than k entries.

Each entry is a tuple of (time, register, position). Python compares tuples item by item, so ties on time go to the lower register automatically. The position tells the program which sale in that register comes next.

--Supporting code:
- PriorityQueue: my own min-heap stored in a list (smallest at index 0). push() adds to the end and moves the entry up, pop() takes the top, moves the last entry there, and move_down() fixes the order.
- read_input(): turns each input line into a list of sale times with json.loads().
- initiate_queue(): step 1.
- merge(): steps 2 to 4.
- solve(): reads the input, runs merge(), and prints the results.

--Interesting Facts:
- The queue never holds more than the number of registers that aren't empty. It's at its largest right after the first sale from each register is added, and after that every push comes right after a pop from the same register, so it can only stay the same size or get smaller. In merge_input9.txt (50 registers, 20,737 sales) the queue never held more than 50 entries.
- I used the json library to read each line because each register's log is already written as a list (ex: [3, 9, 14]), so json.loads() turns it straight into a python list. This also handles empty logs ([]) without having to special case them. json is only used to read the input; all of the ordering is done by my own priority queue.
- merge_input5.txt has every sale at time 7, so the order of the whole merged log comes down to the tie rule, the register number.
- While testing, my first version printed the sales in the wrong order. The bug was a typo in swap() that set the same index twice, so the entries never actually moved. It didn't cause an error, which is why comparing my output against the expected output files was important.

--How to run (command prompt):
1) cd C:\Users\... <- this should point to where you saved the files
2) python3 Problem1_MergedLogs.py < merge_input1.txt (For input files 2, 3, 5, 6, 7, 8, & 9, change the file name accordingly)

Problem 2 (Heap) --------------------------------------------
 
--Introduction:
Build a binary min-heap out of linked nodes (no list or array), where each node holds a value and references to its left child, right child, and parent. The heap supports insert, peek, extract_min, delete, build, heap_sort, is_empty, len, and print_heap. The program reads a list of values, inserts them one at a time, and prints the tree after each insert.
 
--Algorithm (linked binary min-heap):

Core Idea- The heap has to follow two rules at all times: heap order (every node's value is <= its children's values, so the smallest value is the root) and complete shape (every level is full except the last, which fills from the left). Only two functions change the shape, add_to_end() and remove_last(), and they only ever add or remove at the last position, so the tree always stays complete. After the shape changes, move_up() or move_down() fixes the order.
 
Core Functions-
find_node(position): Positions are numbered from 1 (the root) level by level, left to right, so the next free spot is always position size +1 and the last node is position size. To reach a position it keeps taking position % 2 and position // 2 until it reaches the root, which gives the binary digits of the position after the leading 1 (0 = left, 1 = right), then walks down from the root following them backwards.
add_to_end(value): Makes a new node at position size +1. Its parent is at position // 2, and it's the left child if the position is even or the right child if it's odd.
remove_last(): Removes the node at position size and returns its value.
move_up(node): Swaps the value with its parent's value while it is strictly smaller than its parent.
move_down(node): Swaps the value with its smaller child's value until neither child is smaller.
swap(a, b): Swaps the values of two nodes, not the nodes, so the parent, left, and right links never have to be changed.
 
General Flow-
solve() reads the list with json.loads(), inserts the values one at a time, and calls print_heap() after each insert. print_heap() draws each level at set columns: the bottom level is 4 columns apart, each parent is halfway between its two children, and the / or \ goes halfway between a child and its parent.
 
--Interesting Facts:
- build() and inserting one at a time usually make different trees, and both are valid. build() fixes each parent from the bottom up, so most nodes only move down a level or two instead of climbing to the root like they can in insert(). The trees differ because the heap rule only compares parents with their children, not left with right.

- delete() needs move_up() too, because the last node's value was only compared with its own branch. If it fills a hole in another branch, it can be smaller than its new parent. For example, if 1 has children 50 and 2, and 3 is the last node (under 2), deleting a child of 50 puts 3 under 50, so it has to move up.
 
--How to run (command prompt):
1) cd C:\Users\... <- this should point to where you saved the files
2) python3 Problem2_Heap.py < heap_input1.txt (For input files 2 through 10, change the file name accordingly)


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

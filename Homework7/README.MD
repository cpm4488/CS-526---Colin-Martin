CS526 Homework 7 - Colin Martin

Problem 1 (Merge Sort, Quick Sort, Insertion Sort) --------------------------------------------

Each program reads one integer per line from the file named after the script, prints the values in the order they are in the file, then prints them sorted. I made three input files: sort_small.txt (15 values), sort_medium.txt (50 values), and sort_large.txt (500 values). All three have negative and repeated values.

Merge Sort:
merge_sort() splits the list in half and calls itself on each half until the pieces have 0 or 1 values, which are already sorted. Then merge() puts two sorted halves back together. It looks at the front value of each half, takes the smaller one, and moves forward in that half. When one half runs out, whatever is left in the other half is already in order, so it just gets added to the end. On a tie it takes from the left half, so equal values stay in their original order.

Quick Sort:
I made the pivot rule on the middle element. I decided to use the middle because the last element is a bad pivot for a list that's already sorted. One side ends up empty every time and which would make it run with the least optimal efficiency o(n^2).
quick_sort() takes the middle value as the pivot and goes through the list once, putting each value into one of three lists: smaller than the pivot, equal to it, or bigger. The equal values are already where they belong, so it only calls itself on the smaller and bigger lists and returns smaller + equal + bigger. This builds new lists instead of partitioning in place like the lecture version, so it uses extra memory, but it's easier to follow and it handles repeated values well.

Insertion Sort:
insertion_sort() treats the front of the list as the sorted part, which starts as just the first value. Each value after that is the key. Every value in the sorted part that is bigger than the key shifts one spot to the right, and when it reaches a value that is smaller or equal (or the front of the list), the key goes into the open spot. After the last key is placed, the whole list is sorted.

How to Run:
python3 Problem1_Merge.py sort_small.txt
python3 Problem1_Merge.py sort_medium.txt
python3 Problem1_Merge.py sort_large.txt
python3 Problem1_Quick.py sort_small.txt
python3 Problem1_Quick.py sort_medium.txt
python3 Problem1_Quick.py sort_large.txt
python3 Problem1_Insertion.py sort_small.txt
python3 Problem1_Insertion.py sort_medium.txt
python3 Problem1_Insertion.py sort_large.txt


Problem 2 (Radix Sort) --------------------------------------------

The program reads one non-negative integer per line, prints the values in file order, then prints them sorted with LSD (least significant digit) radix sort. My input files are radix_small.txt (15 values), radix_medium.txt (50 values), and radix_large.txt (500 values). All three have repeated values and values with different numbers of digits (radix_small.txt has 7, 42, and 9001).

Base: 10, so there are 10 buckets, one for each digit 0-9.

Algorithm:
find_max() finds the biggest value, and the number of digits in it is the number of passes. Each pass looks at one digit, starting with the ones digit, then the tens, then the hundreds, and so on. The digit for a pass is (value // place) % 10, where place is 1, 10, 100... A number with fewer digits just gets a 0 for the missing places, so 7 is treated like 0007 when it's next to 9001.
bucket_pass() does one pass. It makes 10 empty buckets, adds each value to the end of the bucket for its digit in the order the values come in, then joins the buckets back together from 0 to 9. After the pass on the leftmost digit of the biggest value, the list is sorted.

Why each pass has to be stable:
A pass only looks at one digit, so two values with the same digit are tied. The earlier passes already put those two in the right order based on their lower digits, and a stable pass keeps that order. For example, 42 and 45 both have a 4 in the tens place. The ones pass puts 42 before 45, and the tens pass keeps it that way because 42 goes into bucket 4 first. If a pass could swap tied values, it would undo the work of the earlier passes. Always adding to the end of a bucket is what keeps each pass stable.

How to Run:
python3 Problem2_Radix.py radix_small.txt
python3 Problem2_Radix.py radix_medium.txt
python3 Problem2_Radix.py radix_large.txt


Problem 3 (Stable Matching) --------------------------------------------

The program reads the file named after the script, prints the input, checks that the input is valid, then runs Gale-Shapley with the men proposing. It prints one "man woman" line per couple in the order the women appear in the file. If the file is invalid it prints what's wrong and stops.

Data Structures:
- Men's preferences: a dictionary from each man's name to his list of women, best first. A second dictionary, next_choice, holds the index of the next woman he'll propose to. It only goes up, so he never proposes to the same woman twice.
- Women's rankings: a dictionary of dictionaries where rank[woman][man] is where that man is on her list (0 is her favorite). I build it once before the loop so comparing two men is one lookup instead of searching through her list.
- Current matches: a dictionary, partner, from each woman to the man she's matched with right now. If she isn't in it yet, she's unmatched.
- Unmatched men: a list used as a stack. A man is popped off the end to propose, and if he gets rejected or dumped he goes back on the end. The order the men propose in doesn't change the final matching.

Algorithm:
The loop pops an unmatched man and he proposes to the next woman on his list. If she's unmatched, she accepts. If she's matched but ranks him higher than her current partner, she switches to him and her old partner goes back on the stack. Otherwise she rejects him and he goes back on the stack. It stops when the stack is empty.

Why the matching is stable:
Say man M ends up with woman W but likes woman X more. Men go down their lists in order, so M proposed to X before W. X turned him down, either right away or later when she switched to someone else, and both of those only happen when she has a man she likes more than M. Women only ever trade up, so X ends up with someone she likes more than M. That means there's never a man and a woman who would both rather be with each other, so the matching is stable.

Checking the input:
check_input() runs before the algorithm. It prints an error if the first non-blank line isn't a positive integer n, if there aren't exactly 2n person lines, if two men or two women have the same name, or if anyone's list isn't exactly the people in the other group, each listed once. A man and a woman are allowed to share a name because the supplied files do this (Leslie in the hundred file and 80 names in the thousand file), and a man's list only has women on it so it never gets mixed up. badInput.txt has 23 person lines when n is 10, so it prints an error.

How to Run:
python3 Problem3_StableMatching.py marraige_ten.txt
python3 Problem3_StableMatching.py marriage_hundred.txt
python3 Problem3_StableMatching.py marraige_thousand.txt
python3 Problem3_StableMatching.py badInput.txt

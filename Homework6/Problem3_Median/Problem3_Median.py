import sys
import json
from Problem2_Heap import MinHeap

#lower holds the smaller half of the sales and upper holds the bigger half
#lower is stored as negative values so my min-heap works like a max-heap,
#the biggest sale in the lower half becomes the smallest negative so it's at the root

#puts the sale in the right half, then moves one value over if the sizes are more than 1 apart
def add_sale(lower, upper, sale):
    if lower.is_empty() or sale <= -lower.peek():
        lower.insert(-sale)
    else:
        upper.insert(sale)

    if len(lower) > len(upper) + 1:
        upper.insert(-lower.extract_min())
    elif len(upper) > len(lower) + 1:
        lower.insert(-upper.extract_min())

#the median is the top of the bigger half, or the average of both tops if they're the same size
def current_median(lower, upper):
    if len(lower) > len(upper):
        return float(-lower.peek())
    if len(upper) > len(lower):
        return float(upper.peek())
    return (-lower.peek() + upper.peek()) / 2

def running_medians(sales):
    lower = MinHeap()
    upper = MinHeap()
    medians = []
    for sale in sales:
        add_sale(lower, upper, sale)
        medians.append(current_median(lower, upper))
    return medians

def read_input(source):
    return json.loads(source.read())

#reads the sales and prints the median after each one
def solve(source):
    sales = read_input(source)
    print(running_medians(sales))

if __name__ == "__main__":
    solve(sys.stdin)

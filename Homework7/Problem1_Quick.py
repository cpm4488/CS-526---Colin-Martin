import sys

#picks the middle value as the pivot and splits the list into values smaller than,
#equal to, and bigger than the pivot (a three-way partition), then sorts the smaller and bigger lists the same way
def quick_sort(values):
    #a list with 0 or 1 values is already sorted
    if len(values) <= 1:
        return values
    pivot = values[len(values) // 2]
    smaller = []
    equal = []
    bigger = []
    for value in values:
        if value < pivot:
            smaller.append(value)
        elif value == pivot:
            equal.append(value)
        else:
            bigger.append(value)
    return quick_sort(smaller) + equal + quick_sort(bigger)

#reads one int per line and skips blank lines
def read_input(file_name):
    values = []
    with open(file_name) as source:
        for line in source:
            if line.strip():
                values.append(int(line))
    return values

#prints the values in file order, then the sorted values
def solve(file_name):
    values = read_input(file_name)
    print("File Input:", file_name)
    print("Input values:", values)
    print("Sorted values:", quick_sort(values))

if __name__ == "__main__":
    solve(sys.argv[1])

import sys

#goes through the list one value at a time and slides each value (key) left into the sorted part,
#everything to the left of i is already sorted
def insertion_sort(values):
    for i in range(1, len(values)):
        key = values[i]
        j = i - 1
        #shift every bigger value one spot to the right to make room for key
        while j >= 0 and key < values[j]:
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = key

#reads one integer per line and skips blank lines
def read_input(file_name):
    values = []
    with open(file_name) as source:
        for line in source:
            if line.strip():
                values.append(int(line))
    return values

#prints the values in file order first, then sorts them
def solve(file_name):
    values = read_input(file_name)
    print("File Input:", file_name)
    print("Input values:", values)
    insertion_sort(values)
    print("Sorted values:", values)

if __name__ == "__main__":
    solve(sys.argv[1])

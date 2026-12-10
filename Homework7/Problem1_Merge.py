import sys

#splits the list in half, sorts each half, then merges the two sorted halves back together
def merge_sort(values):
    #a list with 0 or 1 values is already sorted
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return merge(left, right)

#compares the front of each half and takes the smaller one until one half runs out
def merge(left, right):
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        #<= takes from the left half on a tie, so equal values stay in the same order (stable)
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    #one half is used up, and the rest of the other half is already sorted
    merged = merged + left[i:] + right[j:]
    return merged

#reads one integer per line and skips blank lines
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
    print("Sorted values:", merge_sort(values))

if __name__ == "__main__":
    solve(sys.argv[1])

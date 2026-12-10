import sys

#finds the biggest value, it has the most digits so it decides how many passes are needed
def find_max(values):
    biggest = values[0]
    for value in values:
        if value > biggest:
            biggest = value
    return biggest

#one stable pass on a single digit, place is 1 for the ones digit, 10 for tens, 100 for hundreds...
#each value goes in the bucket for its digit (0-9) in the order it comes in, then the buckets are put back together from 0 to 9
def bucket_pass(values, place):
    buckets = []
    for digit in range(10):
        buckets.append([])
    for value in values:
        digit = (value // place) % 10
        buckets[digit].append(value)
    result = []
    for bucket in buckets:
        result = result + bucket
    return result

#sorts by the ones digit first and works left one digit each pass (LSD)
#every pass uses 10 raised to the pass number, so a number with fewer digits than the
#biggest just gets a 0 for the missing digits (7 is treated as 0007 next to 9001)
def radix_sort(values):
    if len(values) == 0:
        return values
    digits = len(str(find_max(values)))
    for k in range(digits):
        values = bucket_pass(values, 10 ** k)
    return values

#reads one non-negative integer per line and skips blank lines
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
    print("Sorted values:", radix_sort(values))

if __name__ == "__main__":
    solve(sys.argv[1])

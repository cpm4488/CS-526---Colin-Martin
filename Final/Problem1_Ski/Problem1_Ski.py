import sys

#height used for the border around the grid, bigger than any 32-bit altitude so it's never lower
BORDER = 2 ** 32

#reads m, n, then the grid into one flat list with a ring of BORDER cells all the way around
#a cell at (row, col) is at row * width + col, where width = n + 2
def read_mountain(source):
    data = source.read().split()
    m = int(data[0])
    n = int(data[1])
    width = n + 2
    heights = [BORDER] * ((m + 2) * width)
    k = 2
    for row in range(1, m + 1):
        start = row * width + 1
        heights[start:start + n] = [int(x) for x in data[k:k + n]]
        k += n
    return m, n, heights

#the 8 neighbors are always the same distance away in the flat list
def neighbor_offsets(width):
    return (-width - 1, -width, -width + 1,
            -1, 1,
            width - 1, width, width + 1)

#every real cell (no border cells), from lowest to highest. this is a topological order, so any cell you can ski down to comes before the cell you ski from
def cells_low_to_high(m, n, heights):
    width = n + 2
    cells = [row * width + col for row in range(1, m + 1) for col in range(1, n + 1)]
    cells.sort(key=lambda c: heights[c])
    return cells

#walks the sorted list and checks all neighbors of a cell. Sets the steps = 1 + the best steps of strictly lower neighbors, then keeps a running Max which gets returned at the end.
def longest_run(m, n, heights):
    offsets = neighbor_offsets(n + 2)
    steps = [0] * len(heights)
    longest = 0
    for c in cells_low_to_high(m, n, heights):
        here = heights[c]
        best = 0
        for offset in offsets:
            nb = c + offset
            #only looks at lower neighbors
            if heights[nb] < here and steps[nb] + 1 > best:
                best = steps[nb] + 1
        steps[c] = best
        if best > longest:
            longest = best
    return longest

#read, find the longest run, then print it
def solve(source):
    m, n, heights = read_mountain(source)
    print(longest_run(m, n, heights))

if __name__ == "__main__":
    solve(sys.stdin)

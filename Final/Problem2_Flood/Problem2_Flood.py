import sys

#max-heap stored in a list, the biggest key is always at index 0
#the children of index i are at 2i + 1 and 2i + 2, and its parent is at (i - 1) // 2
class MaxHeap:

    def __init__(self):
        self.items = []

    #total number of keys in the heap
    def __len__(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    #adds the key to the end of the list and moves it up while it's bigger than its parent
    def push(self, key):
        self.items.append(key)
        child = len(self.items) - 1
        while child > 0:
            parent = (child - 1) // 2
            if self.items[child] > self.items[parent]:
                self.swap(child, parent)
                child = parent
            else:
                break

    #swaps the entries at two indexes
    def swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]

    #moves a key down, swapping with the bigger child, until both children are smaller or equal
    def move_down(self, parent):
        size = len(self.items)
        while True:
            left = 2 * parent + 1
            right = 2 * parent + 2
            biggest = parent
            if left < size and self.items[left] > self.items[biggest]:
                biggest = left
            if right < size and self.items[right] > self.items[biggest]:
                biggest = right
            if biggest == parent:
                return
            self.swap(parent, biggest)
            parent = biggest

    #saves the top key, moves the last key to the top, and moves it down
    def pop(self):
        if self.is_empty():
            raise IndexError("Cant pop from an empty heap")
        biggest = self.items[0]
        last = self.items.pop()
        if not self.is_empty():
            self.items[0] = last
            self.move_down(0)
        return biggest

#reads n, the threshold, the drain amount, then each crack's (time, size)
def read_input(source):
    data = source.read().split()
    n = int(data[0])
    threshold = int(data[1])
    drain = int(data[2])
    times = [int(x) for x in data[3:3 + 2 * n:2]]
    sizes = [int(x) for x in data[4:4 + 2 * n:2]]
    return n, threshold, drain, times, sizes

#a crack that appears at time a with size s has size s + (t - a) at time t
#so key = s - a never changes, and the crack's size at time t is key + t
def crack_key(time, size):
    return size - time

#runs the simulation, always fixing the biggest open crack
#returns ("FLOOD", time, water) or ("SAFE", peak)
def simulate(n, threshold, drain, times, sizes):
    heap = MaxHeap()  #keys of the open cracks
    key_total = 0    #sum of the keys of every open crack
    open_count = 0   #how many cracks are open
    water = 0
    peak = 0
    i = 0            #next crack that hasn't appeared yet
    t = times[0] if n > 0 else 0
    while i < n or not heap.is_empty():
        #no open cracks: jump straight to the next crack, the water only drains in between
        #(the loop only gets here with an empty heap if a crack is still left to appear, so times[i] always exists)
        if heap.is_empty() and times[i] > t:
            water = max(0, water - drain * (times[i] - t))
            t = times[i]

        #step 1: every crack for this time unit appears
        while i < n and times[i] == t:
            key = crack_key(times[i], sizes[i])
            heap.push(key)
            key_total += key
            open_count += 1
            i += 1

        #step 2: fix the biggest open crack
        key = heap.pop()
        key_total -= key
        open_count -= 1

        #step 3: add the size of every crack still open, then drain (never below 0)
        water = max(0, water + key_total + open_count * t - drain)
        if water >= threshold:
            return ("FLOOD", t, water)
        if water > peak:
            peak = water

        #step 4: open cracks grow by 1, the key takes care of this when t goes up
        t += 1
    return ("SAFE", peak)

#read, simulate, and print one value per line
def solve(source):
    n, threshold, drain, times, sizes = read_input(source)
    for line in simulate(n, threshold, drain, times, sizes):
        print(line)

if __name__ == "__main__":
    solve(sys.stdin)

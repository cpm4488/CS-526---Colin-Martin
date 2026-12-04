import sys
import json 

class PriorityQueue:

    def __init__(self):
        self.items = []

    #total number of entries in the queue
    def __len__(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    #adds each time entry to the end of the list and moves it up until the list until it breaks once the entered (child) time is smaller than the time after it in the list (parent)
    def push(self, entry):
        self.items.append(entry)
        child = len(self.items) - 1
        while child > 0:
            parent = (child - 1) // 2
            if self.items[child] < self.items[parent]:
                self.swap(child, parent)
                child = parent
            else:
                break

    #swaps the index of two entries
    def swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]

    # sets up a loop to fix the heap when a entry is popped 
    def move_down(self, parent):
        size = len(self.items)
        while True:
            left = 2 * parent + 1
            right = 2 * parent + 2 
            smallest = parent 
            if left < size and self.items[left] < self.items[smallest]:
                smallest = left 
            if right < size and self.items[right] < self.items[smallest]:
                smallest = right
            if smallest == parent:
                return
            self.swap(parent, smallest)
            parent = smallest 

    def pop(self):
        if self.is_empty():
            raise IndexError("Cant pop from empty priority queue")
        smallest = self.items[0]
        last = self.items.pop()
        if not self.is_empty():
            self.items[0] = last
            self.move_down(0)
        return smallest

def initiate_queue(registers):
    queue = PriorityQueue()
    for number, log in enumerate(registers, 1):
        if log:
            queue.push((log[0], number, 0))
    return queue

#pop the earliest sale, then push the next sale from the same register
def merge(registers):
    queue = initiate_queue(registers)
    merged = []
    while not queue.is_empty():
        time, number, position = queue.pop()
        merged.append((time, number))
        log = registers[number - 1]
        if position + 1 < len(log):
            queue.push((log[position + 1], number, position + 1))
    return merged

def read_input(source):
    registers = []
    for line in source:
        if line.strip():
            registers.append(json.loads(line))
    return registers

#read the logs, merge them, and print the number of registers, total sales, and merged log
def solve(source):
    registers = read_input(source)
    merged = merge(registers)
    print("Registers:",len(registers))
    print("Total Sales:", len(merged))
    print("Merged Log:", merged)

if __name__ == "__main__":
    solve(sys.stdin)

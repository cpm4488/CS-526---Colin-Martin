import sys
import json

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.parent = None

class MinHeap:

    def __init__(self):
        self.root = None
        self.size = 0

    #total number of values in the heap
    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0

    #finds the node at a position by working out the path from the root
    def find_node(self, position):
        path = []
        while position > 1:
            path.append(position % 2)
            position = position // 2
        node = self.root
        #the path was made from the bottom up, so go through it backwards
        for i in range(len(path) - 1, -1, -1):
            if path[i] == 0:
                node = node.left
            else:
                node = node.right
        return node

    #swaps the values of two nodes, the nodes themselves stay where they are
    def swap(self, a, b):
        temp = a.value
        a.value = b.value
        b.value = temp

    #moves a value up while it is strictly smaller than its parent
    def move_up(self, node):
        while node.parent is not None and node.value < node.parent.value:
            self.swap(node, node.parent)
            node = node.parent

    #moves a value down, swapping with the smaller child, until both children are bigger or equal
    def move_down(self, node):
        while True:
            smallest = node
            if node.left is not None and node.left.value < smallest.value:
                smallest = node.left
            if node.right is not None and node.right.value < smallest.value:
                smallest = node.right
            if smallest == node:
                return
            self.swap(node, smallest)
            node = smallest

    #adds a node at the next free spot (position size + 1) without fixing the heap order
    #the parent is at position // 2, even position = left child, odd = right child
    def add_to_end(self, value):
        new_node = Node(value)
        self.size += 1
        if self.root is None:
            self.root = new_node
            return new_node
        parent = self.find_node(self.size // 2)
        if self.size % 2 == 0:
            parent.left = new_node
        else:
            parent.right = new_node
        new_node.parent = parent
        return new_node

    #removes the last node (position size) and returns its value
    def remove_last(self):
        last = self.find_node(self.size)
        if last == self.root:
            self.root = None
        elif last.parent.left == last:
            last.parent.left = None
        else:
            last.parent.right = None
        self.size -= 1
        return last.value

    #adds the value at the end, then moves it up to where it belongs
    def insert(self, value):
        new_node = self.add_to_end(value)
        self.move_up(new_node)

    #the smallest value is always the root
    def peek(self):
        if self.root is None:
            raise IndexError("No peeking when the heap's empty")
        return self.root.value

    #saves the root value, moves the last value to the root, and moves it down
    def extract_min(self):
        if self.root is None:
            raise IndexError("Cant extract from an empty heap")
        smallest = self.root.value
        last_value = self.remove_last()
        if self.root is not None:
            self.root.value = last_value
            self.move_down(self.root)
        return smallest

    #searches for a value, skipping any subtree whose top is already bigger than the value
    def find_value(self, node, value):
        if node is None or node.value > value:
            return None
        if node.value == value:
            return node
        found = self.find_value(node.left, value)
        if found is not None:
            return found
        return self.find_value(node.right, value)

    #replaces the deleted value with the last value, then moves it up or down to where it belongs
    def delete(self, value):
        node = self.find_value(self.root, value)
        if node is None:
            return False
        if node == self.find_node(self.size):
            self.remove_last()
            return True
        node.value = self.remove_last()
        self.move_up(node)
        self.move_down(node)
        return True

    #puts all the values in the tree first, then moves down every node that has children
    #starting with the last parent (position size // 2) and going back up to the root
    def build(self, values):
        self.root = None
        self.size = 0
        for value in values:
            self.add_to_end(value)
        position = self.size // 2
        while position >= 1:
            self.move_down(self.find_node(position))
            position -= 1

    #collects every value in the tree (order doesnt matter here)
    def collect_values(self, node, values):
        if node is not None:
            values.append(node.value)
            self.collect_values(node.left, values)
            self.collect_values(node.right, values)

    #makes a copy of the heap and extracts from the copy so this heap stays the same
    def heap_sort(self):
        values = []
        self.collect_values(self.root, values)
        copy = MinHeap()
        copy.build(values)
        result = []
        while not copy.is_empty():
            result.append(copy.extract_min())
        return result

    #each level is drawn at set columns: the bottom level is 4 columns apart and each
    #parent is halfway between its two children, so the gap doubles going up
    def print_heap(self):
        if self.root is None:
            print("(empty)")
            return

        #count the levels by halving the size until it gets to 0
        levels = 0
        count = self.size
        while count > 0:
            levels += 1
            count = count // 2

        #find the widest value so the numbers line up
        values = []
        self.collect_values(self.root, values)
        width = 0
        for value in values:
            if len(str(value)) > width:
                width = len(str(value))
        shift = width // 2

        for depth in range(levels):
            gap = 2 ** (levels - depth)
            #the positions on this level go from 2^depth to 2^(depth + 1) - 1
            first = 2 ** depth
            last = 2 ** (depth + 1) - 1
            if last > self.size:
                last = self.size
            value_line = ""
            slash_line = ""
            for position in range(first, last + 1):
                node = self.find_node(position)
                column = gap + (position - first) * 2 * gap
                text = str(node.value)
                #add spaces until the value's column, then the value
                start = column + shift - len(text) // 2
                value_line = value_line + " " * (start - len(value_line)) + text
                #the slash goes halfway between this node and its parent
                if depth > 0:
                    if position % 2 == 0:
                        slash_column = column + gap // 2 + shift
                        slash = "/"
                    else:
                        slash_column = column - gap // 2 + shift
                        slash = "\\"
                    slash_line = slash_line + " " * (slash_column - len(slash_line)) + slash
            if depth > 0:
                print(slash_line)
            print(value_line)

def read_input(source):
    return json.loads(source.read())

#reads the values, then inserts them one at a time and prints the heap after each insert
def solve(source):
    values = read_input(source)
    print("Input values:", values)
    heap = MinHeap()
    for value in values:
        heap.insert(value)
        print("\nAfter insert(", str(value), "):", sep="")
        heap.print_heap()

if __name__ == "__main__":
    solve(sys.stdin)

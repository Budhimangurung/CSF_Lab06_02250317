
from collections import deque
 
class Queue:
    """Queue data structure (FIFO - First In, First Out)."""
 
    def __init__(self):
        self.items = deque()
 
    def enqueue(self, item):
        """Add an item to the rear of the queue."""
        self.items.append(item)
 
    def dequeue(self):
        """Remove and return the front item. Returns None if empty."""
        if not self.is_empty():
            return self.items.popleft()
        return None
 
    def is_empty(self):
        """Check whether the queue is empty."""
        return len(self.items) == 0
 
    def to_list(self):
        """Convert queue contents to a list (front to rear)."""
        return list(self.items)
 
    def __str__(self):
        return f"Queue (front -> rear): {list(self.items)}"
 
def linear_search(lst, target):
    """Search for target in lst using linear search.
    Returns the 1-based position if found, else -1.
    """
    for index in range(len(lst)):
        if lst[index] == target:
            return index + 1
    return -1
 
# Main program
queue = Queue()
 
# Enqueue elements
elements = [15, 38, 72, 4, 56]
print("Inserting elements into the queue:")
for elem in elements:
    queue.enqueue(elem)
    print(f"  Enqueued {elem} -> {queue}")
 
# Convert to list and search
queue_list = queue.to_list()
print(f"\nQueue contents as list: {queue_list}")
 
target = int(input("Enter element to search: "))
position = linear_search(queue_list, target)
 
if position != -1:
    print(f"Element {target} found at position {position} in the queue")
else:
    print(f"Element {target} not found in the queue")
 
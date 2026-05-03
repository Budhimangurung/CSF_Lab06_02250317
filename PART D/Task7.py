class Stack:
    """Stack data structure using a list (LIFO - Last In, First Out)."""
 
    def __init__(self):
        self.items = []
 
    def push(self, item):
        """Push an item onto the top of the stack."""
        self.items.append(item)
 
    def pop(self):
        """Remove and return the top item. Returns None if empty."""
        if not self.is_empty():
            return self.items.pop()
        return None
 
    def peek(self):
        """Return the top item without removing it."""
        if not self.is_empty():
            return self.items[-1]
        return None
 
    def is_empty(self):
        """Check whether the stack is empty."""
        return len(self.items) == 0
 
    def to_list(self):
        """Convert stack contents to a list (bottom to top)."""
        return list(self.items)
 
    def __str__(self):
        return f"Stack (top -> bottom): {list(reversed(self.items))}"
 
def selection_sort(lst):
    """Sort a list in ascending order using selection sort."""
    n = len(lst)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_index]:
                min_index = j
        lst[i], lst[min_index] = lst[min_index], lst[i]
    return lst
 
# Main program
stack = Stack()
 
# Push elements onto the stack
elements = [42, 17, 8, 95, 33]
print("Pushing elements onto the stack:")
for elem in elements:
    stack.push(elem)
    print(f"  Pushed {elem} -> {stack}")
 
# Convert to list
stack_list = stack.to_list()
print(f"\nStack converted to list: {stack_list}")
 
# Apply selection sort
sorted_list = selection_sort(stack_list.copy())
print(f"After Selection Sort: {sorted_list}")

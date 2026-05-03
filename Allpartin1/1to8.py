import math
from collections import deque
 
# PART A Task 1: Linear Search
def linear_search(lst, target):
    for i in range(len(lst)):
        if lst[i] == target:
            return i + 1
    return -1
 
# Task 2: Indexed Search
def indexed_search(lst, target):
    n = len(lst)
    step = int(math.sqrt(n))
    start = 0
    while start < n and lst[min(start + step, n) - 1] < target:
        start += step
    for i in range(start, min(start + step, n)):
        if lst[i] == target:
            return True
    return False
 
# PART B: Task 3: Selection Sort
def selection_sort(lst):
    for i in range(len(lst)):
        min_i = i
        for j in range(i + 1, len(lst)):
            if lst[j] < lst[min_i]:
                min_i = j
        lst[i], lst[min_i] = lst[min_i], lst[i]
    return lst
 
# Task 4: Traced Selection Sort
def selection_sort_trace(lst):
    for i in range(len(lst) - 1):
        min_i = i
        for j in range(i + 1, len(lst)):
            if lst[j] < lst[min_i]:
                min_i = j
        lst[i], lst[min_i] = lst[min_i], lst[i]
        print(f"  Pass {i+1}: {lst}")
    return lst
 
# PART C: Task 5: Factorial
def iter_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
 
def rec_factorial(n):
    return 1 if n <= 1 else n * rec_factorial(n - 1)
 
# Task 6: Fibonacci
call_count = 0
 
def iter_fib(n):
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b if n > 0 else 0
 
def rec_fib(n):
    global call_count
    call_count += 1
    return n if n <= 1 else rec_fib(n - 1) + rec_fib(n - 2)
 
# PART D: Task 7: Stack + Sorting
class Stack:
    def __init__(self):   self.items = []
    def push(self, x):    self.items.append(x)
    def to_list(self):    return list(self.items)
 
# Task 8: Queue + Searching
class Queue:
    def __init__(self):   self.items = deque()
    def enqueue(self, x): self.items.append(x)
    def to_list(self):    return list(self.items)
 

# to run the all task
 
print("=" * 50)
print("TASK 1 - Linear Search")
lst1 = [10, 20, 30, 40, 50]
print(f"List: {lst1}")
el = int(input("Enter element to search: "))
pos = linear_search(lst1, el)
print(f"Element found at position {pos}" if pos != -1 else "Element not found")
 
print("\n" + "=" * 50)
print("TASK 2 - Indexed Search")
lst2 = [5, 10, 15, 20, 25, 30]
print(f"List: {lst2}")
el2 = int(input("Enter element: "))
print("Element found" if indexed_search(lst2, el2) else "Element not found")
 
print("\n" + "=" * 50)
print("TASK 3 - Selection Sort")
lst3 = [64, 25, 12, 22, 11]
print(f"Original List: {lst3}")
print(f"Sorted List:   {selection_sort(lst3[:])}")
 
print("\n" + "=" * 50)
print("TASK 4 - Traced Selection Sort")
lst4 = [64, 25, 12, 22, 11]
print(f"Original List: {lst4}")
selection_sort_trace(lst4[:])
 
print("\n" + "=" * 50)
print("TASK 5 - Factorial")
n5 = int(input("Enter number: "))
print(f"Iterative factorial = {iter_factorial(n5)}")
print(f"Recursive factorial = {rec_factorial(n5)}")
 
print("\n" + "=" * 50)
print("TASK 6 - Fibonacci Comparison")
n6 = int(input("Enter n for Fibonacci: "))
call_count = 0
print(f"Iterative Fibonacci({n6}) = {iter_fib(n6)}")
r = rec_fib(n6)
print(f"Recursive Fibonacci({n6}) = {r}  |  Recursive calls: {call_count}")
print(f"Iterative: O(n)   Recursive: O(2^n) -> {call_count} calls for n={n6}")
 
print("\n" + "=" * 50)
print("TASK 7 - Stack + Selection Sort")
s = Stack()
for x in [42, 17, 8, 95, 33]:
    s.push(x)
slist = s.to_list()
print(f"Stack as list:  {slist}")
print(f"After sort:     {selection_sort(slist[:])}")
 
print("\n" + "=" * 50)
print("TASK 8 - Queue + Linear Search")
q = Queue()
for x in [15, 38, 72, 4, 56]:
    q.enqueue(x)
qlist = q.to_list()
print(f"Queue contents: {qlist}")
el8 = int(input("Enter element to search: "))
pos8 = linear_search(qlist, el8)
print(f"Element found at position {pos8}" if pos8 != -1 else "Element not found")
import math
 
def indexed_search(lst, target):
    """Perform block/indexed search on a sorted list."""
    n = len(lst)
    block_size = int(math.sqrt(n))  # Optimal block size is sqrt(n)
 
    # Step 1: Find the block where the target might exist
    block_start = 0
    while block_start < n and lst[min(block_start + block_size, n) - 1] < target:
        block_start += block_size
 
    # Step 2: Linear search within the identified block
    block_end = min(block_start + block_size, n)
    for i in range(block_start, block_end):
        if lst[i] == target:
            return True
    return False
 
# Main program
numbers = [5, 10, 15, 20, 25, 30]
print(f"List: {numbers}")
 
element = int(input("Enter element: "))
 
if indexed_search(numbers, element):
    print("Element found")
else:
    print("Element not found")
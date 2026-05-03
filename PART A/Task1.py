def linear_search(lst, target):
    """Search for target in lst using linear search.
    Returns the 1-based position if found, else -1."""
    for index in range(len(lst)):
        if lst[index] == target:
            return index + 1  # 1-based position
    return -1
 
# Main program
numbers = [10, 20, 30, 40, 50]
print(f"List: {numbers}")
 
element = int(input("Enter element to search: "))
position = linear_search(numbers, element)
 
if position != -1:
    print(f"Element found at position {position}")
else:
    print("Element not found")
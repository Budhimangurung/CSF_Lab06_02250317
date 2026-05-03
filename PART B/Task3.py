
def selection_sort(lst):
    """Sort a list in ascending order using selection sort."""
    n = len(lst)
    for i in range(n):
        # Assume the current position holds the minimum
        min_index = i
        # Find the actual minimum in the remaining unsorted portion
        for j in range(i + 1, n):
            if lst[j] < lst[min_index]:
                min_index = j
        # Swap the found minimum with the element at position i
        lst[i], lst[min_index] = lst[min_index], lst[i]
    return lst
 
# Main program
numbers = [64, 25, 12, 22, 11]
print(f"Original List: {numbers}")
 
sorted_list = selection_sort(numbers.copy())
print(f"Sorted List: {sorted_list}")
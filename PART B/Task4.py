def selection_sort_trace(lst):
    """Selection sort with step-by-step trace of each pass."""
    n = len(lst)
    for i in range(n - 1):  # n-1 passes needed
        min_index = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_index]:
                min_index = j
        # Swap
        lst[i], lst[min_index] = lst[min_index], lst[i]
        print(f"Pass {i + 1}: {lst}")
    return lst
 
# Main program
numbers = [64, 25, 12, 22, 11]
print(f"Original List: {numbers}")
result = selection_sort_trace(numbers.copy())
print(f"Final Sorted List: {result}")
recursive_call_count = 0  # Global counter for recursive calls
 
def iterative_fibonacci(n):
    """Calculate nth Fibonacci number using iteration."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
 
def recursive_fibonacci(n):
    """Calculate nth Fibonacci number using recursion.
    Each call spawns two more calls, making it exponential O(2^n).
    """
    global recursive_call_count
    recursive_call_count += 1  # Count every recursive call
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)
 
# Main program
n = int(input("Enter n for Fibonacci: "))
 
# Iterative approach
iter_result = iterative_fibonacci(n)
print(f"\nIterative Fibonacci({n}) = {iter_result}")
print("Iterative call count: 1 (single pass through loop)")
 
# Recursive approach
recursive_call_count = 0  # Reset counter
rec_result = recursive_fibonacci(n)
print(f"\nRecursive Fibonacci({n}) = {rec_result}")
print(f"Recursive call count: {recursive_call_count}")
 
# Efficiency comparison
print("\n--- Efficiency Comparison ---")
print(f"Iterative: O(n) time complexity - {n} iterations")
print(f"Recursive: O(2^n) time complexity - {recursive_call_count} calls for n={n}")
print("Conclusion: Iterative is far more efficient for large n.")
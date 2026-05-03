def iterative_factorial(n):
    """Calculate factorial using a loop."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
 
def recursive_factorial(n):
    """Calculate factorial using recursion.
    Base case: 0! = 1 and 1! = 1
    Recursive case: n! = n * (n-1)!
    """
    if n == 0 or n == 1:
        return 1
    return n * recursive_factorial(n - 1)
 
# Main program
number = int(input("Enter number: "))
 
iter_result = iterative_factorial(number)
rec_result = recursive_factorial(number)
 
print(f"Iterative factorial = {iter_result}")
print(f"Recursive factorial = {rec_result}")
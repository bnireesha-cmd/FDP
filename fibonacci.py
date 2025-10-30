def fibonacci(n):
    """
    Generate the first n Fibonacci numbers.
    
    Args:
        n: Number of Fibonacci numbers to generate
    
    Returns:
        List of Fibonacci numbers
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_series = [0, 1]
    for i in range(2, n):
        fib_series.append(fib_series[i-1] + fib_series[i-2])
    
    return fib_series


def fibonacci_up_to(max_value):
    """
    Generate Fibonacci numbers up to a maximum value.
    
    Args:
        max_value: Maximum value for Fibonacci numbers
    
    Returns:
        List of Fibonacci numbers not exceeding max_value
    """
    fib_series = [0, 1]
    while fib_series[-1] + fib_series[-2] <= max_value:
        fib_series.append(fib_series[-1] + fib_series[-2])
    return fib_series


def nth_fibonacci(n):
    """
    Calculate the nth Fibonacci number using efficient iteration.
    
    Args:
        n: Position of Fibonacci number to calculate (0-indexed)
    
    Returns:
        The nth Fibonacci number
    """
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    prev_prev, prev = 0, 1
    for i in range(2, n + 1):
        current = prev_prev + prev
        prev_prev, prev = prev, current
    
    return prev


if __name__ == "__main__":
    print("Fibonacci Series Program")
    print("=" * 40)
    
    # Generate first 10 Fibonacci numbers
    print("\nFirst 10 Fibonacci numbers:")
    result = fibonacci(10)
    print(result)
    
    # Generate Fibonacci numbers up to 100
    print("\nFibonacci numbers up to 100:")
    result = fibonacci_up_to(100)
    print(result)
    
    # Generate individual Fibonacci numbers
    print("\nIndividual Fibonacci numbers:")
    for i in range(10):
        print(f"F({i}) = {nth_fibonacci(i)}")
    
    # Example: Generate first 20 Fibonacci numbers with formatting
    print("\nFirst 20 Fibonacci numbers (formatted):")
    fib_list = fibonacci(20)
    for i, num in enumerate(fib_list):
        print(f"F({i:2d}) = {num:6d}")

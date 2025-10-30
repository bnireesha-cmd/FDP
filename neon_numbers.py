def sum_of_digits(number):
    """
    Calculate the sum of digits of a number.
    
    Args:
        number: The number whose digits need to be summed
    
    Returns:
        Sum of digits of the number
    """
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


def is_neon(number):
    """
    Check if a number is a neon number.
    A neon number is a number where the sum of digits of its square equals the number itself.
    
    Args:
        number: The number to check
    
    Returns:
        True if the number is neon, False otherwise
    """
    square = number * number
    digit_sum = sum_of_digits(square)
    return digit_sum == number


def find_neon_numbers(max_value):
    """
    Find all neon numbers up to a given maximum value.
    
    Args:
        max_value: Maximum value to check for neon numbers
    
    Returns:
        List of neon numbers
    """
    neon_list = []
    for num in range(max_value + 1):
        if is_neon(num):
            neon_list.append(num)
    return neon_list


def print_neon_numbers_in_range(start, end):
    """
    Print neon numbers in a given range with their verification.
    
    Args:
        start: Starting number of the range
        end: Ending number of the range
    
    Returns:
        List of neon numbers in the range
    """
    neon_list = []
    print(f"\nNeon numbers between {start} and {end}:")
    print("=" * 60)
    
    found = False
    for num in range(start, end + 1):
        if is_neon(num):
            found = True
            neon_list.append(num)
            square = num * num
            digit_sum = sum_of_digits(square)
            print(f"{num}: {num}² = {square}, sum of digits = {digit_sum} ✓")
    
    if not found:
        print("No neon numbers found in this range.")
    
    return neon_list


if __name__ == "__main__":
    print("Neon Numbers Program")
    print("=" * 60)
    print("\nA neon number is a number where the sum of digits of its square")
    print("equals the number itself.\n")
    
    # Find and display neon numbers up to 100
    print("Finding all neon numbers from 0 to 100...")
    neon_numbers = find_neon_numbers(100)
    print(f"\nNeon numbers found: {neon_numbers}")
    
    # Display with verification
    print("\nVerification of neon numbers:")
    print("=" * 60)
    for num in neon_numbers:
        square = num * num
        digit_sum = sum_of_digits(square)
        print(f"{num}: {num}² = {square}, sum of digits ({digit_sum}) = {num} ✓")
    
    # Find neon numbers in different ranges
    print("\n" + "=" * 60)
    print_neon_numbers_in_range(0, 20)
    
    # Check if a specific number is neon
    print("\n" + "=" * 60)
    print("\nChecking specific numbers:")
    test_numbers = [0, 1, 9, 10, 20, 30, 81, 100]
    for num in test_numbers:
        square = num * num
        digit_sum = sum_of_digits(square)
        is_neon_num = is_neon(num)
        status = "✓ Neon" if is_neon_num else "✗ Not Neon"
        print(f"{num}: {num}² = {square}, sum of digits = {digit_sum} - {status}")
    
    print("\n" + "=" * 60)
    print("\nProgram completed!")


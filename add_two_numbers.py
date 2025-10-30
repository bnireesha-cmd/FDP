def add_numbers(num1, num2):
    """
    Add two numbers together.
    
    Args:
        num1: First number
        num2: Second number
    
    Returns:
        Sum of the two numbers
    """
    return num1 + num2


def prompt_number(message):
    """
    Prompt the user for a number, retrying until valid input is provided.
    Accepts integers or decimals. Returns a float.
    """
    while True:
        try:
            raw = input(message)
            # Allow leading/trailing whitespace
            value = float(raw.strip())
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number (e.g., 12 or 12.5).")


if __name__ == "__main__":
    print("Add Two Numbers Program")
    print("=" * 40)
    
    try:
        # Get input from user with validation
        number1 = prompt_number("\nEnter the first number: ")
        number2 = prompt_number("Enter the second number: ")

        # Add the numbers
        result = add_numbers(number1, number2)

        # Display the result
        print(f"\nResult: {number1} + {number2} = {result}")

    except Exception as e:
        print(f"\nAn error occurred: {e}")


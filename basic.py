def check_even_odd(number):
    """Checks if a number is even or odd."""
    if number % 2 == 0:
        return f"{number} is Even"
    else:
        return f"{number} is Odd"

# Example usage
if __name__ == "__main__":
    num = int(input("Enter a number to check: "))
    print(check_even_odd(num))
def sum_numbers(n):
    # Base condition: sum of numbers till 0 is 0
    if n == 0:
        return 0

    # Recursive case: n + sum of previous numbers
    return n + sum_numbers(n - 1)


# Taking input from user
n = int(input("Enter a number: "))

result = sum_numbers(n)
print("Sum from 1 to", n, "is:", result)

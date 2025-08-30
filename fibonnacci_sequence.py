def sum_even_fibonacci(limit):
    a, b = 1, 1
    total = 0

    while b <= limit:
        if b % 2 == 0:
            total += b
            print(total)
        a, b = b, a + b

    return total

limit = 4000000  # You can change this limit if needed
result = sum_even_fibonacci(limit)
print("Sum of even Fibonacci numbers below", limit, "is", result)









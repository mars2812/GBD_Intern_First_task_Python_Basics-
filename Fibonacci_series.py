def fibonacci_series(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[-1] + fib[-2])
    return fib

try:
    n = int(input("Enter number of terms: "))
    series = fibonacci_series(n)
    if series:
        print("Fibonacci series:", series)
    else:
        print("Please enter a positive number")
except ValueError:
    print("Invalid input")

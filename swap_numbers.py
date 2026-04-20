def swap(a, b):
    a = a + b
    b = a - b
    a = a - b
    return (a, b)

# Example usage:
num1 = 5
num2 = 10
print("Before swapping:", num1, num2)
num1, num2 = swap(num1, num2)
print("After swapping:", num1, num2)

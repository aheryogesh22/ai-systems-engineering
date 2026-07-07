def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def main():
    print("This is the math_utils module. It provides basic arithmetic operations.")
    print(f"Addition of 5 and 3: {add(5, 3)}")
    print(f"Subtraction of 5 and 3: {subtract(5, 3)}")
    print(f"Multiplication of 5 and 3: {multiply(5, 3)}")
    print(f"Division of 5 and 3: {divide(5, 3)}")

    if __name__ == "__main__":
        main()
class Calculator:
    def __init__(self, a: float, b: float, operation: str):
        self.a = float(a)
        self.b = float(b)
        self.operation = operation.strip().lower()

    def compute(self) -> float:
        if self.operation == "add":
            return self.a + self.b
        if self.operation == "subtract":
            return self.a - self.b
        if self.operation == "multiply":
            return self.a * self.b
        if self.operation == "divide":
            if self.b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return self.a / self.b
        raise ValueError("Operation must be one of: add, subtract, multiply, divide")


if __name__ == "__main__":
    try:
        a_input = float(input("Enter a (number): "))
        b_input = float(input("Enter b (number): "))
        op_input = input("Enter operation (add, subtract, multiply, divide): ")
        calc = Calculator(a_input, b_input, op_input)
        result = calc.compute()
        print(result)
    except Exception as e:
        print(f"Error: {e}")
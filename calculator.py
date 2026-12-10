def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Zero se divide nahi kar sakte"
    return a / b

def calculator():
    print("=== Simple Calculator ===")
    print("Operations: +  -  *  /")
    print("Exit karne ke liye 'q' likhein\n")

    while True:
        try:
            num1 = input("Pehla number: ").strip()
            if num1.lower() == "q":
                print("Bye!")
                break

            op = input("Operation (+ - * /): ").strip()
            if op.lower() == "q":
                print("Bye!")
                break

            num2 = input("Doosra number: ").strip()
            if num2.lower() == "q":
                print("Bye!")
                break

            # numbers ko float mein convert karo
            a = float(num1)
            b = float(num2)

            if op == "+":
                result = add(a, b)
            elif op == "-":
                result = subtract(a, b)
            elif op == "*":
                result = multiply(a, b)
            elif op == "/":
                result = divide(a, b)
            else:
                print("Error: Galat operation. Sirf + - * / use karein\n")
                continue

            print(f"Result: {result}\n")

        except ValueError:
            print("Error: Sirf numbers likhein, text nahi\n")
        except KeyboardInterrupt:
            print("\nBye!")
            break

if __name__ == "__main__":
    calculator()
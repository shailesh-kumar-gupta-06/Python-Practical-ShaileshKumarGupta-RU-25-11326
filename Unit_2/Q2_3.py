# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(op, a, b=0):
    if op == "+": return a+b
    if op == "-": return a-b
    if op == "*": return a*b
    if op == "/": return a/b
    if op == "pow": return math.pow(a,b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Negative square root")
        return math.sqrt(a)
    if op == "log": return math.log(a)
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Invalid operation")

while True:
    print("\n+ - * / pow sqrt log sin cos tan history exit")
    op = input("Operation: ")

    if op == "exit":
        break
    if op == "history":
        for h in history:
            print(h)
        continue

    try:
        a = float(input("First number: "))
        b = float(input("Second number: ")) if op in ["+","-","*","/","pow"] else 0
        result = calculate(op,a,b)

    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as e:
        print("Error:", e)

    else:
        print("Result:", result)
        history.append({"operation":op, "a":a, "b":b, "result":result})

    finally:
        print("Audit: Operation processed")

print("Total Successful Calculations:", len(history))

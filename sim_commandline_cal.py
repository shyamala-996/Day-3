# simple command line calculator

while True:
    opt = input("Enter operation (+, -, *, /) or 'exit' to quit: ")
    if opt == "exit":
        break

    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))

    if opt == "+":
        print("Result:", x + y)
    elif opt == "-":
        print("Result:", x - y)
    elif opt == "*":
        print("Result:", x * y)
    elif opt == "/":
        if y != 0:
            print("Result:", x / y)
        else:
            print("Error")
    else:
        print("Invalid operation")
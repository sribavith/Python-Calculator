
def add(a,b):
    return a + b
def sub(a,b):
    return a - b
def multi(a,b):
    return a * b
def div(a,b):
    if b==0:
        return "can't divide by zero. sorry Y-Y!"
    else:
        return a / b
def Power(a,b):
    return a ** b

history = []
while True:
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Exit")
    print("7. View History")
    print("8. clear history")
    c=input("enter your choice: ")
    match c:
        case '6':
            break
        case '7':
            if not history:
                print("No history available!")
            for item in history:
                print(item)
            continue
        case '8':
            history.clear()
            print("history cleared!")
            print(history)
            continue
        case '1' | '2' | '3' | '4' | '5':
            pass
        case _:
            print("invalid choice")
            continue
    try:
        a=float(input("enter your first number: "))
        b=float(input("enter your second number: "))
    except ValueError :
        print("enter only numbers please ;)")
        continue
    match c:
        case '1':
            result = add(a,b)
            print(result)
            history.append(f"{a} + {b} = {result}")
        case '2':
            result = sub(a,b)
            print(result)
            history.append(f"{a} - {b} = {result}")
        case '3':
            result = multi(a,b)
            print(result)
            history.append(f"{a} * {b} = {result}")
        case'4':
            result = div(a,b)
            print(result)
            if b != 0:
                history.append(f"{a} / {b} = {result}")
        case '5':
            result = Power(a,b)
            print(result)
            history.append(f"{a} ** {b} = {result}")
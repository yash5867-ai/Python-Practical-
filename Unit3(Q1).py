
import math

history = []
count = 0

class NegativeSqrtError(Exception):
    pass

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide")
    print("5.Power 6.Sqrt 7.Log 8.Sin 9.Cos 10.History 11.Exit")

    try:
        ch = int(input("Choice: "))
        if ch == 11:
            break
        if ch == 10:
            print(history)
            continue
        if ch not in range(1, 10):
            raise ValueError("Invalid choice")

        a = float(input("Enter number: "))
        b = float(input("Second number: ")) if ch <= 5 else 0

        if ch == 1: r = a + b
        elif ch == 2: r = a - b
        elif ch == 3: r = a * b
        elif ch == 4: r = a / b
        elif ch == 5: r = a ** b
        elif ch == 6:
            if a < 0: raise NegativeSqrtError("Negative number")
            r = math.sqrt(a)
        elif ch == 7: r = math.log(a)
        elif ch == 8: r = math.sin(math.radians(a))
        else: r = math.cos(math.radians(a))

    except ZeroDivisionError:
        print("Cannot divide by zero")
    except (ValueError, OverflowError, NegativeSqrtError) as e:
        print("Error:", e)
    else:
        history.append((ch, r))
        count += 1
        print("Result:", r)
    finally:
        print("Audit: Operations executed =", count)


while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Exit")
    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("Invalid choice")
        continue

    if ch == 1:
        n = int(input("Enter number: "))
        if n < 2:
            print("Not Prime")
        else:
            factors = []
            for i in range(2, n + 1):
                while n % i == 0:
                    factors.append(i)
                    n //= i
            print("Prime factors:", factors)
            print("Prime" if len(factors) == 1 else "Not Prime")

    elif ch == 2:
        n = input("Enter number: ")
        print("Armstrong" if int(n) == sum(int(x)**len(n) for x in n) else "Not Armstrong")
        print("Palindrome" if n == n[::-1] else "Not Palindrome")

    elif ch == 3:
        a, b = map(int, input("Enter two numbers: ").split())
        x, y = a, b
        while b:
            a, b = b, a % b
        print("GCD:", a)
        print("LCM:", abs(x*y)//a if a else 0)

    elif ch == 4:
        n = int(input("Enter rows: "))
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        break

    elif ch == 6:
        pass

    else:
        print("Invalid choice")
        continue

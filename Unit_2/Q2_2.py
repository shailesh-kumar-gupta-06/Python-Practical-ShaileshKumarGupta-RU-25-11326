# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 2
# Question Number: 2.2

operations = 0

def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)

def fact(n):
    return 1 if n <= 1 else n * fact(n-1)

def total(a):
    return 0 if not a else a[0] + total(a[1:])

def search(a, x, l, r):
    if l > r:
        return -1
    m = (l+r)//2
    if a[m] == x:
        return m
    return search(a,x,l,m-1) if x < a[m] else search(a,x,m+1,r)

def discount(price, rate=10):
    return price * (1-rate/100)

def track():
    global operations
    local_count = 1
    operations += local_count

while True:
    print("\n1.Fibonacci 2.Factorial 3.Sum 4.Binary Search")
    print("5.Data Pipeline 6.Exit")
    c = input("Choice: ")

    if c == "6":
        break

    if c in ("1", "2"):
        n = int(input("Enter number: "))
        if n < 0:
            print("Invalid number")
            continue
        print([fib(i) for i in range(n)] if c == "1" else fact(n))

    elif c in ("3", "4", "5"):
        a = list(map(int, input("Enter numbers: ").split()))

        if c == "3":
            print("Sum:", total(a))

        elif c == "4":
            a.sort()
            x = int(input("Search value: "))
            print("Sorted list:", a)
            print("Index:", search(a,x,0,len(a)-1))

        else:
            clean = list(filter(lambda x: x >= 0, a))
            even = list(filter(lambda x: x % 2 == 0, clean))
            print("Cleaned:", clean)
            print("Even:", even)
            print("Squared:", list(map(lambda x: x*x, even)))
            print("Default Discount:", list(map(discount, clean)))
            print("Custom Discount:", list(map(lambda x: discount(price=x, rate=20), clean)))

    else:
        print("Invalid choice")
        continue

    track()

print("Total Operations:", operations)

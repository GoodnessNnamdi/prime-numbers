"""
create an input for the range of fibnoacci sequence required.
State variables for the first two digits of the fibonacci sequence (being 0 and 1).
Use for loop to condition addition of last two numbers, of the recurring sequence until it meets the range input.

"""
fib = int(input("What number would you like to type in? "))

a, b = 0, 1

while True:
    if fib <= 0:
        print("Boss, enter a number above 0")
        fib = int(input("you dey stress me😏? oya, enter another number: "))
        break
    else:
        print("Fibonacci sequence:")
        break
    
for i in range(fib):
    print(a, end=" ")
    a, b = b, a + b
        
primal = int(input("Enter a number: "))

print(f"Prime numbers between 1 and {primal} are:")

for num in range (2, primal + 1):
    prime_number = True
    
    for i in range(2, int(num ** 0.5) + 1):
        if num % i ==0:
            prime_number = False
            break
        
    if prime_number:
        print(num, end=" ")
        
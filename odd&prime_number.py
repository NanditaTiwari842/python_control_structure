# Check the given number is even/odd and prime.
num = int(input("Enter the number:"))
#Even or odd
if num%2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")
#prime number
if num <=1:
    print(num, "is not prime number")
else:
    prime = True
    for i in range(2,num):
        if num % i == 0:
            prime = False
            break
    if prime:
        print(num, "is a prime number")
    else:
        print(num, "is not a prime number")
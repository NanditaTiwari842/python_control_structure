# temperature convertor from celcius to fahrenheit and vice versa
print("1. Celcius to Fahrenheit")
print("2. Fahrenheit to Celcius")

def celcius_to_fahrenheit(c):
    return(c*9/5)+32

def fahrenheit_to_celcius(f):
    return (f-32)*5/9

choice = int(input("Enter your choice(1 or 2):"))

if choice == 1:
    c = float(input("Enter the temperatur in Celcius:"))
    result = celcius_to_fahrenheit(c)
    print("Temperature in Fahrenheite=", result)
elif choice == 2:
    f = float(input("Enter temperatur in Fahrenheit:"))
    result = fahrenheit_to_celcius(f)
    print("Temperature in Celcius=", result)
else:
    print("Invalid choice")
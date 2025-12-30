#avg of 3 numbers

a = int(input("Enter the first number:"))
b= int(input("Enter the second number:"))
c=int(input("Enter the third number:"))

def avg(a,b,c):
    average = (a+b+c)/3
    sum = a+b+c
    return average

print("The average of the three number is",avg(a,b,c))


print("The average of 3,4,5",avg(3,4,5))

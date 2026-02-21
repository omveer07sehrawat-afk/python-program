count = 1
while count<=5:
    print("Shree Kunj Bihari shree Haridash")
    count += 1
print(count)

i = 1
while i<=10:
    print("Omveer Sehrawat")
    i += 1
print(i)

# Wap to print 100 to 1
i = 100
while i>=1:
    print(i)
    i -=1
#Wap to print 1 to 100
i = 1
while i<=100:
    print(i)
    i +=1
# Wap to print Table of any number
n = int(input("enter any number"))
i = 1
while i<=10:
    print(n, "x", i, "=", n * i)
    i += 1
    
# WAP to print square of any number
n = int(input("Enter a number: "))
i = 1

while i <= 1:
    print("Square of", n, "is", n * n)
    i += 1

# WAP to print this table    
numbers = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
i = 0

while i < len(numbers):
    print(numbers[i])
    i += 1
# found a number from the table
num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
i = 0
x = 49
while i < len(num):
    if(num[i]==x):
        print("FOUND at idx", i)
        i +=1


'''i = 1
while i <= 5:
    if(i == 3):
         i += 1
         break
    print(i)
    i += 1
print()
    
#    print("end of loop")

i = 0
while i <= 5:
    if(i == 3):
        i += 1
        continue
    print(i)
    i += 1'''
#WAP to print numbers from 1 to 10
for i in range(10):
    print(i)
#WAP to print numbers from 2 to 10    
for i in range(2,10):
    print(i)
#WAP to print even number from 1 to 10
for i in range(2,10,2):
    print(i)
#WAP TO PRINT TABLE OF ANY NUMBER
n = int(input("Enter a number: "))
for i in range(1,11):
    print(n,"8",i,"=",n*i)

#WAP to print sum of numbers from 1 to n using for loop
n = int(input("Enter a number: "))

total = 0
for i in range(1, n + 1):
    total += i

print("total sum =", total)
#WAP to print sum of numbers from 1 to n using while loop
n = int(input("Enter a number: "))   

sum = 0
i = 1
while i<=n:
    sum += i
    i += 1
print("total sum=", sum)
#WAP to print Factorial of any number using while loop
n = int(input("Enter a number: "))   

fact = 1
i = 1
while i<=n:
    fact *= i
    i += 1
print("factorial=", fact)
#WAP to print Factorial of any number using for loop
n = int(input("Enter a number: "))   

fact = 1
for i in range(1,n+1):
    fact *= i
print("factorial=", fact)














   

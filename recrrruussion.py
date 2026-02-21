def show(n):
    print(n)

show(4)
print()

def so(n):
    if (n==0):
        return
    print(n)
    so(n-1)

so(8)
print()

def fact(n):
    if (n == 0 or n == 1):
        return 1
    return n*fact(n-1)

print(fact(7))
print()

def num_sum(n):
    if (n == 0):
        return 0
    return num_sum(n-1)+n
    
sum = num_sum (10)
print(sum)

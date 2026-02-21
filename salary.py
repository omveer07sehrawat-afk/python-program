sa = 50000
ta = 20*sa/100
da = 10*sa/100
hra = 10*sa/100
print(ta+da+sa+hra)

n1 = 12
n2 = 15
n3 = n1
n1 = n2
n2 = n3
print(n1,n2)

a = 42
b = 26
a = a+b
b = a-b
a = a-b
print(a,b)

n = 3728
a = n%10
d = (n//1000)%100
print(a+d)

p = 46
q = 83
if p>q:
    print("p is greater")
else:
    print("q is greater")

x = 357
if x%2==0:
    print("x is even")
else:
    print("x is odd")

z = -48562
if z>0:
    print("positive")
else:
    print("negative")

a=int(input("enter the first number :"))
b=int(input("enter the first number :"))
c=int(input("enter the first number :"))
d=int(input("enter the first number :"))
e=int(input("enter the first number :"))
f=int(input("enter the first number :"))
g=int(input("enter the first number :"))
mean = (a+b+c+d+e+f+g)/7
print("the mean of ungrouped data is :",mean)
n=[a,b,c,d,e,f,g]
m=len(n)
if m%2==0:
    m1=n[n//2]
    m2=n[m//2-1]
    median = (m1+m2)/2
else:
    med = n[m//2]
    print("median is :",med)

mode=max(set(n),key=n.count)
print("mode is :",mode)
def sum(a,b):
    c=a+b
    return c
def diff(a,b):
    c=a-b
    return c
def multi(a,b):
    c=a*b
    return c
def div(a,b):
    c=a/b
    return c
a=int(input("enter the number="))
b=int(input("enter the number="))
s=sum(a,b)
d=diff(a,b)
m=multi(a,b)
di=div(a,b)
print("sum=",s)
print("differance=",d)
print("multiple=",m)
print("division=",di)
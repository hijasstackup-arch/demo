# python program to count the number of digits in a given intiger using while loop

num=int(input("enter a number="))
total=0
while num>0:
    num=num//10
    total=total+1
print("number of digits=",total)    
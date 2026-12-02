# how many numbers are divisible by 5 between 1 and 100

count=0
for i in range (1,101):
    if i %5==0:
        count=count+1
print(count)          
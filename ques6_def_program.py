# Create a function called find_max() that accepts two numbers.
# Find the largest number.
# Return the largest number and display it outside the function.

def find_max(a,b):
    if a>b:
        return a
    else:
        return b
result=find_max(10,20)
print("larger number=",result)    
        
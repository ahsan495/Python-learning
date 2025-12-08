x=int(input("enter the number"))
def fact(n):
    if n==1:
        return 1
    elif n==0:
        return 0
    else:
        return n*fact(n-1)
y=fact(x)
print(y)


#factorial of a number
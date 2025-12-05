i=int(input("enter the number"))
def fib(n):
    if n<=1:
        return n
    else:
        return fib(n-1)+fib(n-2)
for i in range(0,i+1):
    print(fib(i))

# fibinocci series upto nth term(using recurssion)
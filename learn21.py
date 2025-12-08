from unicodedata import digit

i=int(input("enter the number"))
def fib(n):
    if n<=1:
        return n
    else:
        return fib(n-1)+fib(n-2)
print(fib(i)%100)



#print the last 2 digits of fibinocci number of the nth number
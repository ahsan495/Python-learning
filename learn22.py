x=int(input("enter the number"))
y=x**2
l=len(str(x))
t=y%(10**l)
if t==x:
    print(x," is automorphic")
else:
    print(x," is not automorphic")


    #find the number is  automorphic
x=int(input("enter the number"))
t=0
y=x
while x!=0:
    n=x%10
    t=t+(n**3)
    x=x//10
if t==y:
    print(y," is an armstrong number")
else:
    print(y," is not an armstrong number")



#find the number is armstrong
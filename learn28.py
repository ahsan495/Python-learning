a=int(input("enter the number a "))
b=int(input("enter the number b "))
c=int(input("enter the number c "))
if b>=0:
    x=-b+(b**2-(4*a*c))**(1/2)
    y=-b-(b**2-(4*a*c))**(1/2)
    i=x/(2*a)
    j=y/(2*a)
    print("roots of quadratic eqn is ",i,j)
else:
    print("no real root")


    #sqrt of quadratic eqn
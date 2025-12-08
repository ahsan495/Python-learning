x=int(input("enter the length of the list"))
y=[]
for i in range (x):
    n=input("enter")
    y.append(n)
print(y)
for i in range (y):
    l=len(i)
    if len(i)<len(i+1)
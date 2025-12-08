ls=[0,1,2,3,5,6]
n=len(ls)
x=n*(n+1)//2
y=sum(ls)
k=0
if x!=y:
    k=x-y
    print(k)
else:
    print("NO change")
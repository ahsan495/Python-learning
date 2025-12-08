lst=[1,2,3,4,2,3]
x=[]
for i in set(lst):
    if lst.count(i)!=1:
        x.append(i)
print(x)

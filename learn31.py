n=[]
x=int(input("enter the size"))
for i in range(x):
    i=int(input("enter the number"))
    n.append(i)
for i in range(0,x):
     print(n[i],end=" ")
print("\n")
count=0
for i in range(0,x):
    for j in range(i+1,x):
        if n[i]>n[j]:
            count=count+1
print(count)



#inversion of a string
# for i in range(0,x):
#     print(n[i],end=" ")
# print("\n")
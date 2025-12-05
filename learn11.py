x=input("enter the string")
n=""
for i in x:
    if i.isupper():
        n=n+i.lower()
    else:
        n=n+i.upper()
print(n)
#to change upper or lower case of a string
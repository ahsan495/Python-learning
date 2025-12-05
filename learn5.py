n=int(input("enter the number"))
i=0
x=n
while x!=0:
    l=x%10
    i=i*10+l
    x=x//10
print (i)
if n==i:
    print("palindrome")
else:
    print("not palindrome")

#checking palindrome (reverse of a number (until print statement also remove the statement x=n))
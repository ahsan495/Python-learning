lst=["zero","one","two","three","four","five","six","seven","eight","nine"]
x=input("enter the number")
for i in x:
    if i=="-":
        print("Minus")
    else:
        print(lst[int(i)],end=" ")


        #convert a number to its alphabets
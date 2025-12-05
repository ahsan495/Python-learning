x=input("enter a string ").lower()
y=input("enter another string ").lower()
if sorted(x)==sorted(y):
    print("Anagram")
else:
    print("Not Anagram")

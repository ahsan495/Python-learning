n = int(input("enter the number"))
s = 0
for i in range(0, (n // 2) + 1):
    if n % i == 0:
        s = s + i
if n== s:
    print("perfect number")
else:
    print("not perfect number")
#code to find perfect number
lst=[1,2,3,4,2,3]
seen=set()
dupes=set()
for i in lst:
    if i in seen:
        dupes.add(i)
    else:
        seen.add(i)
print (list(dupes))

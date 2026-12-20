arr = [1, 2, 2, 3, 3,3]


d = {}


for i in range(len(arr)):
    if arr[i] not in  d:
        d[arr[i]]=1
  
    else: 
        d[arr[i]]+=1


first = 0
second = 0
for key in d:
    if d[key]>first: 
        second = first
        first = d[key]

    elif d[key]>second and d[key]!=first:
        second = d[key]


print(second)

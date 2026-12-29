nums = [1, 2, 2, 3,3,3]


d = {}


for i in range(len(nums)): 
    if nums[i] not in d:
        d[nums[i]]=1

    else: 
        d[nums[i]]+=1
 
 
maxi = 0 

for i in range(len(nums)): 
    if d[nums[i]]>maxi:
        maxi = nums[i] 

 
  
 
print(maxi)  

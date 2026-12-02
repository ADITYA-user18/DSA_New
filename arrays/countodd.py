def a(arr):


    i = 0 
    count=0
    while i <= len(arr):
        if i%2!=0:
            count+=1

        i+=1
    
    return count


print(a([1,2,3,4,5]))


   

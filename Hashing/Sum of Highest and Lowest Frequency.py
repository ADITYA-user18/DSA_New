arr = [1, 2, 2, 3, 3, 3]

d = {}
def SumofHL(arr):

    for i in range(len(arr)):
        if arr[i] not in d:
            d[arr[i]]=1

        else:
            d[arr[i]]+=1


    maxi = float('-inf')
    mini =   float('inf')



    for key in d:
        if d[key] > maxi:
            maxi = d[key]

        if d[key] < mini:
            mini = d[key]

        


    
    return maxi+mini



print(SumofHL(arr))





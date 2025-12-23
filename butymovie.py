def beautifulDays(i, j, k):
    c=0
    for d in range(i,j+1):
        rev = int(str(d)[::-1])
        diff= abs(d-rev)
        if diff % k ==0 :
            c+=1
    return c
        

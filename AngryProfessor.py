def angryProfessor(k, a):
    count=0
    for i in range(n):
        if a[i]<=0:
            count+=1
    if count<k:
        return "YES"
    else:
        return "NO"

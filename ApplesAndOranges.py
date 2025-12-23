def countApplesAndOranges(s, t, a, b, apples, oranges):
    countA=0
    countB=0
    for d in apples:
        total= a+d
        if total>=s and total<=t:
            countA+=1
    for d in oranges:
        total= b+d
        if total>=s and total<=t:
            countB+=1
    print(countA)
    print(countB)
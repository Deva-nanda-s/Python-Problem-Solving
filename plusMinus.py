def plusMinus(arr):
    positive = negative = zero = 0
    tot= len(arr)
    
    for i in arr:
        if(i > 0):
            positive += 1
        elif(i < 0):
            negative += 1
        else:
            zero += 1
   
    print(f"{positive / tot:.6f}")
    print(f"{negative / tot:.6f}")
    print(f"{zero / tot:.6f}")

n = int(input("enter"))
arr = list(map(int, input("enter").split()))

plusMinus(arr)
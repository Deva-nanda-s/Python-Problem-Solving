def longestSubarray(arr):
    from collections import defaultdict
    
    f=defaultdict(int)
    left=0
    max_len=0
    for right in range(arr_count):
        f[arr[right]]+=1
        while len(f) >2 or (len(f)==2 and abs(max(f)-min(f))>1):
            f[arr[left]]-=1
            if f[arr[left]]==0:
                del f[arr[left]]
            left+=1
        max_len=max(max_len,right-left+1)    
    return max_len        
        
    
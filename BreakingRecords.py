def breakingRecords(scores):
    l=h=scores[0]
    low=high=0
    for i in range(1,len(scores)):
         if scores[i] < l:
            l=scores[i]
            low+=1
         elif scores[i] >h:
            h=scores[i]
            high+=1
            
    return high,low
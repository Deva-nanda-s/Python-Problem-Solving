#Given an array of bird sightings where every element represents a bird type id, determine the id of the most frequently 
#sighted type. If more than 1 type has been spotted that maximum amount, return the smallest of their ids.
def migratoryBirds(arr):
    freq=[0]*6
    for i in arr:
        freq[i]+=1
    return freq.index(max(freq))  #   list.index(value) returns first index where value occurs
    
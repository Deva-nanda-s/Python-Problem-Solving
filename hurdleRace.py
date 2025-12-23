def hurdleRace(k, height):
    height.sort()
    if height[-1]==k or height[-1]<k:
        return 0
    elif height[-1]>k:
        return (height[-1]-k)

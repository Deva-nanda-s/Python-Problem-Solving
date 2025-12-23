def countingValleys(steps, path):
    level=0
    valley=0
    for steps in path:
        if steps=="U":
            level+=1
        elif steps=="D":
            level-=1
        else:
            print("Invalid")
            break
        if(level==0 and steps=="U"):
            valley+=1
    return valley
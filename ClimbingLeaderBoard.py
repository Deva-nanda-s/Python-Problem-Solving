def climbingLeaderboard(ranked, player):
    ranked = sorted(list(set(ranked)), reverse=True)
    res = []

    for p in player:
        while len(ranked) > 0 and ranked[-1] < p:
            ranked.pop()

        if len(ranked) == 0:
            res.append(1)
        elif ranked[-1] == p:
            res.append(len(ranked))
        else:
            res.append(len(ranked)+1)

    return res 
def marsExploration(s):
    i = 1
    c = 0
    while i < len(s)-1:
        if s[i - 1] != 'S':
            c += 1
        if s[i + 1] != 'S':
            c += 1
        if s[i] != 'O':
            c += 1
            
        i += 3
    
    return c

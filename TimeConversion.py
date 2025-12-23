def timeConversion(s):
    hour=int(s[:2])
    
    if s[-2:] == "AM":
        
        if hour==12:
            return "00"+s[2:8]
        else:
            return s[:8]
            
    else:
        if hour == 12:
            return s[:8]
        else:
            return str(hour+12) + s[2:8]  
                
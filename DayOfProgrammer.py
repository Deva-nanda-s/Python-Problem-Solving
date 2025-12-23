# Russia used the Julian calendar until 1917.

# Switched to Gregorian calendar in 1918.

# In 1918, 13 days were skipped (Jan 31 → Feb 14), so the calendar was shortened.

# In normal years, the 256th day is September 13.

# In leap years, the 256th day is September 12.

def dayOfProgrammer(year):
    if year==1918:
        return f"26.09.{year}"
    if year < 1918 and year % 4==0:
        return f"12.09.{year}"
    if year>1918 and year %4==0 and (year % 400==0 or year%100!=0):
        return f"12.09.{year}"
    else:
        return f"13.09.{year}"
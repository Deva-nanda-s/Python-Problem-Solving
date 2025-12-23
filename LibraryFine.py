def libraryFine(d1, m1, y1, d2, m2, y2):
    if y1>y2:
        fine=10000
    elif y1==y2 and m1==m2 and d2<d1:
        fine=15*(d1-d2)
    elif y1==y2 and m2<m1:
        fine=500*(m1-m2)
    else:
        fine=0
    return fine  
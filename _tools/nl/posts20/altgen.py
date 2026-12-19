KW=["Harga nail art Surabaya","Nail art Surabaya Barat","Harga gel polish","Harga extension kuku","Nail studio Surabaya","Kursus nail art Surabaya","Nail supply Surabaya"]
def alt(first, sums):
    i=KW.index(first); out=[]
    for j,s in enumerate(sums):
        out.append(f"{KW[(i+j*3)%7]} - {s} - Nail Lab Surabaya")
    return out

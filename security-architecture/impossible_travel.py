"""Flag sign-ins that would require faster-than-airliner travel."""
from math import radians,sin,cos,asin,sqrt
def km(a,b):
    la1,lo1,la2,lo2=map(radians,(*a,*b))
    return 12742*asin(sqrt(sin((la2-la1)/2)**2+cos(la1)*cos(la2)*sin((lo2-lo1)/2)**2))
def flags(logins,max_kmh=900):
    out=[]
    for (t1,p1),(t2,p2) in zip(logins,logins[1:]):
        d=km(p1,p2)
        if d>50 and d/max(t2-t1,1e-9)>max_kmh: out.append(t2)
    return out

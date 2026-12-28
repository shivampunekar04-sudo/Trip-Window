"""Inverting comparator. All voltages in V and resistors in ohms."""
from itertools import product
from math import isfinite

def thresholds(ref=1.65, feed=10000, feedback=220000, low=.1, high=3.2, offset=0):
    if not all(map(isfinite,(ref,feed,feedback,low,high,offset))) or min(feed,feedback)<=0 or low>=high:
        raise ValueError("Invalid comparator parameters")
    return tuple(ref+(rail-ref)*feed/(feed+feedback)+offset for rail in (low,high))

def corners(feedback):
    for a,b,c,d in product((-1,1),repeat=4):
        yield thresholds(1.65+.01*a,10000*(1+.01*b),feedback*(1+.01*c),offset=.003*d)

def changes(signal, falling, rising):
    if falling>rising:
        raise ValueError("Reversed thresholds")
    high=True
    for i,v in enumerate(signal):
        if (high and v>rising) or (not high and v<falling):
            high=not high
            yield i,int(high)

def ramp():
    # Two passes through midscale with alternating 40 mV interference.
    return [1.4+.002*min(i,500-i)+.04*(-1)**i for i in range(501)]

def evaluate(r):
    cases=list(corners(r))
    lo,hi=zip(*cases)
    valid=min(lo)>=1.55 and max(lo)<=1.60 and min(hi)>=1.70 and max(hi)<=1.75
    edges=[len(list(changes(ramp(),*pair))) for pair in cases]
    return [r,*[round(x,6) for x in (min(lo),max(lo),min(hi),max(hi))],max(edges),valid]

if __name__=='__main__':
    import csv,sys
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('feedback_ohm fall_min fall_max rise_min rise_max max_edges in_window'.split())
    for k in (100,120,150,180,200,220,240,270,330,390,470,680,1000):
        out.writerow(evaluate(k*1000))

"""Independent, one-sided integer verification of the unlimited growth witnesses.

No floating-point probabilities, matrix construction, tail truncation or numerical
packages. The trial vectors are the published decimals rounded to 18 places.
"""
import csv
from decimal import Decimal
from functools import lru_cache
from math import comb
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"results/cx012"
D=10**18
M=180


def coupling(total):
    """Integer counts out of 2**total equally likely retained allocations."""
    w=[[j,2*comb(total,j)] for j in range(total//2+1,total+1)]
    if not total%2:
        yield total//2,total//2,comb(total,total//2)
    lo,hi=0,len(w)-1
    while lo<hi:
        left,right=w[lo],w[hi]
        n=min(left[1],right[1])
        yield left[0],right[0],n
        left[1]-=n
        right[1]-=n
        lo+=int(left[1]==0)
        hi-=int(right[1]==0)
    if lo==hi and w[lo][1]:
        yield w[lo][0],w[lo][0],w[lo][1]


@lru_cache(None)
def floor_gain(z):
    # z expressed in 1/400 steady template units
    assert z>=0
    a,b=z**12,20000**12
    return (D*(b+19*a))//(10*(a+b))


def verify():
    with (OUT/"witness.tsv").open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    def scaled(key):
        return [int((Decimal(t[key])*D).to_integral_value()) for t in rows]
    v=scaled("decline_v")+[D]*M
    w=scaled("growth_w")+[0]*M
    assert min(v)>=D and min(w[40:M+1])>0 and max(w[:40])==0
    # e^u = 217/183. Both vectors share the same denominator.
    scale=[217**i*183**(2*M-i) for i in range(2*M+1)]
    V=[a*b for a,b in zip(v,scale)]
    W=[a*b for a,b in zip(w,scale)]
    data=[list(coupling(N)) for N in range(2*M+1)]
    for N,items in enumerate(data):
        assert sum((1+(a!=b))*n for a,b,n in items)==2**N
    worst=0
    best=10*D
    for i in range(M+1):
        up=down=0
        # N retained, 2i-N lost. Common denominator 400**(2i).
        for N,items in enumerate(data[:2*i+1]):
            mass=comb(2*i,N)*183**N*34**(2*i-N)
            U=L=0
            for a,b,n in items:
                # a,b are the actual richer counts, not gaps
                centre=50*(a-b)
                small=51*(b-a)
                wide=72*i+centre
                if a==b or wide<=small:
                    for j in (a,N-a) if a==b else (a,N-a,b,N-b):
                        z=300*i+100*j
                        g=floor_gain(z)
                        U+=2*n*(g+1)*V[j]
                        L+=2*n*g*W[j]
                    continue
                for j,off,q1,q2 in ((N-a,centre,small,wide),(a,-centre,small,wide),
                                    (b,centre,wide,small),(N-b,-centre,wide,small)):
                    z=300*i+100*j+off
                    U+=n*(floor_gain(z+q1)+floor_gain(z-q1)+2)*V[j]
                    L+=n*(floor_gain(z+q2)+floor_gain(z-q2))*W[j]
            up+=mass*U
            down+=mass*L
        den=4*400**(2*i)
        worst=max(worst,(up+den*V[i]-1)//(den*V[i]))
        if W[i]:
            best=min(best,down//(den*W[i]))
    # Exterior bound for every i >= 181. Under the tilt j ~ Bin(2i,1/2).
    t=M+1
    numerator=19*39711**t*(D*2**(2*t)+sum(comb(2*t,j)*(v[j]-D) for j in range(M+1)))
    denominator=10*40000**t*2**(2*t)
    outer=(numerator+denominator-1)//denominator
    assert worst<994*D//1000 and outer<512*D//1000 and best>1011*D//1000
    return worst,outer,best


if __name__=="__main__":
    with (OUT/"exact.tsv").open("w") as f:
        print("denominator","upper_internal","upper_exterior","lower_internal",sep="\t",file=f)
        print(D,*verify(),sep="\t",file=f)

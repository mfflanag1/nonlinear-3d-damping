"""Rational aggregation of outward CAP results, independent of TeX arithmetic."""
from fractions import Fraction as R
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def require(ok, why):
    if not ok:
        raise ValueError(why)

def rows(text):
    base = re.findall(r'^(\d+) (\d+)   index (\d+)   tau/1000 (\d+)   error/10\^6 (\d+)$',
                      text, re.M)
    excess = re.findall(r'^(\d+) (\d+)   excess/10\^6 (\d+)   of which movement (\d+)$',
                        text, re.M)
    require(len(base)==len(excess)==7,"incomplete cover")
    for i,(b,e) in enumerate(zip(base,excess)):
        lo,hi,index,t,k = map(int,b)
        a,z,p,c = map(int,e)
        require(a==lo==5050+125*i and z==hi==lo+125 and index==6,"coverage or inertia")
        require(0<c<=p and k>0 and t>0,"invalid upper bound")
        yield hi,t,(k+999)//1000,(p+999)//1000,k,p

def cap(text):
    table = list(rows(text))
    # Include the two-sided symmetric integral and the unpaired one-sided harmonic separately.
    thin = 8*11*4*R(1,10**5)
    require(thin==R('0.00352'),"symmetric integral")
    for edge,a,b,c,_,_ in table:
        t,e,p = (R(v,1000) for v in (a,b,c))
        require(24*R(1,128)**2/9*(1+e/t)<R('.0002'),"interpolation")
        require(101*24*R(1,128)**2/9 < t,"interpolation absorption")
        require(t+e+p+R('.0002')<R('.88'),"compressed margin")
        require(R('1.01')*(t+R(4,3)*e)+p+thin<R('.90'),"full margin")
    return table

def constants():
    pi_lo,pi_hi = R('3.14'),R(22,7)
    k=R('1.0001')
    require(k*R(4,15)/(R(2,3)-2*k/5)<R('1.0003'),"velocity coefficient")
    require(1/(1-R(1,4000))<R('1.0003'),"moment coefficient")
    require(R(15,8)*R('1.0003')/(R('1.414')*pi_lo)<R('.423'),"dyadic mass")
    require(R('.505')**2 < 4*R('.064') and R('.5925')**2 > 4*R('.08775'),"slab endpoints")
    m=1/(1-R('.5925')**2/4/R('.0987'))
    require(m<10 and (k+R(3,2))*m<24,"velocity and angular caps")
    require(R(3,2)*pi_hi*(1+5*R('2.04')/R('.505'))<11**2,"movement")
    require((R('.172')-3)**2<8 and R('.193')**2 > R(1,27),"movement weights")
    require(pi_hi**2<10,"square pi")
    # Elementary scalar exponential checks from lower partial sums.
    for x,y in [(R('2.31'),10),(R('.70'),2),(R(3),10)]:
        a=b=1
        for i in range(1,21):
            a=a*x/i
            b+=a
        require(b>y,"log bound")
    require(8*11*4//2==176,"unpaired pole factor")
    require(pi_hi/2<R('1.6') and R('.53')**2>R('.28'),"square-root caps")
    require(R('.28')*R('.75') < R('.46')**2,"two lifts")
    require(4*pi_hi*R('1.6')**2<36,"trace norm")
    require(R('8.94')**2<80<81,"split")
    require(R('2.8')/64+R('.14')*80+2*R('.53')*R('1.6')*9+
            176*R('1.6')/R('8.94')<60,"D_N")
    require(8*pi_hi<26 and 28+R(28,8)+6<26*R('1.5'),"A_N")
    require(R('17.6')*R('1.6')+R(39,8)<34,"B_N")
    require(884*(R('3.5')+20*R('.70'))/(2**20-60)<R('.015'),"singular threshold")

def forcing_control():
    # A scalar test of the response identity and the sign of the source shear.
    # P=2, T=3, F=4, b=3. Then S=14 and c=-2 admits W=-1.
    for c in (-2,5):
        b=3
        r=(3*R(c-4*b,14)+b)
        gamma=R((2*b+3*c)**2,2**2+9**2)
        require((r==0)==(gamma==0)==(c==-2),"forced fixture")
        if c==-2:
            require(3*R(c+4*b,14)+b != 0,"reversed correction")
            require(3*R(c,14)+b != 0,"omitted correction")

def main():
    text=(ROOT/'verify/cap.log').read_text()
    tex=(ROOT/'paper/main.tex').read_text()
    table=cap(text)
    for row in table:
        require('&'.join(map(str,row)) in re.sub(r'\s+','',tex),"paper table")
    constants()
    forcing_control()
    for changed in (text.replace("index 6","index 5",1),
                    text.replace('5050 5175','5051 5175'),
                    text.replace('280443','350000')):
        try:cap(changed)
        except ValueError:pass
        else:raise ValueError("mutation accepted")
    print("Exact assembly passed on 7 closed slabs.")
    print("Compressed margin 3/25. Full corrected margin 1/10.")
    print("Two-sided pole integral 352/100000. Unpaired pole factor 176.")
    print("Tail D_N <= 60h, h <= 1/64. The actual s_N remains unchecked.")
    print("Rejected a wrong index, a lost endpoint and an oversized excess.")
    print("Scalar controls detected a reversed or omitted source correction.")

if __name__=='__main__':
    main()

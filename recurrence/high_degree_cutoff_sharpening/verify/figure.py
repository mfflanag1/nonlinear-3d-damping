"""Check the printed bounds against both ledgers and plot degree three."""
from pathlib import Path
from fractions import Fraction
import lzma
from check_sums import need, UNIT


def text(bits,key,stem):
    folder=Path('verify/ledger')/str(bits)
    path=folder/f'{stem}{key}.txt'
    if stem=='summary':
        return path.read_text().splitlines()
    return lzma.decompress(path.with_suffix('.txt.xz').read_bytes()).decode().splitlines()


def values(key):
    block=Path('paper/main.tex').read_text().split(r'$\ell$ & Bands')[1].split(r'\bottomrule')[0]
    table=[s.rstrip('\\').split('&') for s in block.splitlines()[1:] if '&' in s]
    need(len(table)==9,'printed table')
    for bits in [160,224]:
        data=text(bits,key,'summary')
        need(len(data)==9,'summary')
        for l,(row,line) in enumerate(zip(table,data),3):
            ll,count,a,b,z=map(int,line.split())
            n=2 if key==150 else 4
            need(row[0].strip()==(str(l) if l<11 else r'$\ge11$') and
                 ll==l and int(row[1])==count,'printed degree')
            need(Fraction(row[n])>Fraction(a,UNIT) and Fraction(row[n+1])>Fraction(b,UNIT),
                 'printed upper bounds')
            if l==3:
                need(Fraction(z,UNIT)>Fraction(-2459 if key==150 else -866,1000),'printed lower')
    z=[list(map(int,s.split()))[2:] for s in text(160,key,'slopes')[:193]]
    t=min(range(193),key=lambda i:min(z[i]))
    need(t==(109 if key==150 else 112),'band for figure')
    raw=text(160,key,'radial')
    b=[]
    for pos in [4,198]:
        row=list(map(int,raw[pos+1+t].split()))
        need(row[0]==t and len(row)==2*len(z[t])-1,'angular row')
        b.append(row[2::2])
    y=[(3*u+5*v)/(8*UNIT) for u,v in zip(*b)]
    need(12<max(y)<18,'plot bounds')
    return y,[v/UNIT for v in z[t]]


def panel(x,y0,y1,ticks,title,tag,models):
    print(r'\begin{scope}[shift={('+str(x)+',0)}]')
    def height(v):
        return (v-y0)*1.94/(y1-y0)
    print(r'\node[anchor=west,font=\small\bfseries] at (-.3,2.35) {'+title+'};')
    for t in ticks:
        y=height(t)
        print(fr'\draw[black!14] (0,{y:.5f}) -- (6.29,{y:.5f});')
        print(fr'\node[anchor=east] at (0,{y:.5f}) {{$ {t} $}};')
    if not tag:
        y=height(11.988)
        print(fr'\draw[densely dashed,black!72] (0,{y:.5f}) -- (6.29,{y:.5f});')
    for i in range(0,11,2):
        print(fr'\node[anchor=north] at ({i*.629:.4f},0) {{$ {i} $}};')
    print(r'\node[anchor=north] at (6.7,0) {$r$};')
    print(r'\draw[black!60] (0,1.94) -- (0,0) -- (6.29,0);')
    for model,color in zip(models,['ink','orange!72!red']):
        v=model[tag]
        print(r'\draw[line width=1pt,'+color+'] plot coordinates {')
        for j in [*range(0,len(v)-1,4),len(v)-1]:
            print(f'({j*.629/128:.5f},{height(v[j]):.5f})')
        print('};')
    print(r'\end{scope}')


if __name__=='__main__':
    models=[values(k) for k in (150,200)]
    print(r'\begin{tikzpicture}[x=1cm,y=1cm,font=\footnotesize]')
    panel(0,0,18,[0,6,12,18],r'Angular coefficient $\mathcal B$',0,models)
    panel(7.98,-3,1,[-3,-2,-1,0,1],r'Radial multiplier $z$',1,models)
    print(r'\end{tikzpicture}')

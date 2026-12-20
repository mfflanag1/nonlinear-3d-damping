"""Generate the explanatory energy diagram used in the paper."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from math import atan2, cos, sin
import sys

c = Canvas(sys.argv[1], pagesize=(478, 101), invariant=1, pageCompression=1)
c.setTitle("Two ways to match the launch energy")
navy = "#13334B"
teal = "#006B60"
ink = "#364A5D"
gold = "#925124"
line = "#CAD5DA"

def text(x,y,s,size=9,color=ink,bold=False):
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    c.setFillColor(HexColor(color))
    c.drawString(x,y,s)

def arrow(x,y,x2,y2,col):
    c.setLineWidth(1.2)
    c.setStrokeColor(HexColor(col))
    c.line(x,y,x2,y2)
    phi = atan2(y2-y,x2-x)
    for d in (-.57,.57):
        c.line(x2,y2,x2-5*cos(phi+d),y2-5*sin(phi+d))

def point(x,y,col):
    c.setFillColor(HexColor(col))
    c.circle(x,y,3.3,fill=1,stroke=0)

text(0,90,"ENERGY AT FIXED MASS",8.2,navy,True)
text(368,90,"LAUNCH ENERGY",8.2,navy,True)
c.setStrokeColor(HexColor(line))
c.setLineWidth(.6)
c.line(0,84,477,84)
c.setDash(2,2)
c.line(112,12,112,78)
c.line(360,12,360,78)
c.setDash()
text(0,46,"Sorted equilibrium",10.2,navy,True)
text(0,33,"Lowest energy",9)
point(112,46,navy)
arrow(116,48,150,66,teal)
arrow(151,66,355,66,teal)
text(166,70,"Vary the angular momentum dependence",8.9,teal)
point(360,66,teal)
text(369,64,"All heights match",10,teal,True)
text(369,52,"Continuous equilibrium",8.8)
arrow(116,44,150,22,gold)
arrow(151,22,253,22,gold)
point(258,22,gold)
arrow(263,22,355,22,gold)
point(360,22,gold)
text(159,26,"Vary, then smooth",8.7,gold)
text(263,26,"Dilate to match",8.7,gold)
text(369,21,"Strict convex loss",10,gold,True)
text(369,9,"Classical equilibrium",8.8)
c.showPage()
c.save()

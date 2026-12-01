# -*- coding: utf-8 -*-
def g(*v): return "\n".join(str(x) for x in v)
E=[]
def line(lay,x1,y1,x2,y2): E.append(g(0,"LINE",8,lay,10,x1,20,y1,11,x2,21,y2))
def arc(lay,cx,cy,r,a1,a2): E.append(g(0,"ARC",8,lay,10,cx,20,cy,40,r,50,a1,51,a2))
def solid(lay,p):
    q=p+[p[-1]]
    E.append(g(0,"SOLID",8,lay,10,q[0][0],20,q[0][1],11,q[1][0],21,q[1][1],12,q[2][0],22,q[2][1],13,q[3][0],23,q[3][1]))
def text(lay,x,y,h,s,c=False):
    t=g(0,"TEXT",8,lay,10,x,20,y,40,h,1,s)
    if c: t+="\n"+g(72,1,73,2,11,x,21,y,31,y)
    E.append(t)
def arrow(lay,x,y,dx,dy):
    solid(lay,[(x,y),(x+dx-1.5*dy/2.5,y+dy+1.5*dx/2.5),(x+dx+1.5*dy/2.5,y+dy-1.5*dx/2.5),(x,y)])
def dim_h(lay,x1,x2,yd,yp,s):
    line(lay,x1,yp,x1,yd+4); line(lay,x2,yp,x2,yd+4); line(lay,x1,yd,x2,yd)
    arrow(lay,x1,yd,5,0); arrow(lay,x2,yd,-5,0); text(lay,(x1+x2)/2,yd+3,10,s,True)
def dim_v(lay,y1,y2,xd,xp,s):
    line(lay,xp,y1,xd-4,y1); line(lay,xp,y2,xd-4,y2); line(lay,xd,y1,xd,y2)
    arrow(lay,xd,y1,0,-5); arrow(lay,xd,y2,0,5); text(lay,xd+3,(y1+y2)/2,10,s)
def tables():
    t=g(0,"SECTION",2,"TABLES")+"\n"+g(0,"TABLE",2,"LTYPE",70,3)
    t+="\n"+g(0,"LTYPE",2,"CONTINUOUS",70,0,3,"Solid line",72,65,73,0,40,0.0)
    t+="\n"+g(0,"LTYPE",2,"AXES",70,0,3,"__ _ __ _",72,65,73,4,40,2.5,49,1.75,49,-0.25,49,0.25,49,-0.25)
    t+="\n0\nENDTAB\n"+g(0,"TABLE",2,"LAYER",70,3)
    for n,c,lt in [("CONTOUR",7,"CONTINUOUS"),("AXES",1,"AXES"),("COTES",3,"CONTINUOUS")]:
        t+="\n"+g(0,"LAYER",2,n,70,0,62,c,6,lt)
    t+="\n0\nENDTAB\n"+g(0,"TABLE",2,"STYLE",70,1)+"\n"+g(0,"STYLE",2,"STANDARD",70,0,40,0.0,41,1.0,50,0.0,71,0,42,2.5,3,"txt")
    return t+"\n0\nENDTAB\n0\nENDSEC"
def fichier(x0,y0,x1,y1):
    h=g(0,"SECTION",2,"HEADER")+"\n"+g(9,"$ACADVER",1,"AC1009")+"\n"+g(9,"$INSUNITS",70,4)
    h+="\n"+g(9,"$EXTMIN",10,x0,20,y0,30,0.0)+"\n"+g(9,"$EXTMAX",10,x1,20,y1,30,0.0)+"\n0\nENDSEC"
    return h+"\n"+tables()+"\n"+g(0,"SECTION",2,"ENTITIES")+"\n"+"\n".join(E)+"\n0\nENDSEC\n0\nEOF\n"

# ===== DEVELOPPE : 194.3 x 2000 - axes replis 27.6 / 90.7 / 168.8 =====
W,H=194.3,2000.0
line("CONTOUR",0,0,W,0); line("CONTOUR",W,0,W,H); line("CONTOUR",W,H,0,H); line("CONTOUR",0,H,0,0)
for x,lbl in [(27.6,"RETOUR 1"),(90.7,"RETOUR 2"),(168.8,"RETOUR 3")]:
    line("AXES",x,-12,x,H+12); text("AXES",x+4,H+16,12,lbl+" axe"); text("AXES",x+4,-20,10,"%.1f"%x)
dim_h("COTES",0,W,-50,0,"194")
dim_v("COTES",0,H,-60,0,"2000")
text("COTES",0,H+60,12,"PROFIL ACCORDEON e=3 - L=2000 - DEVELOPPE 194 x 2000 - V25 - r=3 - k=0.42")
text("COTES",0,H+42,12,"AMES : 20 (releve, int.) / 48 = 45+3 jeu (tombe) / 63 (int., tombe) / 18 (tombe) - 3 RETOURS 180 deg")
text("COTES",0,H+24,12,"DEVELOPPE = (17+1.5)+(45)+(60)+(15+1.5) + 3 x 18.1 = 194.3 mm")
open("/workspace/tolerie/developpe_profil_194x2000.dxf","w").write(fichier(-130,-80,290,H+100))

# ===== VUE PLIEE (coupe) =====
E.clear()
line("CONTOUR",0,0,0,20)
arc("CONTOUR",6,20,6,0,180)
line("CONTOUR",12,20,12,-28)
arc("CONTOUR",15,-28,3,180,360)
line("CONTOUR",18,-28,18,35)
arc("CONTOUR",24,35,6,0,180)
line("CONTOUR",30,35,30,17); line("CONTOUR",30,17,27,17)
line("CONTOUR",27,17,27,35)
arc("CONTOUR",24,35,3,180,360)
line("CONTOUR",21,35,21,-28)
arc("CONTOUR",15,-28,6,180,360)
line("CONTOUR",9,-28,9,20)
arc("CONTOUR",6,20,3,0,180)
line("CONTOUR",3,20,3,0); line("CONTOUR",3,0,0,0)
dim_v("COTES",0,20,-25,0,"20")            # int. bord releve
dim_v("COTES",20,-28,-48,9,"48")          # 45 + 3 jeu
dim_v("COTES",-28,35,42,21,"63")          # int.
dim_v("COTES",35,17,52,30,"18")           # int. fin
dim_h("COTES",0,30,50,26,"30")
text("COTES",40,8,10,"e = 3"); line("COTES",33,25,40,8)
text("COTES",-95,-45,12,"PROFIL ACCORDEON e=3 - L = 2000 mm")
text("COTES",-95,-60,12,"AMES 20 / 45+3 JEU / 63 / 18 - COTES INTERIEURES")
text("COTES",-95,-75,12,"3 RETOURS 180 deg - r = 3 - V25 - ORDRE : R1 -> R2 -> R3")
open("/workspace/tolerie/vue_pliee_profil.dxf","w").write(fichier(-140,-95,120,70))
print("OK")

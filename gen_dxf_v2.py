# -*- coding: utf-8 -*-
def g(*vals): return "\n".join(str(v) for v in vals)

E = []
def line(lay,x1,y1,x2,y2): E.append(g(0,"LINE",8,lay,10,x1,20,y1,11,x2,21,y2))
def arc(lay,cx,cy,r,a1,a2): E.append(g(0,"ARC",8,lay,10,cx,20,cy,40,r,50,a1,51,a2))
def solid(lay,p): 
    v = p+[p[-1]]
    E.append(g(0,"SOLID",8,lay,10,v[0][0],20,v[0][1],11,v[1][0],21,v[1][1],12,v[2][0],22,v[2][1],13,v[3][0],23,v[3][1]))
def text(lay,x,y,h,s,c=False):
    t = g(0,"TEXT",8,lay,10,x,20,y,40,h,1,s)
    if c: t += "\n" + g(72,1,73,2,11,x,21,y,31,y)
    E.append(t)
def arrow(lay,x,y,dx,dy):  # pointe en (x,y), corps vers (dx,dy)
    solid(lay,[(x,y),(x+dx-1.5*dy/2.5,y+dy+1.5*dx/2.5),(x+dx+1.5*dy/2.5,y+dy-1.5*dx/2.5),(x,y)])
def dim_h(lay,x1,x2,yd,yp,s):
    line(lay,x1,yp,x1,yd+4); line(lay,x2,yp,x2,yd+4)
    line(lay,x1,yd,x2,yd)
    arrow(lay,x1,yd,5,0); arrow(lay,x2,yd,-5,0)
    text(lay,(x1+x2)/2,yd+3,12,s,True)
def dim_v(lay,y1,y2,xd,xp,s):
    line(lay,xp,y1,xd-4,y1); line(lay,xp,y2,xd-4,y2)
    line(lay,xd,y1,xd,y2)
    arrow(lay,xd,y1,0,-5); arrow(lay,xd,y2,0,5)
    text(lay,xd+4,(y1+y2)/2,12,s,True)

def tables():
    t  = g(0,"SECTION",2,"TABLES")
    t += "\n"+g(0,"TABLE",2,"LTYPE",70,3)
    t += "\n"+g(0,"LTYPE",2,"CONTINUOUS",70,0,3,"Solid line",72,65,73,0,40,0.0)
    t += "\n"+g(0,"LTYPE",2,"AXES",70,0,3,"__ _ __ _",72,65,73,4,40,2.5,49,1.75,49,-0.25,49,0.25,49,-0.25)
    t += "\n"+g(0,"LTYPE",2,"HIDDEN",70,0,3,"_ _ _ _",72,65,73,2,40,3.0,49,2.0,49,-1.0)
    t += "\n0\nENDTAB\n"+g(0,"TABLE",2,"LAYER",70,4)
    for n,c,lt in [("CONTOUR",7,"CONTINUOUS"),("AXES",1,"AXES"),("COTES",3,"CONTINUOUS"),("PORTE",8,"HIDDEN")]:
        t += "\n"+g(0,"LAYER",2,n,70,0,62,c,6,lt)
    t += "\n0\nENDTAB\n"+g(0,"TABLE",2,"STYLE",70,1)
    t += "\n"+g(0,"STYLE",2,"STANDARD",70,0,40,0.0,41,1.0,50,0.0,71,0,42,2.5,3,"txt")
    t += "\n0\nENDTAB\n0\nENDSEC"
    return t

def fichier(xmin,ymin,xmax,ymax):
    h  = g(0,"SECTION",2,"HEADER")
    h += "\n"+g(9,"$ACADVER",1,"AC1009")
    h += "\n"+g(9,"$INSUNITS",70,4)
    h += "\n"+g(9,"$EXTMIN",10,xmin,20,ymin,30,0.0)
    h += "\n"+g(9,"$EXTMAX",10,xmax,20,ymax,30,0.0)
    h += "\n0\nENDSEC"
    return h + "\n" + tables() + "\n" + g(0,"SECTION",2,"ENTITIES") + "\n" + "\n".join(E) + "\n0\nENDSEC\n0\nEOF\n"

# ============ FICHIER 1 : DEVELOPPE ============
W,H = 992.2, 2023.0
line("CONTOUR",0,0,W,0); line("CONTOUR",W,0,W,H); line("CONTOUR",W,H,0,H); line("CONTOUR",0,H,0,0)
for x,lbl in [(36.2,"PLI 3"),(941.6,"PLI 2"),(979.0,"PLI 1")]:
    line("AXES",x,-12,x,H+12)
    text("AXES",x+4,H+16,14,lbl+" axe")
    text("AXES",x+4,-20,12,"%.1f"%x)
dim_h("COTES",0,W,-60,0,"992")
dim_v("COTES",0,H,-70,0,"2023")
text("COTES",0,H+70,14,"DEVELOPPE : 992 x 2023 - ACIER e=2 - MATRICE V12 - r=2 - k=0.40")
text("COTES",0,H+50,14,"RETOUR DROIT +15 / CHANT GAUCHE -3 (fin a -3 du plan dos) - 3 PLIS 90 deg VERS LE DOS")
text("COTES",0,H+30,14,"ORDRE DE PLIAGE : P2 -> P3 -> P1 - AXES DE PLI EN TRAIT MIXTE (calque AXES)")
open("/workspace/tolerie/developpe_porte_992x2023.dxf","w").write(fichier(-140,-90,1120,H+120))

# ============ FICHIER 2 : VUE PLIEE COTEE ============
E.clear()
# contour tôle (extérieur puis intérieur) avec 3 plis r=2
line("CONTOUR",0,-38,0,-3);        arc("CONTOUR",3,-3,3,90,180)
line("CONTOUR",3,0,908,0);         arc("CONTOUR",908,-3,3,0,90)
line("CONTOUR",911,-3,911,-38);    arc("CONTOUR",908,-38,3,270,360)
line("CONTOUR",908,-41,896,-41);   line("CONTOUR",896,-41,896,-39)
line("CONTOUR",896,-39,908,-39);   arc("CONTOUR",908,-38,1,270,360)
line("CONTOUR",909,-38,909,-3);    arc("CONTOUR",908,-3,1,0,90)
line("CONTOUR",908,-2,3,-2);       arc("CONTOUR",3,-3,1,90,180)
line("CONTOUR",2,-3,2,-38);        line("CONTOUR",2,-38,0,-38)
# porte en référence (traits cachés)
line("PORTE",2,0,909,0); line("PORTE",2,-41,909,-41)
line("PORTE",2,0,2,-41); line("PORTE",909,0,909,-41)
# cotes
dim_h("COTES",0,909,20,0,"909")          # face avant
dim_v("COTES",0,-41,945,912,"41")        # épaisseur porte
dim_h("COTES",896,911,-60,-42,"15")      # retour sur face arriere
dim_v("COTES",0,-38,-45,-3,"38")         # chant gauche
dim_v("COTES",-38,-41,-45,-3,"3")        # arret a -3 du plan dos
# repères
line("COTES",300,-1,340,6)
text("COTES",300,6,10,"e = 2")
text("COTES",600,-48,10,"FIN A -3 DU PLAN DOS")
text("COTES",860,-70,10,"RETOUR +15 SUR FACE ARRIERE (VERS L'INTERIEUR)")
text("COTES",0,45,14,"VUE PLIEE - COUPE HORIZONTALE - ACIER e=2 - MATRICE V12 - r=2 - k=0.40 - RETOUR A DROITE REPLYE SUR LE DOS VERS L INTERIEUR")
text("COTES",0,62,14,"3 PLIS 90 deg VERS LE DOS - ORDRE : P2 -> P3 -> P1")
open("/workspace/tolerie/vue_pliee_porte.dxf","w").write(fichier(-120,-100,1010,90))
print("OK")

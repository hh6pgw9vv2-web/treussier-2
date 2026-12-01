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
    arrow(lay,x1,yd,5,0); arrow(lay,x2,yd,-5,0); text(lay,(x1+x2)/2,yd+3,12,s,True)
def dim_v(lay,y1,y2,xd,xp,s):
    line(lay,xp,y1,xd-4,y1); line(lay,xp,y2,xd-4,y2); line(lay,xd,y1,xd,y2)
    arrow(lay,xd,y1,0,-5); arrow(lay,xd,y2,0,5); text(lay,xd+4,(y1+y2)/2,12,s,True)
def tables():
    t=g(0,"SECTION",2,"TABLES")+"\n"+g(0,"TABLE",2,"LTYPE",70,3)
    t+="\n"+g(0,"LTYPE",2,"CONTINUOUS",70,0,3,"Solid line",72,65,73,0,40,0.0)
    t+="\n"+g(0,"LTYPE",2,"AXES",70,0,3,"__ _ __ _",72,65,73,4,40,2.5,49,1.75,49,-0.25,49,0.25,49,-0.25)
    t+="\n"+g(0,"LTYPE",2,"HIDDEN",70,0,3,"_ _ _ _",72,65,73,2,40,3.0,49,2.0,49,-1.0)
    t+="\n0\nENDTAB\n"+g(0,"TABLE",2,"LAYER",70,4)
    for n,c,lt in [("CONTOUR",7,"CONTINUOUS"),("AXES",1,"AXES"),("COTES",3,"CONTINUOUS"),("PORTE",8,"HIDDEN")]:
        t+="\n"+g(0,"LAYER",2,n,70,0,62,c,6,lt)
    t+="\n0\nENDTAB\n"+g(0,"TABLE",2,"STYLE",70,1)+"\n"+g(0,"STYLE",2,"STANDARD",70,0,40,0.0,41,1.0,50,0.0,71,0,42,2.5,3,"txt")
    return t+"\n0\nENDTAB\n0\nENDSEC"
def fichier(x0,y0,x1,y1):
    h=g(0,"SECTION",2,"HEADER")+"\n"+g(9,"$ACADVER",1,"AC1009")+"\n"+g(9,"$INSUNITS",70,4)
    h+="\n"+g(9,"$EXTMIN",10,x0,20,y0,30,0.0)+"\n"+g(9,"$EXTMAX",10,x1,20,y1,30,0.0)+"\n0\nENDSEC"
    return h+"\n"+tables()+"\n"+g(0,"SECTION",2,"ENTITIES")+"\n"+"\n".join(E)+"\n0\nENDSEC\n0\nEOF\n"

# ===== DEVELOPPE : 1000.2 x 2023, axes 38.2 / 943.6 / 985.0 depuis la gauche =====
W,H=1000.2,2023.0
line("CONTOUR",0,0,W,0); line("CONTOUR",W,0,W,H); line("CONTOUR",W,H,0,H); line("CONTOUR",0,H,0,0)
for x,lbl in [(38.2,"PLI 1"),(943.6,"PLI 2"),(985.0,"PLI 3")]:
    line("AXES",x,-12,x,H+12); text("AXES",x+4,H+16,14,lbl+" axe"); text("AXES",x+4,-20,12,"%.1f"%x)
dim_h("COTES",0,W,-60,0,"1000")
dim_v("COTES",0,H,-70,0,"2023")
text("COTES",0,H+70,14,"DEVELOPPE : 1000 x 2023 - ACIER e=2 - MATRICE V12 - r=2 - k=0.40")
text("COTES",0,H+50,14,"41 ET 15 COTES INTERIEURES - CHANT GAUCHE -3 DU PLAN DOS - 3 PLIS 90 deg VERS LE DOS")
text("COTES",0,H+30,14,"ORDRE DE PLIAGE : P1 -> P3 -> P2 - AXES EN TRAIT MIXTE (calque AXES)")
open("/workspace/tolerie/developpe_porte_1000x2023.dxf","w").write(fichier(-140,-90,1130,H+120))

# ===== VUE PLIEE : 41 et 15 INTERIEURS, r_int=2 =====
E.clear()
line("CONTOUR",0,-40,0,-4);      arc("CONTOUR",4,-4,4,90,180)     # chant gauche ext + pli
line("CONTOUR",4,0,905,0);       arc("CONTOUR",905,-4,4,0,90)     # face ext + pli droit
line("CONTOUR",909,-4,909,-41);  arc("CONTOUR",905,-41,4,270,360) # chant droit ext + pli retour
line("CONTOUR",905,-45,892,-45); line("CONTOUR",892,-45,892,-43)  # retour ext + fin
line("CONTOUR",892,-43,905,-43); arc("CONTOUR",905,-41,2,270,360) # retour int
line("CONTOUR",907,-41,907,-4);  arc("CONTOUR",905,-4,2,0,90)     # chant droit int
line("CONTOUR",905,-2,4,-2);     arc("CONTOUR",4,-4,2,90,180)     # face int
line("CONTOUR",2,-4,2,-40);      line("CONTOUR",2,-40,0,-40)      # chant gauche int + fin
line("PORTE",2,-2,907,-2); line("PORTE",2,-43,907,-43)
line("PORTE",2,-2,2,-43);  line("PORTE",907,-2,907,-43)
dim_h("COTES",0,909,20,0,"909")
dim_v("COTES",-2,-43,940,911,"41")     # interieur
dim_h("COTES",892,907,-62,-43,"15")    # interieur retour
dim_v("COTES",0,-40,-45,-2,"38")
dim_v("COTES",-40,-43,-45,-2,"3")
dim_v("COTES",0,-45,975,911,"45")
text("COTES",300,8,10,"e = 2"); line("COTES",280,-1,300,8)
text("COTES",600,-52,10,"COTES 41 ET 15 INTERIEURES")
text("COTES",600,-70,10,"CHANT GAUCHE : FIN A -3 DU PLAN DOS")
text("COTES",0,45,14,"VUE PLIEE - COUPE HORIZONTALE - ACIER e=2 - V12 - r=2 - k=0.40")
text("COTES",0,62,14,"RETOUR +15 A DROITE REPLIE SUR LE DOS VERS L INTERIEUR - 3 PLIS 90 deg - ORDRE P1 -> P3 -> P2")
open("/workspace/tolerie/vue_pliee_porte.dxf","w").write(fichier(-120,-100,1040,90))
print("OK")

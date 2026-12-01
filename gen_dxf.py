W = 992.2   # développé (mm)
H = 2023.0  # hauteur (mm)
T = 2.0
# axes depuis bord GAUCHE du blank
AXES = [(36.2, "PLI 3 axe"), (941.6, "PLI 2 axe"), (979.0, "PLI 1 axe")]

def l(t): return "\n".join(str(x) for x in t)

ent = []
def line(layer, x1, y1, x2, y2):
    ent.append(l([0,"LINE",8,layer,10,x1,20,y1,11,x2,21,y2]))
def text(layer, x, y, h, s):
    ent.append(l([0,"TEXT",8,layer,10,x,20,y,40,h,1,s]))

# contour
line("CONTOUR", 0,0, W,0); line("CONTOUR", W,0, W,H)
line("CONTOUR", W,H, 0,H); line("CONTOUR", 0,H, 0,0)
# axes (trait mixte) débordant de 10 mm
for x, lbl in AXES:
    line("AXES", x, -10, x, H+10)
    text("AXES", x+3, H+8, 12, lbl)
    text("AXES", x+3, -25, 10, f"{x:.1f}")
# cotes principales (textes)
text("COTES", W/2-40, -55, 15, "992")
line("COTES", 0,-45, W,-45)
line("COTES", 0,-50, 0,-40); line("COTES", W,-50, W,-40)
text("COTES", -120, H/2, 15, "2023")
line("COTES", -110,0, -110,H)
line("COTES", -115,0, -105,0); line("COTES", -115,H, -105,H)
text("COTES", W/2-120, H/2+40, 12, "DEVELOPPE : 992 x 2023 - ACIER e=2 - V12 - r=2 - k=0.40")
text("COTES", W/2-120, H/2+20, 12, "RETOUR DROIT +15 / CHANT GAUCHE -3 / 3 PLIS 90deg VERS LE DOS")
text("COTES", W/2-120, H/2, 12, "SENS PLIAGE : P2 -> P3 -> P1")

dxf = "0\nSECTION\n2\nHEADER\n9\n$ACADVER\n1\nAC1009\n0\nENDSEC\n"
dxf += "0\nSECTION\n2\nTABLES\n0\nTABLE\n2\nLTYPE\n70\n1\n"
dxf += l([0,"LTYPE",2,"AXES",70,64,3,"Trait mixte",72,65,73,4,40,2.5,
          49,1.75,49,-0.25,49,0.25,49,-0.25]) + "\n0\nENDTAB\n"
dxf += "0\nTABLE\n2\nLAYER\n70\n3\n"
dxf += l([0,"LAYER",2,"CONTOUR",70,64,62,7,6,"CONTINUOUS"]) + "\n"
dxf += l([0,"LAYER",2,"AXES",70,64,62,1,6,"AXES"]) + "\n"
dxf += l([0,"LAYER",2,"COTES",70,64,62,3,6,"CONTINUOUS"]) + "\n0\nENDTAB\n0\nENDSEC\n"
dxf += "0\nSECTION\n2\nENTITIES\n" + "\n".join(ent) + "\n0\nENDSEC\n0\nEOF\n"

open("/workspace/tolerie/developpe_porte_992x2023.dxf","w").write(dxf)
print("OK, taille:", len(dxf))

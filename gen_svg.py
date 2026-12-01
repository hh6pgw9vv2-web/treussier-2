# -*- coding: utf-8 -*-
W, H = 992.2, 2023.0
AXES = [(36.2, "PLI 3 axe"), (941.6, "PLI 2 axe"), (979.0, "PLI 1 axe")]

def esc(s): return s.replace("&","&amp;").replace("<","&lt;")

# ---- SVG 1 : plan developpe ----
m = 120  # marge pour cotes
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-m} {-m} {W+2*m} {H+2*m}" font-family="monospace">',
       f'<title>Developpe porte 992 x 2023</title>',
       '<rect x="0" y="0" width="992.2" height="2023" fill="none" stroke="black" stroke-width="0.8"/>']
for x, lbl in AXES:
    svg.append(f'<line x1="{x}" y1="-12" x2="{x}" y2="{H+12}" stroke="red" stroke-width="0.5" stroke-dasharray="14,3,3,3"/>')
    svg.append(f'<text x="{x+4}" y="-16" font-size="14" fill="red">{lbl}</text>')
    svg.append(f'<text x="{x+4}" y="{H+30}" font-size="14" fill="red">{x:.1f} mm du bord gauche</text>')
# cote largeur
svg.append(f'<line x1="0" y1="{H+55}" x2="{W}" y2="{H+55}" stroke="black" stroke-width="0.5"/>')
svg.append(f'<line x1="0" y1="{H+48}" x2="0" y2="{H+62}" stroke="black" stroke-width="0.5"/>')
svg.append(f'<line x1="{W}" y1="{H+48}" x2="{W}" y2="{H+62}" stroke="black" stroke-width="0.5"/>')
svg.append(f'<text x="{W/2-40}" y="{H+50}" font-size="18">992</text>')
# cote hauteur
svg.append(f'<line x1="-60" y1="0" x2="-60" y2="{H}" stroke="black" stroke-width="0.5"/>')
svg.append(f'<line x1="-67" y1="0" x2="-53" y2="0" stroke="black" stroke-width="0.5"/>')
svg.append(f'<line x1="-67" y1="{H}" x2="-53" y2="{H}" stroke="black" stroke-width="0.5"/>')
svg.append(f'<text x="-55" y="{H/2}" font-size="18" transform="rotate(-90 -55 {H/2})" text-anchor="middle">2023</text>')
# cartouche
svg.append('<text x="0" y="-70" font-size="16">DEVELOPPE PORTE : 992 x 2023 - ACIER e=2 - MATRICE V12 - r=2 - k=0.40</text>')
svg.append('<text x="0" y="-92" font-size="16">RETOUR DROIT +15 / CHANT GAUCHE -3 (fin a -3 du plan dos) / 3 PLIS 90 deg vers le dos</text>')
svg.append('<text x="0" y="-114" font-size="16">ORDRE DE PLIAGE : P2 - P3 - P1 / AXES EN TRAIT MIXTE ROUGE</text>')
svg.append('</svg>')
open('/workspace/tolerie/developpe_porte_992x2023.svg','w').write("\n".join(svg))

# ---- SVG 2 : coupe pliee (echelle 1:4 -> /4) ----
s = 4.0
def X(v): return round(v/s, 2)
fx, fy = X(200), X(60)          # origine face (coin gauche avant)
w9, d41, r15, d38 = X(909), X(41), X(15), X(38)
svg2 = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="120 80 260 70" font-family="monospace">',
        '<title>Coupe pliee - tole sur porte</title>',
        f'<line x1="{fx}" y1="{fy}" x2="{fx+w9}" y2="{fy}" stroke="black" stroke-width="2"/>',
        f'<line x1="{fx+w9}" y1="{fy}" x2="{fx+w9}" y2="{fy+d41}" stroke="black" stroke-width="2"/>',
        f'<line x1="{fx+w9-2}" y1="{fy+d41}" x2="{fx+w9-2-r15}" y2="{fy+d41}" stroke="black" stroke-width="2"/>',
        f'<line x1="{fx}" y1="{fy}" x2="{fx}" y2="{fy+d38}" stroke="black" stroke-width="2"/>',
        f'<text x="{fx+w9/2-60}" y="{fy-12}" font-size="8">FACE AVANT 909</text>',
        f'<text x="{fx+w9+6}" y="{fy+d41/2}" font-size="8">CHANT DROIT 41</text>',
        f'<text x="{fx+w9-80}" y="{fy+d41-10}" font-size="8">RETOUR +15 sur face arrière (vers l interieur)</text>',
        f'<text x="{fx-70}" y="{fy+d38/2}" font-size="8">CHANT GAUCHE 38 (41-3)</text>',
        f'<text x="{fx}" y="{fy+d41+30}" font-size="8">ACIER e = 2 - 3 PLIS 90 deg - r approx 2 (V12)</text>']
svg2.append('</svg>')
open('/workspace/tolerie/coupe_pliee_porte.svg','w').write("\n".join(svg2))
print("SVG OK")

# Tôle sur porte — développé et pliage

## Données
| Donnée | Valeur |
|---|---|
| Hauteur porte | 2023 mm |
| Largeur face | 909 mm |
| Épaisseur porte | 41 mm |
| Retour chant droit | +15 mm (rabat sur le dos) |
| Chant gauche | −3 mm (fin de tôle 3 mm avant le plan dos → enroulement 38 mm) |
| Acier | e = 2 mm |
| Matrice | V12 |

## Calcul du développé
- Rayon intérieur : r ≈ 0,16 × V = 2 mm — K-factor k = 0,40
- Pliage (bend allowance) : π/2 × (r + k·t) = 4,40 mm/pli
- Déduction de pli : 2 × (r + t) − BA = 3,60 mm/pli
- Chaîne hors-tout : 15 + 41 + 909 + 38 = 1003 mm
- **Développé = 1003 − 3 × 3,60 = 992,2 mm → blank 992 × 2023 mm**

## Axes de pli (depuis le bord gauche du blank)
| Pli | Position |
|---|---|
| Pli 3 (face / chant gauche) | 36,2 mm |
| Pli 2 (chant droit / face) | 941,6 mm |
| Pli 1 (retour / chant droit) | 979,0 mm |

Ordre de pliage conseillé : P2 → P3 → P1. Les 3 plis à 90° dans le même sens (vers le dos).

Contrôle après pliage : retour droit 15 ✓ · chant droit 41 ✓ · face 909 ✓ · chant gauche 38 = 41 − 3 ✓

## Fichiers
- `developpe_porte_992x2023.dxf` — plan développé (AutoCAD R12), calques CONTOUR / AXES (trait mixte) / COTES ; ouvrir dans AutoCAD puis « Enregistrer sous → .dwg » si besoin
- `developpe_porte_992x2023.svg` — plan développé coté
- `coupe_pliee_porte.svg` — vue pliée en coupe
- `gen_dxf.py` / `gen_svg.py` — scripts de génération (modifier les paramètres puis relancer)

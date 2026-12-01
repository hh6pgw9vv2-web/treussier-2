# Tôle sur porte — développé et pliage (version 2 : cotes intérieures)

## Données
| Donnée | Valeur |
|---|---|
| Hauteur porte | 2023 mm |
| Largeur face | 909 mm |
| **41 mm** | **cote INTÉRIEURE** du chant droit (hors-tout 45 mm) |
| **Retour +15 mm** | **cote INTÉRIEURE**, côté droit, replié sur le dos vers l'intérieur (hors-tout 17 mm) |
| Chant gauche | −3 mm (fin de tôle 3 mm avant le plan dos de la porte) |
| Acier | e = 2 mm |
| Matrice | V12, r intérieur ≈ 2 mm, k = 0,40 |

## Calcul du développé
- Pliage (BA) = π/2 × (r + k·t) = 4,40 mm/pli · Déduction (BD) = 2×(r+t) − BA = 3,60 mm/pli
- Chaîne hors-tout : 40 (chant gauche) + 909 (face) + 45 (41 int. + 2×e) + 17 (15 int. + e) = 1011 mm
- **Développé = 1011 − 3 × 3,60 = 1000,2 mm → blank 1000 × 2023 mm**

## Axes de pli (depuis le bord gauche du blank)
| Pli | Position |
|---|---|
| Pli 1 (chant gauche / face) | 38,2 mm |
| Pli 2 (face / chant droit) | 943,6 mm |
| Pli 3 (chant droit / retour) | 985,0 mm (soit 15,2 mm du bord droit) |

Ordre de pliage : P1 → P3 → P2 (le retour en dernier). 3 plis à 90° vers le dos.

Contrôle après pliage : 41 intérieur ✓ · 15 intérieur ✓ · face 909 ✓ · chant gauche −3 du plan dos ✓

## Fichiers
- `developpe_porte_1000x2023.dxf` — plan développé (R12), axes de pli en trait mixte
- `vue_pliee_porte.dxf` — vue pliée cotée en coupe (41 et 15 cotés à l'intérieur)
- `developpe_porte_992x2023.svg` / `coupe_pliee_porte.svg` — dessins SVG
- `gen_dxf_v3.py` — script de génération

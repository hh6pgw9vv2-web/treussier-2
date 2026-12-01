# Profil accordéon plié — e = 3 mm, L = 2000 mm

## Lecture retenue (plis qui se suivent)
| Segment (âme) | Cote | Type |
|---|---|---|
| Âme 1 | 20 mm (cote intérieure) | bord relevé |
| Âme 2 | 45 + 3 de jeu = 48 mm | bord tombé |
| Âme 3 | 63 mm (cote intérieure) | bord tombé |
| Âme 4 | 18 mm | bord tombé (fin) |

Les 4 âmes sont reliées directement par **3 replis à 180°** (r intérieur = 3 = e, outil à repli ; V25 conseillé).

## Calcul du développé (t = 3, k = 0,42)
- Pliage d'un repli 180° : BA = π × (r_cl + k·t) = π × (4,5 + 1,26) = **18,1 mm/repli**
- Plats (ligne neutre) : 18,5 + 45 + 60 + 16,5 = 140 mm
- **Développé = 140 + 3 × 18,1 = 194,3 mm → blank 194 × 2000 mm**
- Sensibilité : r = 0 → 178 mm ; r = 4 → 198 mm. Pli d'essai conseillé.

## Axes des replis (depuis le bord gauche du blank)
| Repli | Position |
|---|---|
| Retour 1 | 27,6 mm |
| Retour 2 | 90,7 mm |
| Retour 3 | 168,8 mm (25,5 mm du bord droit) |

Ordre de pliage : R1 → R2 → R3 (deux plis à 90° successifs par repli sur presse plieuse).

## Fichiers
- `developpe_profil_194x2000.dxf` — développé coté, axes en trait mixte
- `vue_pliee_profil.dxf` — coupe du profil plié cotée (20 / 48 / 63 / 18 intérieures, hors-tout 30)

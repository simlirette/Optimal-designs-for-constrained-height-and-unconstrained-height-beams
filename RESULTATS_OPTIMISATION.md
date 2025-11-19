# PROJET 2 - MEC423 - RÉSULTATS D'OPTIMISATION

**Équipe 10, Groupe 2 (MEC423-02)**

Données : L1 = 20 m, W1 = 480 kN

---

## DONNÉES DU PROBLÈME

### Paramètres de l'équipe
- **Poutre 1** : L₁ = 20 m, W₁ = 480 kN
- **Poutre 2** : L₂ = 4×L₁ = 80 m, W₂ = 2×W₁ = 960 kN

### Propriétés du matériau (Acier standard)
- Module d'élasticité : E = 200 000 MPa
- Masse volumique : ρ = 7850 kg/m³
- Accélération gravitationnelle : g = 9,81 m/s²

### Critères de conception
1. **Déflexion** : |U_Y|_permis ≤ L/120
2. **Contrainte** : |σ_flexion|_permise ≤ 230 MPa
3. **Flambage** : f_s (facteur de sécurité) ≥ 2

### Géométrie de la section en I
- b = h/2 (largeur des semelles)
- t_a = 0,5×t_s (épaisseur de l'âme)
- t_s = épaisseur des semelles (à déterminer)
- h = hauteur (à déterminer)

---

## FORMULES DE RÉSISTANCE DES MATÉRIAUX (RDM)

### 1. Masse de la poutre
```
m = ρ × L × [b×h - (b-0,5×t_s)×(h-2×t_s)]
```

### 2. Moment d'inertie de section
```
I = [b×h³ - (b-0,5×t_s)×(h-2×t_s)³] / 12
```

### 3. Déflexion maximale
```
|U_Y|_max = (m×g + W)×L³ / (76,8×E×I)
```

### 4. Contrainte maximale de flexion
```
σ_X_flexion = (m×g + W)×L×(h/2) / (8×I)
```

---

## RÉSULTATS OPTIMAUX

## POUTRE 1 - HAUTEUR LIMITÉE (h ≤ 550 mm)

### Solution optimale
```
h  = 540 mm    (arrondi à 20 mm près)
t_s = 46 mm    (arrondi à 1 mm près)
b  = 270 mm    (= h/2)
t_a = 23 mm    (= 0,5×t_s)
```

### Propriétés de la poutre
- **Masse** : 5517,61 kg
- **Moment d'inertie** : I = 1,692182 × 10⁻³ m⁴

### Vérification des critères

#### Critère (1) - Déflexion
- |U_Y|_max = 164,40 mm
- |U_Y|_permis = 166,67 mm (L₁/120)
- **Statut** : ✓ RESPECTÉ (98,64% de la limite)

#### Critère (2) - Contrainte
- σ_X_max = 213,06 MPa
- σ_permis = 230,00 MPa
- **Statut** : ✓ RESPECTÉ (92,63% de la limite)

#### Critère (3) - Flambage
- **Statut** : À vérifier dans Workbench (f_s ≥ 2)

### Calculs détaillés pour Poutre 1

Avec h = 540 mm = 0,54 m et t_s = 46 mm = 0,046 m :

**1. Calcul de b :**
```
b = h/2 = 0,54/2 = 0,27 m
```

**2. Calcul de la masse :**
```
m = 7850 × 20 × [0,27×0,54 - (0,27-0,5×0,046)×(0,54-2×0,046)]
m = 7850 × 20 × [0,1458 - 0,247×0,448]
m = 7850 × 20 × [0,1458 - 0,1106]
m = 7850 × 20 × 0,0352
m = 5517,6 kg
```

**3. Calcul du moment d'inertie :**
```
I = [0,27×0,54³ - (0,27-0,023)×(0,54-0,092)³] / 12
I = [0,04252 - 0,247×0,08981] / 12
I = [0,04252 - 0,02218] / 12
I = 0,02034 / 12
I = 1,692 × 10⁻³ m⁴
```

**4. Calcul de la force totale :**
```
Force totale = m×g + W = 5517,6×9,81 + 480000
Force totale = 54128 + 480000 = 534128 N
```

**5. Calcul de la déflexion :**
```
|U_Y|_max = 534128 × 20³ / (76,8 × 200×10⁹ × 1,692×10⁻³)
|U_Y|_max = 534128 × 8000 / (76,8 × 200×10⁹ × 1,692×10⁻³)
|U_Y|_max = 0,1644 m = 164,4 mm
```

**6. Calcul de la contrainte :**
```
σ_X = 534128 × 20 × 0,27 / (8 × 1,692×10⁻³)
σ_X = 2884291 / 0,01354
σ_X = 213,06 × 10⁶ Pa = 213,06 MPa
```

---

## POUTRE 2 - HAUTEUR LIBRE

### Solution optimale
```
h  = 1880 mm    (arrondi à 20 mm près)
t_s = 51 mm     (arrondi à 1 mm près)
b  = 940 mm     (= h/2)
t_a = 25,5 mm   (= 0,5×t_s)
```

### Propriétés de la poutre
- **Masse** : 88685,53 kg
- **Moment d'inertie** : I = 9,215033 × 10⁻² m⁴

### Vérification des critères

#### Critère (1) - Déflexion
- |U_Y|_max = 661,96 mm
- |U_Y|_permis = 666,67 mm (L₂/120)
- **Statut** : ✓ RESPECTÉ (99,29% de la limite)

#### Critère (2) - Contrainte
- σ_X_max = 186,67 MPa
- σ_permis = 230,00 MPa
- **Statut** : ✓ RESPECTÉ (81,16% de la limite)

#### Critère (3) - Flambage
- **Statut** : À vérifier dans Workbench (f_s ≥ 2)

### Calculs détaillés pour Poutre 2

Avec h = 1880 mm = 1,88 m et t_s = 51 mm = 0,051 m :

**1. Calcul de b :**
```
b = h/2 = 1,88/2 = 0,94 m
```

**2. Calcul de la masse :**
```
m = 7850 × 80 × [0,94×1,88 - (0,94-0,5×0,051)×(1,88-2×0,051)]
m = 7850 × 80 × [1,7672 - 0,9145×1,778]
m = 7850 × 80 × [1,7672 - 1,6256]
m = 7850 × 80 × 0,1416
m = 88685,6 kg
```

**3. Calcul du moment d'inertie :**
```
I = [0,94×1,88³ - 0,9145×1,778³] / 12
I = [6,2458 - 5,1407] / 12
I = 1,1051 / 12
I = 9,215 × 10⁻² m⁴
```

**4. Calcul de la force totale :**
```
Force totale = m×g + W = 88685,6×9,81 + 960000
Force totale = 869605 + 960000 = 1829605 N
```

**5. Calcul de la déflexion :**
```
|U_Y|_max = 1829605 × 80³ / (76,8 × 200×10⁹ × 9,215×10⁻²)
|U_Y|_max = 1829605 × 512000 / (76,8 × 200×10⁹ × 9,215×10⁻²)
|U_Y|_max = 0,6620 m = 662,0 mm
```

**6. Calcul de la contrainte :**
```
σ_X = 1829605 × 80 × 0,94 / (8 × 9,215×10⁻²)
σ_X = 137626536 / 0,7372
σ_X = 186,67 × 10⁶ Pa = 186,67 MPa
```

---

## ANALYSE DES RÉSULTATS

### Poutre 1 (hauteur limitée)
- La contrainte de hauteur h ≤ 550 mm limite l'optimisation
- L'optimum est trouvé à h = 540 mm (proche de la limite)
- La déflexion est le critère limitant (98,64% de la limite)
- La contrainte n'est qu'à 92,63% de la limite, il y a donc de la marge de ce côté

### Poutre 2 (hauteur libre)
- Sans contrainte de hauteur, l'optimum est à h = 1880 mm
- La poutre est beaucoup plus haute mais proportionnellement plus légère par rapport à sa capacité de charge
- La déflexion est encore le critère limitant (99,29% de la limite)
- La contrainte n'est qu'à 81,16% de la limite

### Observations générales
- Pour les deux poutres, la **déflexion est le critère dimensionnant** (plus contraignant que la contrainte)
- Les solutions sont optimisées pour minimiser la masse tout en respectant les critères
- Le critère de flambage (3) doit être vérifié par analyse FEM dans Workbench
- Les graphiques montrent clairement que :
  - Pour la Poutre 1 : la masse diminue quand h augmente (jusqu'à la limite de 550 mm)
  - Pour la Poutre 2 : il existe un minimum de masse à h ≈ 1880 mm

---

## PROCHAINES ÉTAPES

### Pour la Poutre 1
1. Créer un modèle 3D solide dans Workbench avec les dimensions optimales
2. Vérifier les critères (1) et (2) par FEM
3. Effectuer une analyse de flambage pour vérifier le critère (3)
4. Comparer les résultats FEM avec les calculs RDM (écart < 1%)
5. Ajuster si nécessaire

### Pour la Poutre 2
1. Créer un modèle coque dans Workbench avec les dimensions optimales
2. Vérifier les critères (1) et (2) par FEM
3. Effectuer une analyse de flambage pour vérifier le critère (3)
4. Comparer les résultats FEM avec les calculs RDM (écart < 1%)
5. Ajuster si nécessaire

---

## FICHIERS GÉNÉRÉS

- `optimisation_poutres_RDM.py` : Programme Python d'optimisation
- `poutre1_optimisation.png` : Graphiques pour la Poutre 1
- `poutre2_optimisation.png` : Graphiques pour la Poutre 2
- `RESULTATS_OPTIMISATION.md` : Ce document récapitulatif

---

**Date de génération** : 2025-11-19
**Équipe** : 10
**Groupe** : 2 (MEC423-02)

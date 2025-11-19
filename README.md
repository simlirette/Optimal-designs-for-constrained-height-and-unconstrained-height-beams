# Projet 2 - MEC423 - Optimisation de poutres en I

**Équipe 10, Groupe 2 (MEC423-02)**

Données : L1 = 20 m, W1 = 480 kN

## Description du projet

Ce projet consiste à optimiser deux poutres en acier de section en I:
1. **Poutre 1** : Hauteur limitée (h ≤ 550 mm)
2. **Poutre 2** : Hauteur libre (sans limite)

L'objectif est de trouver les dimensions (h et ts) qui minimisent la masse tout en respectant les critères de:
- Déflexion : |UY|permis ≤ L/120
- Contrainte : σflexion ≤ 230 MPa
- Flambage : fs ≥ 2

## Fichiers du projet

### 1. `Projet2_MEC423-A2025.pdf`
Énoncé complet du projet avec toutes les consignes.

### 2. `optimisation_poutres_RDM.py`
Programme Python principal qui:
- Calcule les dimensions optimales pour les deux poutres
- Utilise les formules de résistance des matériaux (RDM)
- Génère des graphiques d'analyse
- Affiche tous les résultats détaillés

**Utilisation:**
```bash
python optimisation_poutres_RDM.py
```

**Résultats:**
- Affiche les solutions optimales dans le terminal
- Génère `poutre1_optimisation.png`
- Génère `poutre2_optimisation.png`

### 3. `verification_conception.py`
Script de vérification pour tester une conception spécifique.

**Utilisation:**
```bash
python verification_conception.py
```

Ce script:
- Vérifie les conceptions optimales trouvées
- Permet de tester vos propres dimensions (mode interactif)
- Calcule tous les critères et affiche si la conception est valide

**Mode interactif:**
Le script propose un menu pour vérifier des conceptions personnalisées. Utile pour:
- Valider les résultats de Workbench
- Tester des variations de dimensions
- Comprendre l'impact de chaque paramètre

### 4. `RESULTATS_OPTIMISATION.md`
Document récapitulatif complet contenant:
- Toutes les formules RDM utilisées
- Calculs détaillés étape par étape
- Résultats optimaux pour les deux poutres
- Vérification de tous les critères
- Analyse des résultats

### 5. Graphiques générés
- `poutre1_optimisation.png` : Analyse graphique de la Poutre 1
- `poutre2_optimisation.png` : Analyse graphique de la Poutre 2

Chaque graphique contient 4 sous-graphiques:
1. Masse vs hauteur h
2. Épaisseur de semelle ts vs hauteur h
3. Déflexion maximale vs hauteur h
4. Contrainte maximale vs hauteur h

## Résultats optimaux

### Poutre 1 - Hauteur limitée (h ≤ 550 mm)
```
h  = 540 mm
ts = 46 mm
b  = 270 mm (= h/2)
ta = 23 mm (= 0.5*ts)

Masse = 5517,61 kg

Critère (1) - Déflexion    : ✓ RESPECTÉ (98,64%)
Critère (2) - Contrainte   : ✓ RESPECTÉ (92,63%)
Critère (3) - Flambage     : À vérifier dans Workbench
```

### Poutre 2 - Hauteur libre
```
h  = 1880 mm
ts = 51 mm
b  = 940 mm (= h/2)
ta = 25,5 mm (= 0.5*ts)

Masse = 88685,53 kg

Critère (1) - Déflexion    : ✓ RESPECTÉ (99,29%)
Critère (2) - Contrainte   : ✓ RESPECTÉ (81,16%)
Critère (3) - Flambage     : À vérifier dans Workbench
```

## Prochaines étapes

### Pour la Poutre 1
1. Créer un modèle 3D solide dans Workbench DesignModeler
2. Suivre les instructions de la page 2 du PDF du projet
3. Vérifier les critères (1) à (3) par analyse FEM
4. Comparer avec les résultats RDM (écart < 1%)
5. Ajuster si nécessaire

### Pour la Poutre 2
1. Créer un modèle coque dans Workbench
2. Tester avec h ≈ 1880 mm (ou explorer d'autres valeurs)
3. Vérifier les critères (1) à (3) par analyse FEM
4. Comparer avec les résultats RDM (écart < 1%)
5. Optimiser h à 20 mm près

## Installation des dépendances

Si les bibliothèques Python ne sont pas installées:

```bash
pip install numpy scipy matplotlib
```

## Formules RDM utilisées

### Masse
```
m = ρ × L × [b×h - (b-0.5×ts)×(h-2×ts)]
```

### Moment d'inertie
```
I = [b×h³ - (b-0.5×ts)×(h-2×ts)³] / 12
```

### Déflexion maximale
```
|UY|max = (m×g + W)×L³ / (76.8×E×I)
```

### Contrainte maximale
```
σX = (m×g + W)×L×(h/2) / (8×I)
```

## Constantes utilisées

- E = 200 000 MPa (module d'élasticité de l'acier)
- ρ = 7850 kg/m³ (masse volumique de l'acier)
- g = 9,81 m/s² (accélération gravitationnelle)
- σ_permis = 230 MPa (contrainte maximale permise)

## Notes importantes

1. **Déflexion = critère dimensionnant** : Pour les deux poutres, la déflexion est plus contraignante que la contrainte

2. **Flambage** : Le critère (3) ne peut être vérifié que par analyse FEM dans Workbench

3. **Précision** :
   - h arrondi à 20 mm près
   - ts arrondi à 1 mm près

4. **Validation** : Les résultats RDM doivent être confirmés par FEM avec un écart < 1%

## Structure du projet

```
Optimal-designs-for-constrained-height-and-unconstrained-height-beams/
│
├── Projet2_MEC423-A2025.pdf          # Énoncé du projet
├── README.md                          # Ce fichier
├── RESULTATS_OPTIMISATION.md          # Résultats détaillés
│
├── optimisation_poutres_RDM.py        # Programme d'optimisation
├── verification_conception.py         # Script de vérification
│
├── poutre1_optimisation.png           # Graphiques Poutre 1
└── poutre2_optimisation.png           # Graphiques Poutre 2
```

## Contact

**Équipe 10, Groupe 2 (MEC423-02)**

École de Technologie Supérieure (ÉTS)
Cours : MEC423 - Méthode des éléments finis des corps déformables
Session : Automne 2025

---

*Dernière mise à jour : 2025-11-19*

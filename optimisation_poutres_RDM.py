"""
Projet 2 - MEC423 - Optimisation de poutres en I
Équipe 10, Groupe 2 (MEC423-02)
Données: L1 = 20 m, W1 = 480 kN

Utilisation des formules de RDM pour trouver h et ts optimaux
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

# ============================================================================
# CONSTANTES ET PARAMÈTRES
# ============================================================================

# Données de l'équipe 10, groupe 2
L1 = 20.0  # m
W1 = 480e3  # N (480 kN)
L2 = 4 * L1  # m (80 m)
W2 = 2 * W1  # N (960 kN)

# Propriétés du matériau (acier)
E = 200e9  # Pa (200 000 MPa)
rho = 7850  # kg/m³
g = 9.81  # m/s²

# Critères de conception
sigma_permis = 230e6  # Pa (230 MPa)

# Précision
h_precision = 0.020  # 20 mm
ts_precision = 0.001  # 1 mm

print("=" * 80)
print("PROJET 2 - MEC423 - OPTIMISATION DE POUTRES EN I")
print("=" * 80)
print(f"\nÉquipe 10, Groupe 2 (MEC423-02)")
print(f"Données: L1 = {L1} m, W1 = {W1/1e3} kN")
print(f"         L2 = {L2} m, W2 = {W2/1e3} kN")
print(f"\nCritères:")
print(f"  (1) Déflexion: |UY|permis ≤ L/120")
print(f"  (2) Contrainte: σflexion ≤ {sigma_permis/1e6} MPa")
print(f"  (3) Flambage: fs ≥ 2 (vérifié dans Workbench)")


# ============================================================================
# FONCTIONS DE CALCUL RDM
# ============================================================================

def calculer_masse(L, h, b, ts, rho):
    """
    Calcule la masse de la poutre
    m = ρ*L*(b*h - (b-0.5*ts)*(h-2*ts))
    """
    m = rho * L * (b * h - (b - 0.5*ts) * (h - 2*ts))
    return m


def calculer_inertie(h, b, ts):
    """
    Calcule le moment d'inertie de section
    I = [b*h³ - (b-0.5*ts)*(h-2*ts)³] / 12
    """
    I = (b * h**3 - (b - 0.5*ts) * (h - 2*ts)**3) / 12
    return I


def calculer_deflexion(m, W, L, E, I):
    """
    Calcule la déflexion maximale
    |UY|max = (m*g + W)*L³ / (76.8*E*I)
    """
    force_totale = m * g + W
    UY_max = (force_totale * L**3) / (76.8 * E * I)
    return UY_max


def calculer_contrainte(m, W, L, h, I):
    """
    Calcule la contrainte maximale de flexion
    σXflexion = (m*g + W)*L*(h/2) / (8*I)
    """
    force_totale = m * g + W
    sigma_x = (force_totale * L * (h/2)) / (8 * I)
    return sigma_x


def trouver_ts_pour_deflexion(h, b, L, W, rho):
    """
    Résout l'équation |UY|max = |UY|permis pour trouver ts
    """
    UY_permis = L / 120

    def equation(ts):
        if ts <= 0 or ts >= h/2:
            return 1e10
        m = calculer_masse(L, h, b, ts, rho)
        I = calculer_inertie(h, b, ts)
        UY_max = calculer_deflexion(m, W, L, E, I)
        return UY_max - UY_permis

    # Essayer de résoudre
    try:
        ts_init = h / 20  # Valeur initiale
        ts_solution = fsolve(equation, ts_init)[0]
        if ts_solution > 0 and ts_solution < h/2:
            return ts_solution
    except:
        pass

    return None


def trouver_ts_pour_contrainte(h, b, L, W, rho):
    """
    Résout l'équation σXflexion = 230 MPa pour trouver ts
    """
    def equation(ts):
        if ts <= 0 or ts >= h/2:
            return 1e10
        m = calculer_masse(L, h, b, ts, rho)
        I = calculer_inertie(h, b, ts)
        sigma_x = calculer_contrainte(m, W, L, h, I)
        return sigma_x - sigma_permis

    # Essayer de résoudre
    try:
        ts_init = h / 20  # Valeur initiale
        ts_solution = fsolve(equation, ts_init)[0]
        if ts_solution > 0 and ts_solution < h/2:
            return ts_solution
    except:
        pass

    return None


def optimiser_poutre(L, W, h_min, h_max, h_step, contrainte_h=None):
    """
    Optimise la poutre pour trouver h et ts qui minimisent la masse
    tout en respectant les critères (1) et (2)
    """
    meilleure_masse = float('inf')
    meilleur_h = None
    meilleur_ts = None
    meilleur_UY = None
    meilleur_sigma = None

    resultats = []

    # Balayer les valeurs de h
    h_values = np.arange(h_min, h_max + h_step, h_step)

    for h in h_values:
        if contrainte_h and h > contrainte_h:
            continue

        b = h / 2  # Selon consigne

        # Trouver ts pour critère (1) - déflexion
        ts_deflexion = trouver_ts_pour_deflexion(h, b, L, W, rho)

        # Trouver ts pour critère (2) - contrainte
        ts_contrainte = trouver_ts_pour_contrainte(h, b, L, W, rho)

        # Prendre le maximum des deux (plus contraignant)
        if ts_deflexion is None or ts_contrainte is None:
            continue

        ts = max(ts_deflexion, ts_contrainte)

        # Arrondir ts à 1 mm près (vers le haut pour la sécurité)
        ts = np.ceil(ts / ts_precision) * ts_precision

        # Vérifier que ts est valide
        if ts <= 0 or ts >= h/2:
            continue

        # Calculer la masse
        m = calculer_masse(L, h, b, ts, rho)

        # Calculer les autres paramètres pour vérification
        I = calculer_inertie(h, b, ts)
        UY_max = calculer_deflexion(m, W, L, E, I)
        sigma_x = calculer_contrainte(m, W, L, h, I)

        # Vérifier les critères
        UY_permis = L / 120
        if UY_max > UY_permis * 1.01:  # 1% de tolérance
            continue
        if sigma_x > sigma_permis * 1.01:
            continue

        resultats.append({
            'h': h,
            'ts': ts,
            'b': b,
            'masse': m,
            'I': I,
            'UY_max': UY_max,
            'sigma_x': sigma_x,
            'ts_deflexion': ts_deflexion,
            'ts_contrainte': ts_contrainte
        })

        # Vérifier si c'est la meilleure solution
        if m < meilleure_masse:
            meilleure_masse = m
            meilleur_h = h
            meilleur_ts = ts
            meilleur_UY = UY_max
            meilleur_sigma = sigma_x

    return meilleur_h, meilleur_ts, meilleure_masse, meilleur_UY, meilleur_sigma, resultats


# ============================================================================
# POUTRE 1 - HAUTEUR LIMITÉE (h ≤ 550 mm)
# ============================================================================

print("\n" + "=" * 80)
print("POUTRE 1 - HAUTEUR LIMITÉE (h ≤ 550 mm)")
print("=" * 80)

h_min_1 = 0.100  # 100 mm (minimum raisonnable)
h_max_1 = 0.550  # 550 mm (contrainte du projet)
h_step_1 = h_precision  # 20 mm

print(f"\nOptimisation en cours...")
print(f"  Plage de h: {h_min_1*1000} mm à {h_max_1*1000} mm, pas de {h_step_1*1000} mm")

h_opt_1, ts_opt_1, masse_opt_1, UY_opt_1, sigma_opt_1, resultats_1 = optimiser_poutre(
    L1, W1, h_min_1, h_max_1, h_step_1, contrainte_h=0.550
)

if h_opt_1 is not None:
    b_opt_1 = h_opt_1 / 2
    ta_opt_1 = 0.5 * ts_opt_1
    I_opt_1 = calculer_inertie(h_opt_1, b_opt_1, ts_opt_1)

    print(f"\n{'SOLUTION OPTIMALE':^80}")
    print("-" * 80)
    print(f"  h  = {h_opt_1*1000:6.0f} mm  (arrondi à 20 mm près)")
    print(f"  ts = {ts_opt_1*1000:6.1f} mm  (arrondi à 1 mm près)")
    print(f"  b  = {b_opt_1*1000:6.0f} mm  (= h/2)")
    print(f"  ta = {ta_opt_1*1000:6.1f} mm  (= 0.5*ts)")
    print(f"\n  Masse de la poutre: {masse_opt_1:.2f} kg")
    print(f"  Moment d'inertie I: {I_opt_1:.6e} m⁴")
    print(f"\n{'VÉRIFICATION DES CRITÈRES':^80}")
    print("-" * 80)
    UY_permis_1 = L1 / 120
    print(f"  (1) Déflexion:")
    print(f"      |UY|max     = {UY_opt_1*1000:.4f} mm")
    print(f"      |UY|permis  = {UY_permis_1*1000:.4f} mm (L/120)")
    print(f"      Respecté: {'✓ OUI' if UY_opt_1 <= UY_permis_1 else '✗ NON'}")
    print(f"      Ratio: {UY_opt_1/UY_permis_1*100:.2f}%")
    print(f"\n  (2) Contrainte:")
    print(f"      σx max      = {sigma_opt_1/1e6:.2f} MPa")
    print(f"      σ permis    = {sigma_permis/1e6:.2f} MPa")
    print(f"      Respecté: {'✓ OUI' if sigma_opt_1 <= sigma_permis else '✗ NON'}")
    print(f"      Ratio: {sigma_opt_1/sigma_permis*100:.2f}%")
    print(f"\n  (3) Flambage: À vérifier dans Workbench (fs ≥ 2)")
else:
    print("\n✗ Aucune solution trouvée pour la Poutre 1")


# ============================================================================
# POUTRE 2 - HAUTEUR LIBRE
# ============================================================================

print("\n" + "=" * 80)
print("POUTRE 2 - HAUTEUR LIBRE (h sans limite)")
print("=" * 80)

h_min_2 = 0.500  # 500 mm (minimum raisonnable)
h_max_2 = 5.000  # 5000 mm (maximum raisonnable pour exploration)
h_step_2 = h_precision  # 20 mm

print(f"\nOptimisation en cours...")
print(f"  Plage de h: {h_min_2*1000} mm à {h_max_2*1000} mm, pas de {h_step_2*1000} mm")
print(f"  (Cela peut prendre quelques secondes...)")

h_opt_2, ts_opt_2, masse_opt_2, UY_opt_2, sigma_opt_2, resultats_2 = optimiser_poutre(
    L2, W2, h_min_2, h_max_2, h_step_2
)

if h_opt_2 is not None:
    b_opt_2 = h_opt_2 / 2
    ta_opt_2 = 0.5 * ts_opt_2
    I_opt_2 = calculer_inertie(h_opt_2, b_opt_2, ts_opt_2)

    print(f"\n{'SOLUTION OPTIMALE':^80}")
    print("-" * 80)
    print(f"  h  = {h_opt_2*1000:6.0f} mm  (arrondi à 20 mm près)")
    print(f"  ts = {ts_opt_2*1000:6.1f} mm  (arrondi à 1 mm près)")
    print(f"  b  = {b_opt_2*1000:6.0f} mm  (= h/2)")
    print(f"  ta = {ta_opt_2*1000:6.1f} mm  (= 0.5*ts)")
    print(f"\n  Masse de la poutre: {masse_opt_2:.2f} kg")
    print(f"  Moment d'inertie I: {I_opt_2:.6e} m⁴")
    print(f"\n{'VÉRIFICATION DES CRITÈRES':^80}")
    print("-" * 80)
    UY_permis_2 = L2 / 120
    print(f"  (1) Déflexion:")
    print(f"      |UY|max     = {UY_opt_2*1000:.4f} mm")
    print(f"      |UY|permis  = {UY_permis_2*1000:.4f} mm (L/120)")
    print(f"      Respecté: {'✓ OUI' if UY_opt_2 <= UY_permis_2 else '✗ NON'}")
    print(f"      Ratio: {UY_opt_2/UY_permis_2*100:.2f}%")
    print(f"\n  (2) Contrainte:")
    print(f"      σx max      = {sigma_opt_2/1e6:.2f} MPa")
    print(f"      σ permis    = {sigma_permis/1e6:.2f} MPa")
    print(f"      Respecté: {'✓ OUI' if sigma_opt_2 <= sigma_permis else '✗ NON'}")
    print(f"      Ratio: {sigma_opt_2/sigma_permis*100:.2f}%")
    print(f"\n  (3) Flambage: À vérifier dans Workbench (fs ≥ 2)")
else:
    print("\n✗ Aucune solution trouvée pour la Poutre 2")


# ============================================================================
# GÉNÉRATION DES GRAPHIQUES
# ============================================================================

print("\n" + "=" * 80)
print("GÉNÉRATION DES GRAPHIQUES")
print("=" * 80)

# Créer les graphiques pour la Poutre 1
if resultats_1:
    fig1, axes1 = plt.subplots(2, 2, figsize=(14, 10))
    fig1.suptitle('POUTRE 1 - Hauteur limitée (h ≤ 550 mm)\n' +
                  f'L1 = {L1} m, W1 = {W1/1e3} kN', fontsize=14, fontweight='bold')

    h_vals_1 = [r['h']*1000 for r in resultats_1]
    ts_vals_1 = [r['ts']*1000 for r in resultats_1]
    masse_vals_1 = [r['masse'] for r in resultats_1]
    UY_vals_1 = [r['UY_max']*1000 for r in resultats_1]
    sigma_vals_1 = [r['sigma_x']/1e6 for r in resultats_1]

    # Graphique 1: Masse vs h
    axes1[0, 0].plot(h_vals_1, masse_vals_1, 'b-', linewidth=2)
    axes1[0, 0].plot(h_opt_1*1000, masse_opt_1, 'ro', markersize=10, label='Optimum')
    axes1[0, 0].set_xlabel('h (mm)', fontsize=11)
    axes1[0, 0].set_ylabel('Masse (kg)', fontsize=11)
    axes1[0, 0].set_title('Masse de la poutre vs hauteur h')
    axes1[0, 0].grid(True, alpha=0.3)
    axes1[0, 0].legend()

    # Graphique 2: ts vs h
    axes1[0, 1].plot(h_vals_1, ts_vals_1, 'g-', linewidth=2)
    axes1[0, 1].plot(h_opt_1*1000, ts_opt_1*1000, 'ro', markersize=10, label='Optimum')
    axes1[0, 1].set_xlabel('h (mm)', fontsize=11)
    axes1[0, 1].set_ylabel('ts (mm)', fontsize=11)
    axes1[0, 1].set_title('Épaisseur de semelle ts vs hauteur h')
    axes1[0, 1].grid(True, alpha=0.3)
    axes1[0, 1].legend()

    # Graphique 3: Déflexion vs h
    axes1[1, 0].plot(h_vals_1, UY_vals_1, 'm-', linewidth=2)
    axes1[1, 0].axhline(y=L1*1000/120, color='r', linestyle='--', label='UY permis (L/120)')
    axes1[1, 0].plot(h_opt_1*1000, UY_opt_1*1000, 'ro', markersize=10, label='Optimum')
    axes1[1, 0].set_xlabel('h (mm)', fontsize=11)
    axes1[1, 0].set_ylabel('Déflexion UY max (mm)', fontsize=11)
    axes1[1, 0].set_title('Déflexion maximale vs hauteur h')
    axes1[1, 0].grid(True, alpha=0.3)
    axes1[1, 0].legend()

    # Graphique 4: Contrainte vs h
    axes1[1, 1].plot(h_vals_1, sigma_vals_1, 'c-', linewidth=2)
    axes1[1, 1].axhline(y=230, color='r', linestyle='--', label='σ permis (230 MPa)')
    axes1[1, 1].plot(h_opt_1*1000, sigma_opt_1/1e6, 'ro', markersize=10, label='Optimum')
    axes1[1, 1].set_xlabel('h (mm)', fontsize=11)
    axes1[1, 1].set_ylabel('Contrainte σx max (MPa)', fontsize=11)
    axes1[1, 1].set_title('Contrainte maximale vs hauteur h')
    axes1[1, 1].grid(True, alpha=0.3)
    axes1[1, 1].legend()

    plt.tight_layout()
    plt.savefig('poutre1_optimisation.png', dpi=300, bbox_inches='tight')
    print(f"  ✓ Graphique sauvegardé: poutre1_optimisation.png")

# Créer les graphiques pour la Poutre 2
if resultats_2:
    fig2, axes2 = plt.subplots(2, 2, figsize=(14, 10))
    fig2.suptitle('POUTRE 2 - Hauteur libre\n' +
                  f'L2 = {L2} m, W2 = {W2/1e3} kN', fontsize=14, fontweight='bold')

    h_vals_2 = [r['h']*1000 for r in resultats_2]
    ts_vals_2 = [r['ts']*1000 for r in resultats_2]
    masse_vals_2 = [r['masse'] for r in resultats_2]
    UY_vals_2 = [r['UY_max']*1000 for r in resultats_2]
    sigma_vals_2 = [r['sigma_x']/1e6 for r in resultats_2]

    # Graphique 1: Masse vs h
    axes2[0, 0].plot(h_vals_2, masse_vals_2, 'b-', linewidth=2)
    axes2[0, 0].plot(h_opt_2*1000, masse_opt_2, 'ro', markersize=10, label='Optimum')
    axes2[0, 0].set_xlabel('h (mm)', fontsize=11)
    axes2[0, 0].set_ylabel('Masse (kg)', fontsize=11)
    axes2[0, 0].set_title('Masse de la poutre vs hauteur h')
    axes2[0, 0].grid(True, alpha=0.3)
    axes2[0, 0].legend()

    # Graphique 2: ts vs h
    axes2[0, 1].plot(h_vals_2, ts_vals_2, 'g-', linewidth=2)
    axes2[0, 1].plot(h_opt_2*1000, ts_opt_2*1000, 'ro', markersize=10, label='Optimum')
    axes2[0, 1].set_xlabel('h (mm)', fontsize=11)
    axes2[0, 1].set_ylabel('ts (mm)', fontsize=11)
    axes2[0, 1].set_title('Épaisseur de semelle ts vs hauteur h')
    axes2[0, 1].grid(True, alpha=0.3)
    axes2[0, 1].legend()

    # Graphique 3: Déflexion vs h
    axes2[1, 0].plot(h_vals_2, UY_vals_2, 'm-', linewidth=2)
    axes2[1, 0].axhline(y=L2*1000/120, color='r', linestyle='--', label='UY permis (L/120)')
    axes2[1, 0].plot(h_opt_2*1000, UY_opt_2*1000, 'ro', markersize=10, label='Optimum')
    axes2[1, 0].set_xlabel('h (mm)', fontsize=11)
    axes2[1, 0].set_ylabel('Déflexion UY max (mm)', fontsize=11)
    axes2[1, 0].set_title('Déflexion maximale vs hauteur h')
    axes2[1, 0].grid(True, alpha=0.3)
    axes2[1, 0].legend()

    # Graphique 4: Contrainte vs h
    axes2[1, 1].plot(h_vals_2, sigma_vals_2, 'c-', linewidth=2)
    axes2[1, 1].axhline(y=230, color='r', linestyle='--', label='σ permis (230 MPa)')
    axes2[1, 1].plot(h_opt_2*1000, sigma_opt_2/1e6, 'ro', markersize=10, label='Optimum')
    axes2[1, 1].set_xlabel('h (mm)', fontsize=11)
    axes2[1, 1].set_ylabel('Contrainte σx max (MPa)', fontsize=11)
    axes2[1, 1].set_title('Contrainte maximale vs hauteur h')
    axes2[1, 1].grid(True, alpha=0.3)
    axes2[1, 1].legend()

    plt.tight_layout()
    plt.savefig('poutre2_optimisation.png', dpi=300, bbox_inches='tight')
    print(f"  ✓ Graphique sauvegardé: poutre2_optimisation.png")


# ============================================================================
# RÉSUMÉ FINAL
# ============================================================================

print("\n" + "=" * 80)
print("RÉSUMÉ DES RÉSULTATS OPTIMAUX")
print("=" * 80)

print(f"\n{'POUTRE 1 - Hauteur limitée':^80}")
print("-" * 80)
if h_opt_1 is not None:
    print(f"  h  = {h_opt_1*1000:6.0f} mm")
    print(f"  ts = {ts_opt_1*1000:6.1f} mm")
    print(f"  Masse = {masse_opt_1:.2f} kg")
else:
    print("  Aucune solution trouvée")

print(f"\n{'POUTRE 2 - Hauteur libre':^80}")
print("-" * 80)
if h_opt_2 is not None:
    print(f"  h  = {h_opt_2*1000:6.0f} mm")
    print(f"  ts = {ts_opt_2*1000:6.1f} mm")
    print(f"  Masse = {masse_opt_2:.2f} kg")
else:
    print("  Aucune solution trouvée")

print("\n" + "=" * 80)
print("PROCHAINES ÉTAPES")
print("=" * 80)
print("  1. Vérifier ces résultats avec un modèle 3D solide sur Workbench (Poutre 1)")
print("  2. Vérifier ces résultats avec un modèle coque sur Workbench (Poutre 2)")
print("  3. Valider le critère (3) sur le flambage (fs ≥ 2)")
print("  4. Ajuster h et ts si nécessaire après validation FEM")
print("=" * 80)

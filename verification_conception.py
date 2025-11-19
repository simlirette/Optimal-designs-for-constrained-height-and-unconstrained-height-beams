"""
Script de vérification d'une conception de poutre en I
Permet de vérifier rapidement si une conception respecte les critères
"""

import numpy as np

# ============================================================================
# CONSTANTES
# ============================================================================

# Données de l'équipe 10, groupe 2
L1 = 20.0  # m
W1 = 480e3  # N
L2 = 80.0  # m
W2 = 960e3  # N

E = 200e9  # Pa
rho = 7850  # kg/m³
g = 9.81  # m/s²
sigma_permis = 230e6  # Pa


# ============================================================================
# FONCTIONS DE VÉRIFICATION
# ============================================================================

def verifier_poutre(L, W, h, ts, nom_poutre="Poutre"):
    """
    Vérifie si une conception de poutre respecte les critères (1) et (2)

    Paramètres:
    -----------
    L : float
        Longueur de la poutre en mètres
    W : float
        Charge en Newtons
    h : float
        Hauteur de la poutre en mètres
    ts : float
        Épaisseur des semelles en mètres
    nom_poutre : str
        Nom de la poutre pour l'affichage
    """

    print("=" * 80)
    print(f"VÉRIFICATION DE LA {nom_poutre.upper()}")
    print("=" * 80)

    # Calculs géométriques
    b = h / 2
    ta = 0.5 * ts

    print(f"\nDimensions de la poutre:")
    print(f"  L  = {L*1000:7.1f} mm")
    print(f"  h  = {h*1000:7.1f} mm")
    print(f"  b  = {b*1000:7.1f} mm (= h/2)")
    print(f"  ts = {ts*1000:7.1f} mm")
    print(f"  ta = {ta*1000:7.1f} mm (= 0.5*ts)")

    # Vérification de validité
    if ts >= h/2:
        print(f"\n✗ ERREUR: ts ({ts*1000:.1f} mm) doit être < h/2 ({h*1000/2:.1f} mm)")
        return False

    # Calcul de la masse
    m = rho * L * (b * h - (b - 0.5*ts) * (h - 2*ts))
    print(f"\nMasse de la poutre:")
    print(f"  m = {m:.2f} kg")

    # Calcul du moment d'inertie
    I = (b * h**3 - (b - 0.5*ts) * (h - 2*ts)**3) / 12
    print(f"\nMoment d'inertie:")
    print(f"  I = {I:.6e} m⁴")

    # Calcul de la force totale
    force_totale = m * g + W
    print(f"\nForce totale:")
    print(f"  F = m×g + W = {m*g:.0f} + {W:.0f} = {force_totale:.0f} N")

    # Critère (1) - Déflexion
    print(f"\n{'-'*80}")
    print("CRITÈRE (1) - DÉFLEXION")
    print(f"{'-'*80}")

    UY_max = (force_totale * L**3) / (76.8 * E * I)
    UY_permis = L / 120

    print(f"  |UY|_max     = {UY_max*1000:.4f} mm")
    print(f"  |UY|_permis  = {UY_permis*1000:.4f} mm (L/120)")
    print(f"  Ratio        = {UY_max/UY_permis*100:.2f}%")

    critere1_ok = UY_max <= UY_permis
    if critere1_ok:
        print(f"  Statut       = ✓ RESPECTÉ")
    else:
        print(f"  Statut       = ✗ NON RESPECTÉ (dépassement de {(UY_max-UY_permis)*1000:.2f} mm)")

    # Critère (2) - Contrainte
    print(f"\n{'-'*80}")
    print("CRITÈRE (2) - CONTRAINTE DE FLEXION")
    print(f"{'-'*80}")

    sigma_x = (force_totale * L * (h/2)) / (8 * I)

    print(f"  σ_X_max    = {sigma_x/1e6:.2f} MPa")
    print(f"  σ_permis   = {sigma_permis/1e6:.2f} MPa")
    print(f"  Ratio      = {sigma_x/sigma_permis*100:.2f}%")

    critere2_ok = sigma_x <= sigma_permis
    if critere2_ok:
        print(f"  Statut     = ✓ RESPECTÉ")
    else:
        print(f"  Statut     = ✗ NON RESPECTÉ (dépassement de {(sigma_x-sigma_permis)/1e6:.2f} MPa)")

    # Critère (3) - Flambage
    print(f"\n{'-'*80}")
    print("CRITÈRE (3) - FLAMBAGE")
    print(f"{'-'*80}")
    print(f"  À vérifier dans Workbench (fs ≥ 2)")

    # Résumé
    print(f"\n{'='*80}")
    print("RÉSUMÉ")
    print(f"{'='*80}")
    if critere1_ok and critere2_ok:
        print("  ✓ La conception respecte les critères (1) et (2)")
        print("  ⚠ Le critère (3) doit être vérifié dans Workbench")
        return True
    else:
        print("  ✗ La conception ne respecte pas tous les critères")
        if not critere1_ok:
            print("    - Critère (1) : DÉFLEXION NON RESPECTÉE")
        if not critere2_ok:
            print("    - Critère (2) : CONTRAINTE NON RESPECTÉE")
        return False


# ============================================================================
# VÉRIFICATION DES CONCEPTIONS OPTIMALES
# ============================================================================

if __name__ == "__main__":
    print("\n" * 2)
    print("*" * 80)
    print("VÉRIFICATION DES CONCEPTIONS OPTIMALES")
    print("Équipe 10, Groupe 2 (MEC423-02)")
    print("*" * 80)

    # Poutre 1 - Solution optimale
    print("\n" * 2)
    h1 = 0.540  # m (540 mm)
    ts1 = 0.046  # m (46 mm)
    ok1 = verifier_poutre(L1, W1, h1, ts1, "Poutre 1 - Hauteur limitée")

    # Poutre 2 - Solution optimale
    print("\n" * 2)
    h2 = 1.880  # m (1880 mm)
    ts2 = 0.051  # m (51 mm)
    ok2 = verifier_poutre(L2, W2, h2, ts2, "Poutre 2 - Hauteur libre")

    # ============================================================================
    # MODE INTERACTIF - Vérifier une conception personnalisée
    # ============================================================================

    print("\n" * 2)
    print("*" * 80)
    print("MODE INTERACTIF - Vérifier une conception personnalisée")
    print("*" * 80)

    while True:
        print("\nQuelle poutre voulez-vous vérifier?")
        print("  1 - Poutre 1 (L=20m, W=480kN)")
        print("  2 - Poutre 2 (L=80m, W=960kN)")
        print("  0 - Quitter")

        try:
            choix = input("\nChoix (0-2): ").strip()

            if choix == "0":
                print("\nAu revoir!")
                break

            if choix not in ["1", "2"]:
                print("Choix invalide. Veuillez entrer 1, 2 ou 0.")
                continue

            if choix == "1":
                L_test = L1
                W_test = W1
                nom = "Poutre 1"
            else:
                L_test = L2
                W_test = W2
                nom = "Poutre 2"

            # Demander les dimensions
            h_mm = float(input(f"\nEntrez h en mm: "))
            ts_mm = float(input(f"Entrez ts en mm: "))

            h_test = h_mm / 1000  # Conversion en mètres
            ts_test = ts_mm / 1000

            # Vérifier
            print("\n")
            verifier_poutre(L_test, W_test, h_test, ts_test, f"{nom} (personnalisée)")

        except ValueError:
            print("\nErreur: Veuillez entrer des valeurs numériques valides.")
        except KeyboardInterrupt:
            print("\n\nInterruption par l'utilisateur. Au revoir!")
            break
        except Exception as e:
            print(f"\nErreur: {e}")

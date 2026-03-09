# affichage.py
# Ce module gère l'affichage du reçu final de la taxe d'habitation.

def afficher_recu(nom, quartier, logement, superficie, resultat):
    """
    Affiche un reçu formaté avec le détail du calcul de la taxe.
    """

    print("\n=== RECU DE TAXE D'HABITATION - DGI GABON ===")

    print(f"Contribuable : {nom}")
    print(f"Quartier     : {quartier.capitalize()}")
    print(f"Type         : {logement.capitalize()}")
    print(f"Superficie   : {superficie} m2")

    print("---------------------------------------------")

    print(f"Montant brut   : {resultat['montant_brut']:,.0f} FCFA")

    # calcul du pourcentage d'abattement
    pourcentage = resultat["taux_abattement"] * 100

    if pourcentage > 0:
        print(f"Abattement {pourcentage:.0f}% : -{resultat['abattement']:,.0f} FCFA")

    print(f"Montant net    : {resultat['montant_net']:,.0f} FCFA")

    print(f"\n=== TOTAL DU : {resultat['montant_net']:,.0f} FCFA ===")

    # condition paiement en plusieurs fois
    if resultat["montant_net"] > 500000:
        versement = resultat["montant_net"] / 3
        print("\nPaiement possible en 3 versements de :", f"{versement:,.0f}", "FCFA")
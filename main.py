# main.py
# Programme principal qui utilise les autres modules.

from saisie import *
from calculs import *
from affichage import *


def main():
    """
    Fonction principale du programme
    """

    print("=== CALCUL DE LA TAXE D'HABITATION (DGI - Libreville) ===")

    # saisie des informations
    nom = saisir_nom()
    quartier = saisir_quartier()
    logement = saisir_type_logement()
    superficie = saisir_superficie()

    # calcul de la taxe
    resultat = calculer_taxe(superficie, quartier, logement)

    # affichage
    afficher_recu(nom, quartier, logement, superficie, resultat)


# lancement du programme
if __name__ == "__main__":
    main()
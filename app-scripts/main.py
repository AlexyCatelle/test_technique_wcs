from init_db import init_db
from import_data import import_data
from queries_sql import *

# print("Hello, World!")

def afficher_menu():
    print("\nMenu des requêtes SQL :")
    print("1. Tester la connexion à la base de données")
    print("2. Calculer le chiffre d'affaire total")
    print("3. Calculer les ventes par produit")
    print("4. Calculer les ventes par région")
    print("5. Quitter")

def main():
    init_db()
    # print("Base de données initialisée avec succès.")
    import_data()
    # print("Données importées avec succès.")
    while True:
        afficher_menu()
        choix = input("Choisissez une option : ").strip()
        if choix == '1':
            test_connexion()
        elif choix == '2':
            get_total_ca()
        elif choix == '3':
            get_ventes_par_produits()
        elif choix == '4':
            get_ventes_par_regions()
        elif choix == '5':
            print("Au revoir!")
            break
        else:
            print("Option invalide. Veuillez réessayer.")

if __name__ == "__main__":
    main()
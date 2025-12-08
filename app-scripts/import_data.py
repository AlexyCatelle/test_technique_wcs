import sqlite3
import csv
import os

DB_PATH = "/data/mydb.db"
DATA_PATH = "/data"  

def table_is_empty(cursor, table_name):
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    return cursor.fetchone()[0] == 0

def import_data():
    # print("Importation des données dans la base de données...")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # magasins.csv
    try:
        if table_is_empty(cursor, "magasins"):
       #print("Import magasins.csv...")
            with open(os.path.join(DATA_PATH, "magasins.csv"), "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    cursor.execute("""
                        INSERT INTO magasins(id,ville, nbr_salaries)
                        VALUES (?, ?, ?)
                    """,
                    (row["ID Magasin"], row["Ville"], row["Nombre de salariés"]))

        conn.commit()

    except Exception as e:
        print("Erreur lors de l'importation des données des magasins :", e)
    
    # produits.csv
    try:

        if table_is_empty(cursor, "produits"):
        #print("Import produits.csv...")
            with open(os.path.join(DATA_PATH, "produits.csv"), "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    cursor.execute("""
                        INSERT INTO produits(ref, nom, prix, stock)
                        VALUES (?, ?, ?, ?)
                    """, 
                    (row["ID Référence produit"], row["Nom"], row["Prix"], row["Stock"]))

        conn.commit()

    except Exception as e:
        print("Erreur lors de l'importation des données des produits :", e)
    
    # ventes.csv
    try:
        if table_is_empty(cursor, "ventes"):
        #print("Import ventes.csv...")
            with open(os.path.join(DATA_PATH, "ventes.csv"), "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    cursor.execute("""
                        INSERT INTO ventes(date, magasin_id, produit_ref, quantite)
                        VALUES ( ?, ?, ?, ?)
                    """, 
                    (row["Date"], row["ID Magasin"], row["ID Référence produit"], row["Quantité"]))
        
        conn.commit()
    except Exception as e:
        print("Erreur lors de l'importation des données des ventes :", e)

   # print("Importation terminée.")
    conn.close()

import sqlite3

import sqlite3

DB_PATH = "/data/mydb.db"

def init_db():
    # print("initialisation de la base de données...")

    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        # magasins
        c.execute("""
            CREATE TABLE IF NOT EXISTS magasins(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ville VARCHAR(80) NOT NULL,
            nbr_salaries INTEGER NOT NULL
            );
            """)

        # produits
        c.execute("""
            CREATE TABLE IF NOT EXISTS produits(
            ref TEXT PRIMARY KEY,
            nom VARCHAR(40) NOT NULL,
            prix REAL NOT NULL,
            stock INTEGER NOT NULL
            );
            """)
        
        # ventes
        c.execute("""
            CREATE TABLE IF NOT EXISTS ventes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            magasin_id INTEGER NOT NULL,
            produit_ref TEXT NOT NULL,
            quantite INTEGER NOT NULL,
            FOREIGN KEY (magasin_id) REFERENCES magasins(id),
            FOREIGN KEY (produit_ref) REFERENCES produits(ref)
            );
        """)

        conn.commit()
        conn.close()
        # print("Tables SQL créées avec succès !")

    except Exception as e:
        print("Erreur lors de la création des tables :", e)

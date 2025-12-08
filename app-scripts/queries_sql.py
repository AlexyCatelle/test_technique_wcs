import sqlite3

DB_PATH = "/data/mydb.db"

def test_connexion():
    print("Exécution des requêtes SQL")
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            """SELECT name 
            FROM sqlite_master 
            WHERE type='table';
            """)
        
        tables = c.fetchall()
        print("Tables détectées dans la base de données :", tables)
        conn.close()
        print("Connexion OK")
    except Exception as e:
        print("Erreur lors de la vérification de la base de données :", e)
   
    
def get_total_ca():
    # print("Calcul du chiffre d'affaire total...")
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute(
            """SELECT SUM(p.prix * v.quantite) 
            FROM ventes v
            JOIN produits p
            ON v.produit_ref = p.ref;
            """)
        total_ca = c.fetchone()[0]
        print(f"Chiffre d'affaire total : {total_ca} €")
        conn.close()
    except Exception as e:
        print("Erreur lors du calcul du chiffre d'affaire total :", e)


def get_ventes_par_produits ():
    # print ("Calcul des ventes par produit...")
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    try:
        c.execute(
            """SELECT p.nom, SUM(v.quantite) AS total_ventes
            FROM ventes v
            JOIN produits p
            ON v.produit_ref = p.ref
            GROUP BY p.nom
            ORDER BY total_ventes DESC;
            """)
        
        ventes_produits = c.fetchall()
        print("Ventes par produit :")
        
        for produit, total in ventes_produits:
            print(f"{produit} : {total} unités vendues")
        conn.close()
    except Exception as e:
        print("Erreur lors du calcul des ventes par produit :", e)


def get_ventes_par_regions():
    # print ("Calcul des ventes par région...")
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute(
            """SELECT m.ville, SUM(v.quantite * p.prix) AS total_ventes
            FROM ventes v
            JOIN magasins m
            ON m.id = v.magasin_id
            JOIN produits p on p.ref = v.produit_ref
            GROUP BY m.ville
            ORDER BY total_ventes DESC;
            """
        )
        ventes_regions = c.fetchall()
        print("Ventes par ville :")
        for ville, total in ventes_regions:
            print(f"{ville} : {total} € de ventes")
        conn.close()
    except Exception as e:
        print("Erreur lors du calcul des ventes par région :", e)


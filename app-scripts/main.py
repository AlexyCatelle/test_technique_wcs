from init_db import init_db
from import_data import import_data
from queries_sql import queries_sql

print("Hello, World!")

init_db()
print("Base de données initialisée avec succès.")
import_data()
print("Données importées avec succès.")
queries_sql()
print("Requêtes SQL exécutées avec succès.")
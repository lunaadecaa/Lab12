"""from model.model import Model

m=Model()
print(m.G.nodes)"""
"""from database.DB_connect import DBConnect

cnx = DBConnect.get_connection()
print("Connessione:", cnx)

if cnx is not None:
    cur = cnx.cursor()
    cur.execute("SELECT DATABASE(), @@port")
    print("DB e porta:", cur.fetchone())
    cur.execute("SELECT COUNT(*) FROM magazzino")
    print("Magazzini:", cur.fetchone())
    cur.execute("SELECT COUNT(*) FROM rotta")
    print("Rotte:", cur.fetchone())
    cur.close()
    cnx.close()"""
from model.model import Model

m=Model()
archi=m.mostra()
print(archi)
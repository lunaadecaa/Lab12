from database.DB_connect import DBConnect
from model.magazzini import Magazzino
from model.rotte import Rotta

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_magazzini():
        # dizionario con tutte le stazioni
        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """SELECT id,nome,citta FROM magazzino"""

        cursor.execute(query)

        for row in cursor:
            result[row["id"]] = Magazzino(**row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_rotte():
        # dizionario con tutte le stazioni
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """select id_magazzino1 , id_magazzino2 , distanza,tipo_strada,anno
                    from rotta  """
        try:
            cursor.execute(query)
            for row in cursor:
                rotta = Rotta(**row)
                result[(rotta.id_magazzino1,rotta.id_magazzino2)] = rotta
        except Exception as e:
            print(f"Errore durante la query get_escursioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

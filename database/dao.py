from database.DB_connect import DBConnect
from model.bonifico import Bonifico
from model.filiale import Filiale


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_filiali():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=int(row["id"]),
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=row["latitudine"],
                    longitudine=row["longitudine"]
                )
                result[filiale.id] = filiale
        except Exception as e:
            print(f"Errore durante la query get_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_bonifici():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM bonifico"""
        try:
            cursor.execute(query)
            for row in cursor:
                bonifico = Bonifico(
                    id=int(row["id"]),
                    id_banca=int(row["id_banca"]),
                    codice_operazione=row["codice_operazione"],
                    id_filiale_origine=int(row["id_filiale_origine"]),
                    id_filiale_destinazione=int(row["id_filiale_destinazione"]),
                    data_disposizione=row["data_disposizione"],
                    commissione=float(row["commissione"]),
                    data_accredito=row["data_accredito"],
                    importo=float(row["importo"])
                )
                result[bonifico.id] = bonifico
        except Exception as e:
            print(f"Errore durante la query get_bonifici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result
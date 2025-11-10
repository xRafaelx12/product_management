

from ast import Return
import psycopg2

class Conection_DB:

    def __init__(self) :
        
        self.conn = psycopg2.connect(
            host="localhost",
            database="tienda_online",
            user="****",
            password="****",
            port="****"
        )

    def search_in_data_base(self, id_to_search):
        self.cursor = self.conn.cursor()
        sentence = "SELECT * FROM product WHERE id_product=%s"

        self.cursor.execute(sentence, (id_to_search,))
        row = self.cursor.fetchone()
        self.disconnect_database() # Mover la desconexión aquí

        if row is None:
            return False # Si no lo encuentra, devuelve False
        
        return row, True # Si lo encuentra, devuelve la tupla (datos, True)


    def send_new_data_to_DB(self,data):

        self.cursor = self.conn.cursor()
        sentence = """
        INSERT INTO PRODUCT(id_product, name_p, description, price, stock, category, status) 
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    
        try:
            # El bucle recorre cada fila de datos (cada producto)
            for item in data:
                # item debe ser una tupla o lista de 7 elementos: (id, nombre, desc, precio, stock, cat, status)
                
                # Ejecutamos la sentencia por cada elemento, pasando 'item' como la tupla de parámetros.
                self.cursor.execute(sentence, item)
                
            # 4. Confirmar todos los cambios al final del bucle
            self.conn.commit()
            print(f"✅ Se insertaron {len(data)} productos con éxito.")
            self.disconnect_database()
            return True
        except psycopg2.Error as e:
            # Si hay un error, revertir todos los cambios de esta transacción
            self.conn.rollback()
            print(f"❌ Error al insertar datos: {e}")
            self.disconnect_database()
            return False

    
    def delete_data_from_DB(self,id_to_search):

        self.cursor = self.conn.cursor()

        sentence1 = "SELECT id_product FROM product WHERE id_product=%s"

        self.cursor.execute(sentence1,(id_to_search,))

        row=self.cursor.fetchone()

        if row is None:
            self.disconnect_database()
            return False
        
        try:

            delete_sentece="DELETE FROM product WHERE id_product=%s"


            self.cursor.execute(delete_sentece,(id_to_search,))

            print("se elimino los datos del id deseado ")
            self.conn.commit()
            self.disconnect_database()
            return True
        
        except Exception as e:
            print(f"error {e}")
            self.conn.rollback()
            self.disconnect_database()
            return False


        
        



    def disconnect_database(self):
        self.conn.close()
        self.cursor.close()

# instancia1=Conection_DB()

# instancia1.delete_data_from_DB(24)
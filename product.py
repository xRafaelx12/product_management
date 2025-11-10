class product:

    def __init__(self):
        self.product_id :str
        self.product_name:str
        self.description:str
        self.price :float
        self.stock :int
        self.category:str
        self.status="A"

    def showData(self):
        print("=" * 50)
        print("DATOS DEL PRODUCTO")
        print("=" * 50)
        print(f"ID del Producto: {self.product_id}")
        print(f"Nombre: {self.product_name}")
        print(f"Descripción: {self.description}")
        print(f"Precio: ${self.price:.2f}")
        print(f"Stock: {self.stock}")
        print(f"Categoría: {self.category}")
        print(f"Estado: {self.status}")
        print("=" * 50)
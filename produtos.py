
class Producto:

    def __init__(self, nombre, cantidad, precio):
        self._nombre = nombre
        self._cantidad = int(cantidad)
        self._precio = float(precio)

    def getnombre(self):
        return self._nombre

    def getcantidad(self):
        return self._cantidad

    def getprecio(self):
        return self._precio

    def setnombre(self, nombre):
        self._nombre = nombre

    def setcantidad(self, cantidad):
        self._cantidad = int(cantidad)

    def setprecio(self, precio):
        self._precio = float(precio)

    def calcular_total_stock(self):
        return self._precio * self._cantidad

    def __str__(self):
        return f"Nombre: {self._nombre}, Cantidad: {self._cantidad}, Precio: {self._precio}"
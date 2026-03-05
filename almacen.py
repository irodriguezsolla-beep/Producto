import csv
from produtos import Producto


class Almacen(Producto):

    def __init__(self, rutaficheiro):
        self.listaProducto = []
        self.cargarProducto(rutaficheiro)

    def cargarProducto(self, ficheiro):
        with open(ficheiro, 'r', newline='') as fich:
            readerProducto = csv.DictReader(fich)
            for linhaproducto in readerProducto:
                p = Producto(
                    linhaproducto['Nome'],
                    linhaproducto['Cantidade'],
                    linhaproducto['Prezo']
                )
                self.listaProducto.append(p)

    def mostrarProductos(self):
        for produto in self.listaProducto:
            print(produto)

    def engadirProducto(self):
        nome = input("Introducir nome do producto: ")
        cantidade = int(input("Introducir cantidade: "))
        prezo = float(input("Introducir prezo: "))
        produto = Producto(nome, cantidade, prezo)
        self.listaProducto.append(produto)

        print("Produto engadido correctamente")

    def borrarProduto(self, nomeProduto):
        for producto in self.listaProducto:
            if producto.getnombre() == nomeProduto:
                self.listaProducto.remove(producto)
                print("Produto eliminado")
                return
        print("Produto non encontrado")

    def guardarProducto(self, fichero):
        with open(fichero, 'w', newline='') as fich:
            campos = ['Nome', 'Cantidade', 'Prezo']
            writer = csv.DictWriter(fich, fieldnames=campos)
            writer.writeheader()
            for producto in self.listaProducto:
                writer.writerow({
                    'Nome': producto.getnombre(),
                    'Cantidade': producto.getcantidad(),
                    'Prezo': producto.getprecio()
                })

        print("Productos guardados correctamente")


if __name__ == "__main__":

    xestor = Almacen('produto.csv')
    xestor.menuPrincipal()
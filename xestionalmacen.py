from almacen import Almacen
class XestionAlmacen(Almacen):
    def __init__(self):
        self.almacen = Almacen('produto.csv')

    def menuPrincipal(self):

        while True:
            print("Programa de exstion de almacen")
            print("______________________________")
            print("1.Lista productos")
            print("2.Engadir producto")
            print("3.Borrar producto")
            print("4.Salir")
            option = input("Elixa unha opcion")
            match option:
                case '1':
                    self.almacen.mostrarProductos()
                case '2':
                    self.almacen.engadirProducto()
                case '3':
                    nome = input("Nome do produto a borrar: ")
                    self.almacen.borrarProduto(nome)
                case '4':
                    self.almacen.guardarProducto('produto.csv')
                    break
if __name__=="__main__":
    x = XestionAlmacen()
    x.menuPrincipal()
# Errores personalizados
class PedidoVacioError(Exception):
    pass

class SinStockError(Exception):
    def __init__(self, nombre_producto):
        self.nombre_producto = nombre_producto
    def __str__(self):
        return f"Error: {self.nombre_producto} no tiene stock"



# Café Delta — solución de los puntos 1 a 5


# Punto 1 y 2: el menú, bebidas y postres
class Producto:
    def __init__(self, nombre, precio_base, apto_vegano, stock):
        self.nombre = nombre
        self.precio_base = precio_base
        self.apto_vegano = apto_vegano
        self.stock = stock

    def precio(self):
        return self.precio_base

class Bebida(Producto):
    def __init__(self, nombre, precio_base, apto_vegano, stock, ml):
        super().__init__(nombre, precio_base, apto_vegano, stock)
        self.ml = ml
    def precio(self):
        if self.ml >= 500:
            return round((self.precio_base * 1.4), 2)
        else:
            return self.precio_base

class Postre(Producto):
    def __init__(self, nombre, precio_base, apto_vegano, stock, toppings):
        super().__init__(nombre, precio_base, apto_vegano, stock)
        self.toppings = toppings

    def precio(self):
        return self.precio_base + (len(self.toppings) * 300)



class Pedido:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        if producto.stock <= 0:
            raise SinStockError(producto.nombre)
        self.productos.append(producto)
        producto.stock = producto.stock - 1

    def total(self):
        suma = 0
        for p in self.productos:
            suma = suma + p.precio()
        return suma

    def cobrar(self):
        if len(self.productos) == 0:
            raise PedidoVacioError("Error: no hay productos en el pedido")
        total = 0
        for p in self.productos:
            total = total + p.precio()
        return total


# Punto 4: promociones y consultas
def menu_apto_vegano(productos):
    resultado = []
    resultado = filter(lambda p: p.apto_vegano, productos)
    return list(resultado)

def crear_descuento(porcentaje):
    def aplicar(producto):
        return producto.precio() * (1 - porcentaje / 100)
    return aplicar


def hay_stock_de_todo(productos):
    return all(map(lambda p: p.stock > 0, productos))


def hay_opcion_barata(productos, tope):
    return any(map(lambda p: p.precio() < tope, productos))

def main():
    # productos de ejemplo
    cafe = Bebida("Café americano", 2000, True, 10, ml=250)
    latte = Bebida("Latte", 2800, False, 3, ml=500)
    brownie = Postre("Brownie", 3500, False, 0,toppings=["dulce de leche", "nueces"])
    ensalada = Postre("Ensalada de frutas", 3000, True, 5, toppings=[])

    # menu de  los productos
    menu = [cafe, latte, brownie, ensalada]

    try:
        pedido = Pedido()
        pedido.agregar(latte)
        pedido.agregar(brownie)  # Esto debería lanzar un error de stock
        pedido.agregar(ensalada)
        pedido.agregar(cafe) 
    except SinStockError as e:
        print(e)
    
    pedidovacio = Pedido()
    try:
        pedidovacio.cobrar()  # Esto debería lanzar un error de pedido vacío
    except PedidoVacioError as e:
        print(e)
        
if __name__ == "__main__":
    main()
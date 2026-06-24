import pytest
import mainfinal as mf

def test_creacion_producto():
    p = mf.Producto("Producto1", 1000, True, 5)
    assert p.nombre == "Producto1"
    assert p.precio_base == 1000
    assert p.apto_vegano == True
    assert p.stock == 5
    assert p.precio() == 1000

def test_bebidas():
    agua_mini = mf.Bebida("agua", 1000, True, 1, 300)
    agua_mediana = mf.Bebida("agua", 2000, True, 1, 500)
    agua_grande = mf.Bebida("agua", 3000, True, 1, 1000)

    assert agua_mini.precio() == 1000
    assert agua_mediana.precio() == 2800
    assert agua_grande.precio() == 4200

def test_postres():
    postre1 = mf.Postre("postre1", 1000, True, 1, [])
    postre2 = mf.Postre("postre2", 1000, True, 1, ["topping1"])
    postre3 = mf.Postre("postre3", 1000, True, 1, ["topping1", "topping2"])

    assert postre1.precio() == 1000
    assert postre2.precio() == 1300
    assert postre3.precio() == 1600

def test_pedido():
    pedido = mf.Pedido()
    bebida = mf.Bebida("Café", 2000, True, 1, 250)
    postre = mf.Postre("Brownie", 3500, False, 1, ["dulce de leche"])

    assert len(pedido.productos) == 0
    assert pedido.total() == 0

    pedido.agregar(bebida)
    pedido.agregar(postre)

    assert len(pedido.productos) == 2
    assert pedido.total() == bebida.precio() + postre.precio()

def test_sin_stock_error():
    pedido = mf.Pedido()
    bebida = mf.Bebida("Café", 2000, True, 0, 250)

    with pytest.raises(mf.SinStockError):
        pedido.agregar(bebida)

def test_pedido_vacio_error():
    pedido = mf.Pedido()

    with pytest.raises(mf.PedidoVacioError):
        pedido.cobrar()
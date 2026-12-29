from main import Aeronave, Carga, repartir, demo

def test_reparto_demo():
    aeronaves, pendientes = demo()
    assert all(a.usado <= a.capacidad_kg for a in aeronaves)
    transportadas = sum(len(a.carga) for a in aeronaves)
    assert transportadas + len(pendientes) == 5

def test_prioridad_primero():
    a = [Aeronave("A", 500)]
    pendientes = repartir(a, [Carga("baja", 500, 1), Carga("alta", 500, 3)])
    assert [c.nombre for c in a[0].carga] == ["alta"]
    assert [c.nombre for c in pendientes] == ["baja"]

def test_no_excede_capacidad():
    a = [Aeronave("A", 100)]
    pendientes = repartir(a, [Carga("grande", 150, 2)])
    assert a[0].usado == 0 and len(pendientes) == 1

def test_peso_invalido():
    try:
        repartir([Aeronave("A", 100)], [Carga("x", 0)]); assert False
    except ValueError:
        pass

if __name__ == "__main__":
    test_reparto_demo(); test_prioridad_primero()
    test_no_excede_capacidad(); test_peso_invalido()
    print("4 pruebas OK")

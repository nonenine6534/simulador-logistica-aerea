"""Simulador de logística aérea: reparto de cargas por capacidad disponible."""
from dataclasses import dataclass, field

@dataclass
class Aeronave:
    nombre: str
    capacidad_kg: float
    carga: list = field(default_factory=list)
    @property
    def usado(self):
        return sum(c.peso_kg for c in self.carga)
    @property
    def libre(self):
        return self.capacidad_kg - self.usado
    @property
    def ocupacion(self):
        return round(100 * self.usado / self.capacidad_kg, 1) if self.capacidad_kg else 0.0

@dataclass
class Carga:
    nombre: str
    peso_kg: float
    prioridad: int = 1  # mayor = más urgente

def repartir(aeronaves, cargas):
    """Greedy por prioridad: cada carga va a la aeronave con más espacio libre
    donde quepa. Devuelve las cargas que no cupieron en ninguna."""
    pendientes = []
    for c in sorted(cargas, key=lambda x: -x.prioridad):
        if c.peso_kg <= 0:
            raise ValueError(f"peso no válido: {c.nombre}")
        candidatas = [a for a in aeronaves if a.libre >= c.peso_kg]
        if not candidatas:
            pendientes.append(c); continue
        destino = max(candidatas, key=lambda a: a.libre)
        destino.carga.append(c)
    return pendientes

def demo():
    aeronaves = [Aeronave("Transporte 1", 1000), Aeronave("Transporte 2", 600)]
    cargas = [Carga("Medicamentos", 200, 3), Carga("Agua", 500, 2),
              Carga("Alimentos", 450, 2), Carga("Herramientas", 300, 1),
              Carga("Repuestos", 400, 1)]
    return aeronaves, repartir(aeronaves, cargas)

if __name__ == "__main__":
    aeronaves, pendientes = demo()
    for a in aeronaves:
        print(f"{a.nombre}: {a.usado:.0f}/{a.capacidad_kg:.0f} kg ({a.ocupacion}%) "
              f"-> {[c.nombre for c in a.carga]}")
    print("Sin transportar:", [c.nombre for c in pendientes] or "ninguna")

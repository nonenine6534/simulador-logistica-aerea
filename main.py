"""Simulador de logística aérea: Planifica cargas de transporte y reparto por capacidad disponible."""
from dataclasses import dataclass
import random

@dataclass
class Elemento:
    nombre: str
    energia: int = 100
    puntos: int = 0

    def actuar(self, rng):
        avance = rng.randint(5, 20)
        gasto = rng.randint(3, 12)
        self.energia = max(0, self.energia - gasto)
        self.puntos += avance if self.energia > 0 else avance // 2
        return avance

def simular(rondas=5, semilla=13795887):
    rng = random.Random(semilla)
    elementos = [Elemento(n) for n in ['Unidad Alfa', 'Unidad Bravo', 'Unidad Charlie', 'Unidad Delta']]
    for ronda in range(1, rondas + 1):
        for e in elementos:
            e.actuar(rng)
        print(f"Ronda {ronda}: " + ", ".join(f"{e.nombre}={e.puntos}pts/{e.energia}%" for e in elementos))
    ganador = max(elementos, key=lambda e: e.puntos)
    print(f"Mejor desempeño: {ganador.nombre} con {ganador.puntos} puntos")
    return elementos

if __name__ == "__main__":
    simular()

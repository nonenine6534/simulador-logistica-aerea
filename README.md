# Simulador de logística aérea

Planifica el reparto de cargas de transporte entre aeronaves según su
capacidad en kg y la prioridad de cada carga (ayuda humanitaria / ejercicio
simulado).

## Problema que resuelve

Repartir a ojo deja cargas urgentes fuera o sobrecarga una aeronave. El
algoritmo ordena por prioridad (las urgentes primero) y coloca cada carga en
la aeronave con más espacio libre donde quepa, sin superar nunca la
capacidad; lo que no cabe queda listado como pendiente, no se pierde.

## Cómo ejecutar

```bash
python3 main.py
python3 test_main.py
```

Sin dependencias.

## Ejemplo

Dos transportes (1000 y 600 kg) y cinco cargas: medicamentos, agua,
alimentos, herramientas y repuestos. La salida muestra kg y % de ocupación
por aeronave y las cargas sin transportar, si las hay.

## Nota

Proyecto de práctica de Carlos Destrades (nonenine6534), serie de 70 repos.
Simulación educativa con datos inventados.

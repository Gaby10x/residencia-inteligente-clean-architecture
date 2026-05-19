from entities.residente import Residente

from interface_adapters.sensor_adapter import (
    SensorAdapter
)

from use_cases.procesar_evento import (
    ProcesarEvento
)

import random
import time


# LISTA DE NOMBRES
nombres = [
    "Juan Pérez",
    "María López",
    "Carlos Ramírez",
    "Ana Torres",
    "Luis Sánchez",
    "Marta Herrera",
    "Pedro Gómez",
    "Lucía Morales",
    "José Castillo",
    "Elena Vargas"
]


# LISTA DE HABITACIONES
habitaciones = [
    "101",
    "102",
    "103",
    "104",
    "201",
    "202",
    "203",
    "204",
    "205",
    "301"
]


def generar_residente():

    nombre = random.choice(nombres)

    habitacion = random.choice(habitaciones)

    return Residente(nombre, habitacion)


def main():

    sensor = SensorAdapter()

    procesador = ProcesarEvento()

    print("\n===================================")
    print(" RESIDENCIA INTELIGENTE EN EJECUCIÓN ")
    print("===================================")

    while True:

        residente = generar_residente()

        pulso = sensor.generar_pulso()

        temperatura = (
            sensor.generar_temperatura()
        )

        caida = sensor.generar_caida()

        print("\n===================================")
        print(f"Residente: {residente.nombre}")
        print(f"Habitación: {residente.habitacion}")
        print("===================================")

        procesador.procesar_pulso(
            residente,
            pulso
        )

        procesador.procesar_temperatura(
            residente,
            temperatura
        )

        procesador.procesar_caida(
            residente,
            caida
        )

        print("\nEsperando nuevos eventos...")
        print("-----------------------------------")

        time.sleep(3)


if __name__ == "__main__":
    main()
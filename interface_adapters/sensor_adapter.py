import random


class SensorAdapter:

    def generar_pulso(self):

        return random.randint(50, 120)

    def generar_temperatura(self):

        return round(
            random.uniform(34, 40), 1
        )

    def generar_caida(self):

        return random.choice(
            [True, False, False]
        )
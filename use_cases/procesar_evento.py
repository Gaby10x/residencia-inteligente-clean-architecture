from use_cases.detectar_anomalia import DetectarAnomalia
from use_cases.generar_alerta import GenerarAlerta


class ProcesarEvento:

    def __init__(self):

        self.detector = DetectarAnomalia()
        self.alerta = GenerarAlerta()

    def procesar_pulso(self, residente, bpm):

        print(f"\n[Sensor Pulso] {bpm} BPM")

        resultado = self.detector.verificar_pulso(bpm)

        if resultado:

            mensaje = (
                f"{resultado} detectada en "
                f"{residente.nombre} "
                f"Habitación: {residente.habitacion}"
            )

            self.alerta.enviar_alerta(mensaje)

    def procesar_temperatura(self, residente, temperatura):

        print(f"\n[Sensor Temperatura] {temperatura} °C")

        resultado = self.detector.verificar_temperatura(
            temperatura
        )

        if resultado:

            mensaje = (
                f"{resultado} detectada en "
                f"{residente.nombre} "
                f"Habitación: {residente.habitacion}"
            )

            self.alerta.enviar_alerta(mensaje)

    def procesar_caida(self, residente, caida):

        resultado = self.detector.verificar_caida(caida)

        if resultado:

            mensaje = (
                f"{resultado} en "
                f"{residente.nombre} "
                f"Habitación: {residente.habitacion}"
            )

            self.alerta.enviar_alerta(mensaje)
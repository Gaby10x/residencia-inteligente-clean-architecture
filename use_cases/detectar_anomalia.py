class DetectarAnomalia:

    def verificar_pulso(self, bpm):

        if bpm > 100:
            return "Taquicardia"

        elif bpm < 60:
            return "Bradicardia"

        return None

    def verificar_temperatura(self, temperatura):

        if temperatura > 38:
            return "Fiebre"

        elif temperatura < 35:
            return "Hipotermia"

        return None

    def verificar_caida(self, caida):

        if caida:
            return "Caída Detectada"

        return None
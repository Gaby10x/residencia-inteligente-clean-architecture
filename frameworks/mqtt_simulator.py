class MQTTSimulator:

    def publicar(self, topic, mensaje):

        print(f"\n[MQTT]")
        print(f"Topic: {topic}")
        print(f"Mensaje: {mensaje}")

import paho.mqtt.client as mqtt
import json

class MQTTClient:
    def __init__(self, broker="localhost", port=1883, topic_base="sense"):
        self.broker = broker
        self.port = port
        self.topic_base = topic_base

        self.client = mqtt.Client()

        

        try:
            self.client.connect(self.broker, self.port, keepalive=60)
            self.client.loop_start()
        except Exception as e:
            print("MQTT Connection Error:", e)

    def publish_sensor(self, edge_id, payload):
        topic = f"{self.topic_base}/{edge_id}/sensor"
        self.client.publish(topic, json.dumps(payload))

    def publish_alert(self, edge_id, payload):
        topic = f"{self.topic_base}/{edge_id}/alert"
        self.client.publish(topic, json.dumps(payload))

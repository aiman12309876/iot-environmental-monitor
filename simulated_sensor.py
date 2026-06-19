import random
import time
import datetime

class SimulatedSensor:
    def read_temperature(self):
        return round(random.uniform(20.0, 35.0), 1)

    def read_humidity(self):
        return round(random.uniform(30.0, 80.0), 1)

class SmartMonitor:
    def __init__(self):
        self.sensor = SimulatedSensor()

    def read_environment(self):
        temp = self.sensor.read_temperature()
        hum = self.sensor.read_humidity()
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return timestamp, temp, hum

    def display_data(self, timestamp, temp, hum):
        print("=" * 50)
        print(f"🌡️  ENVIRONMENTAL MONITOR")
        print("=" * 50)
        print(f"🕐 Time: {timestamp}")
        print(f"🌡️  Temperature: {temp} °C")
        print(f"💧 Humidity: {hum} %")
        status = self.get_status(temp, hum)
        print(f"📊 Status: {status}")
        print("=" * 50 + "\n")

    def get_status(self, temp, hum):
        if temp > 30 and hum > 70:
            return "⚠️ Hot & Humid"
        elif temp > 30:
            return "⚠️ Hot"
        elif hum > 70:
            return "⚠️ Humid"
        else:
            return "✅ Comfortable"

    def run(self):
        print("\n" + "=" * 50)
        print("🔌 SMART ENVIRONMENTAL MONITOR")
        print("📡 Simulating Sensor Data...")
        print("=" * 50 + "\n")

        try:
            while True:
                timestamp, temp, hum = self.read_environment()
                self.display_data(timestamp, temp, hum)
                time.sleep(2)

        except KeyboardInterrupt:
            print("\n👋 Monitor stopped by user.")

if __name__ == "__main__":
    monitor = SmartMonitor()
    monitor.run()